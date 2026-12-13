<p align="center">
  <img src="docs/cover.png" width="100%" alt="WorkHelper ULTRA от FEP mods — отыгровки, рынок и учёт смен для Arizona RP">
</p>

<p align="center">
  <a href="https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/WorkHelper-Setup.exe"><img src="docs/setup.png" width="31%" alt="Скачать установщик для Windows x64"></a>
  &nbsp;
  <a href="https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/WorkHelper.zip"><img src="docs/zip.png" width="25%" alt="Скачать полный архив ZIP"></a>
  &nbsp;
  <a href="https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/WorkHelper.lua"><img src="docs/lua.png" width="24%" alt="Скачать только WorkHelper.lua"></a>
</p>

<p align="center">
  <strong>Windows x64</strong> &nbsp;·&nbsp; MoonLoader &nbsp;·&nbsp; mimgui<br>
  <a href="docs/WorkHelper.lua.txt">Читать код Lua</a> &nbsp;·&nbsp; <a href="src/setup.c">Код установщика</a> &nbsp;·&nbsp;
  <a href="https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/SHA256SUMS.txt">Проверить SHA-256</a> &nbsp;·&nbsp; <a href="https://github.com/segatop123top-sys/WorkHelper/releases">Все версии</a> &nbsp;·&nbsp; <a href="CHANGELOG.md">Что нового</a>
</p>

<p align="center">
  <a href="docs/main.png"><img src="docs/menu.gif" width="100%" alt="Демонстрация WorkHelper 4.1.0 с переключением панорамы, карточками и настройками"></a>
  <br>
  <sub>Меню версии 4.1.0 в тестовой среде. Нажми на анимацию, чтобы открыть статичный кадр.</sub>
</p>

## Первый запуск

1. Установи **MoonLoader** и **mimgui**. Для автоматического учёта по событиям сервера понадобится **SAMP.Lua**.
2. Запусти установщик и проверь найденную папку `moonloader`. Перед заменой он сохранит предыдущую версию. В `Program Files` Windows может попросить подтверждение прав.
3. Запусти игру или перезапусти её, если она уже была открыта. Введи **`/wh`** и выбери шесть нужных разделов через «Настроить».

Установщик без цифровой подписи. Для ручной установки сохрани старый скрипт отдельно и скопируй только `WorkHelper.lua` в `moonloader`. Устанавливать оба варианта не нужно.

## Как проверить сборку

