#!/usr/bin/env bash
# Run in the copy extracted from the maintainer's package, never inside the game.
set -euo pipefail
cd "$(dirname "$0")/.."
fail() { printf '\n%s\n' "$1" >&2; exit 1; }
command -v git >/dev/null || fail "Установи Git for Windows."
[[ -f WorkHelper.lua && -f .github/workflows/release.yml ]] || fail "Распакуй весь архив в отдельную папку."

# Track exactly these files. Never pick up game data, local settings or arbitrary files.
files=(
 .gitattributes .gitignore .github/workflows/release.yml README.md README_RU.txt
 CHANGELOG.md PUBLISH.cmd WorkHelper.lua SUPPORT.md tools/New-PlategaSupport.ps1
 art/embed.py art/objects.py art/sky.js art/github.js
 docs/PUBLISH.md docs/WorkHelper.lua.txt docs/cover.png docs/menu.gif docs/main.png docs/quick.png docs/clinic.png docs/ads.png docs/card.png docs/night.png docs/style.png
 docs/gauges.png docs/drive.png docs/chat.png
 docs/setup.png docs/zip.png docs/lua.png docs/pc.svg docs/mobile.svg
 src/BUILD.txt src/build.sh src/imports.def src/mock-win.c src/package.S src/res.S
 src/resources.py src/setup.c src/test_setup.py src/version.py
 tests/luajit.py tests/real_json.py tests/test.lua.txt tools/publish.sh tools/release.py tools/review.py
)
for f in "${files[@]}"; do
  [[ -f "$f" && ! -L "$f" ]] || fail "Отсутствует обычный файл $f. Проверь распаковку."
done
version=$(head -c 4096 WorkHelper.lua | tr -d '\r' | sed -nE "s/^script_version\\('([0-9]+\\.[0-9]+\\.[0-9]+)'\\)$/\\1/p")
[[ $version =~ ^(0|[1-9][0-9]{0,4})\.(0|[1-9][0-9]{0,4})\.(0|[1-9][0-9]{0,4})$ ]] || fail "Не найдена версия X.Y.Z в начале WorkHelper.lua."
for piece in ${version//./ }; do ((piece <= 65535)) || fail "Слишком большой номер версии."; done
tag="v$version"
printf '\nWorkHelper ULTRA  %s  /  FEP mods\n\n' "$tag"
url=''
existing=0
if [[ -d .git ]]; then
  [[ $(git symbolic-ref --quiet --short HEAD || true) == main ]] || fail "Переключись на ветку main."
  git diff --cached --quiet -- || fail "В индексе уже есть изменения. Проверь их перед запуском."
  url=$(git remote get-url --push --all origin 2>/dev/null || true)
  if git rev-parse --verify HEAD >/dev/null 2>&1; then
    existing=1
    [[ -n "$url" ]] || fail "Для существующей истории нужен origin."
  fi
elif [[ -e .git ]] || git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  fail "Используй отдельную папку вне других репозиториев."
fi
if [[ -z "$url" ]]; then
  printf '%s\n' 'Создай пустой репозиторий на https://github.com/new без README, лицензии и .gitignore.'
  printf '%s\n' 'Скопируй HTTPS-ссылку на репозиторий. Пароль и токен сюда вводить не нужно.'
  read -r -p 'Адрес репозитория > ' url
fi
url=${url%/}
url=${url%.git}
[[ $url =~ ^https://github\.com/[a-zA-Z0-9][a-zA-Z0-9-]*/[a-zA-Z0-9_.-]+$ && $url != */. && $url != */.. ]] || fail "Нужна HTTPS-ссылка вида https://github.com/имя/репозиторий без параметров."
printf '\n%s\n%s\n%s\n' "$url" \
  "В main будут отправлены исходники, оформление и тесты. Тег $tag запустит выпуск в Actions." \
  "В открытом репозитории эти материалы будут видны всем. Проверь адрес и видимость."
read -r -p 'Отправить файлы? Введи 1 для отправки или нажми Enter для отмены > ' answer
if [[ "$answer" != 1 ]]; then printf '%s\n' 'Отменено. Отправки не было.'; exit 0; fi

remote=$(git ls-remote "$url.git") || fail "Проверь адрес и вход в GitHub через окно Git."
if [[ $existing == 0 && -n "$remote" ]]; then
  fail "Целевой репозиторий не пуст. Выбери пустой или открой уже связанную рабочую копию."
fi
if awk -v ref="refs/tags/$tag" '$2==ref {ok=1} END{exit !ok}' <<< "$remote"; then
  fail "Тег $tag уже есть. Выпуск не перезаписан. Проверь $url/actions"
fi
if [[ $existing == 1 ]]; then
  tip=$(awk '$2=="refs/heads/main" {print $1}' <<< "$remote")
  if [[ -n "$tip" ]] && ! git merge-base --is-ancestor "$tip" HEAD 2>/dev/null; then
    fail "На GitHub появились новые коммиты. Сначала синхронизируй main. Принудительной отправки не будет."
  fi
fi
if [[ ! -d .git ]]; then git init --initial-branch=main; fi
if ! git remote get-url origin >/dev/null 2>&1; then git remote add origin "$url.git"; fi
# Direct links in the README always follow the latest successful release.
sed -i \
 -e "/docs\/setup.png/s|href=\"[^\"]*\"|href=\"$url/releases/latest/download/WorkHelper-Setup.exe\"|" \
 -e "/docs\/zip.png/s|href=\"[^\"]*\"|href=\"$url/releases/latest/download/WorkHelper.zip\"|" \
 -e "/docs\/lua.png/s|href=\"[^\"]*\"|href=\"$url/releases/latest/download/WorkHelper.lua\"|" \
 -e '/^## Где взять сборку$/,/^Кнопка «Скачать для ПК»/d' \
 -e 's/Сборки для Windows x64 в Actions/Скачать установщик для Windows x64/g;s/Скачать исходники в ZIP/Скачать полный архив ZIP/g' README.md
for name in WorkHelper-Setup.exe WorkHelper.zip WorkHelper.lua; do
  grep -Fq "$url/releases/latest/download/$name" README.md || fail "Ссылки README.md ведут в другой проект. Проверь оформление."
done
git add -- "${files[@]}"
if ! git diff --cached --quiet --; then
  git -c user.name='WorkHelper' -c user.email='workhelper@local.invalid' commit -m "WorkHelper ULTRA $version"
fi
git -c push.followTags=false push --atomic "$url.git" HEAD:refs/heads/main "HEAD:refs/tags/$tag"
printf '\n%s\n%s\n%s\n' 'Отправлено. Дождись завершения проверок GitHub Actions.' "$url/actions" "$url/releases/tag/$tag"