[GitHub Actions](https://github.com/segatop123top-sys/WorkHelper/actions/workflows/release.yml) собирает установщик из исходников и проверяет, что в EXE встроена точная копия [WorkHelper.lua](WorkHelper.lua). У каждого [релиза](https://github.com/segatop123top-sys/WorkHelper/releases) есть ссылка на исходный коммит, журнал проверок и контрольные суммы.

<details>
<summary><b>Проверить скачанный файл без запуска EXE</b></summary>

Открой PowerShell в папке с загрузкой и выполни команду для нужного файла.

```powershell
Get-FileHash .\WorkHelper-Setup.exe -Algorithm SHA256
Get-FileHash .\WorkHelper.zip -Algorithm SHA256
Get-FileHash .\WorkHelper.lua -Algorithm SHA256
```

Сравни поле `Hash` с SHA-256 возле того же имени на странице **своей версии**. Регистр букв не важен. Если цифры или буквы различаются, не запускай файл. Совпадение подтверждает, что скачанная копия идентична файлу релиза. Сам код можно проверить отдельно.

</details>

<details>
<summary><b>Посмотреть, что делает скрипт и какие данные использует</b></summary>

| Что проверить | Где смотреть |
| --- | --- |
| Поиск игры, включая один системный диск | [Выбор папки](src/setup.c#L269-L309) |
| Запрос прав при отказе Windows в записи | [Подтверждение и отмена](src/setup.c#L377-L404) |
| Замена прошлой версии и резервные копии | [Подготовка файлов](src/setup.c#L504-L601) |
| Путь к настройкам и локальному профилю | [Хранение данных](docs/WorkHelper.lua.txt#L147-L222) |
| Отправка реплик и команда остановки | [Отыгровки](docs/WorkHelper.lua.txt#L2150-L2185) · [Команды](docs/WorkHelper.lua.txt#L5378-L5398) |
| Загрузка цен по ID сервера и предмета | [Запрос к ArizonaMarket.fun](docs/WorkHelper.lua.txt#L4593-L4615) |
| Проверка обновлений, отключённая в 4.1.0 | [Условия запуска](docs/WorkHelper.lua.txt#L4871-L4881) |

[Версия для чтения](docs/WorkHelper.lua.txt) пропускает строки трёх таблиц рынка и байты трёх PNG. [Проверка](tools/review.py) заново создаёт эту версию из полного скрипта и сравнивает каждый байт. В первых строках указан SHA-256 полного файла. Для установки используй только `WorkHelper.lua`.

</details>

<details>
<summary><b>Собрать установщик самостоятельно</b></summary>

Скачай исходники нужного тега и открой корень проекта в Ubuntu 24.04 x64. Для 4.1.0 выполни следующие команды.

```bash
sudo apt-get update
sudo apt-get install gcc binutils binutils-mingw-w64-x86-64 python3 luajit liblua5.4-0
python3 tools/release.py --tag v4.1.0
(cd dist && sha256sum --check SHA256SUMS.txt)
```

Результат появится в папке `dist`. Последняя команда проверяет целостность локальной сборки. Версии компилятора и компоновщика могут повлиять на хеш EXE. Их можно сверить с журналом релиза. [Тесты скрипта](tests/test.lua.txt) и [сценарии установщика](src/test_setup.py) используют симуляцию игры и Windows.

</details>

## Что открыть

| Задача | Команда | Что можно сделать |
| --- | --- | --- |
| Отыгровки | `/whstudio` | Собери сцену, проверь реплики и добавь её в избранное. |
| Расценки | `/whprice` | Укажи свои тарифы для 17 организаций и подготовь счёт. |
| Каталог | `/whmarket 554` | Найди предмет по ID или словам среди 10 845 позиций. |
| Лавки | `/whlive 554` | Выбери сервер и запроси предложения по предмету. |
| Задачи | `/whtasks` | Сохрани заметки и поставь напоминание на смену. |
| Оформление | `/whstyle` | Измени тему, скорость переходов и панораму. |

Для паузы во время отыгровки введи `/whpause`, для остановки — `/whstop`. Перед отправкой реплик проверь правила своего сервера.

<details>
<summary><b>Ночная панорама и настройки</b></summary>

Нажми на луну на главной, чтобы включить ночной вид. В настройках можно выбрать смену фона по времени компьютера.

<img src="docs/night.png" alt="Ночная панорама WorkHelper" width="100%">

<img src="docs/style.png" alt="Параметры движения и фона" width="100%">

</details>

<details>
<summary><b>Если папка не найдена или меню тормозит</b></summary>

- Перетащи папку `moonloader` на установщик. Один системный диск поддерживается.
- При коде Windows 5 проверь путь и подтверди системный запрос, если доверяешь установщику. При отмене прежняя версия останется на месте.
- `/whsafe` отключит эффекты и вернёт масштаб 100%. Вернуть оформление можно в `/whstyle`.
- `/whdiag` покажет доступные библиотеки, конфликты команд и папку настроек.

</details>

<details>
<summary><b>Откуда берутся цены и где сохраняются данные</b></summary>

Каталог содержит архивные цены Casa Grande и Vice City за 18 октября — 16 ноября 2026 года. По кнопке «Загрузить цены» хелпер отправляет ID сервера и предмета внешнему сервису ArizonaMarket.fun. Если сервис недоступен, локальный каталог по-прежнему работает.

При установке в защищённый каталог настройки сохраняются в профиле Windows. Точное расположение покажет `/whdiag`. Иллюстрации встроены в Lua-файл.

</details>

[Инструкция и откат](README_RU.txt) · [Сборка из исходников](src/BUILD.txt) · [Для автора проекта](docs/PUBLISH.md)

<sub>FEP mods · Неофициальный помощник для игроков Arizona RP.</sub>
