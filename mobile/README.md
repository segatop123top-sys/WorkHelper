# FEP Mobile · Android

**[Скачать APK](https://github.com/segatop123top-sys/WorkHelper/releases/download/mobile-v1.0.0-beta.1/FEP-Mobile-1.0-beta.apk)** · [HTML для браузера](https://github.com/segatop123top-sys/WorkHelper/releases/download/mobile-v1.0.0-beta.1/FEP-Mobile.html) · [Полный архив](https://github.com/segatop123top-sys/WorkHelper/releases/download/mobile-v1.0.0-beta.1/FEP-Mobile-1.0-beta.zip) · [Релиз 1.0 Beta 1](https://github.com/segatop123top-sys/WorkHelper/releases/tag/mobile-v1.0.0-beta.1) · [Для ПК](../README.md)

Приложение для подготовки к игре в Arizona RP. Работает локально, без аккаунта. Для внешних ссылок нужен интернет. Установку Lua и отправку команд в игровой чат приложение не поддерживает.

![Главная, архив цен и редактор сцен](FEP-Mobile-Preview.png)

## Первый запуск

1. Скачай APK и открой его через приложение «Файлы». Сборка рассчитана на Android 9 и новее с актуальным Android System WebView. Для браузера скачай HTML и открой его с включённым JavaScript.
2. В **RP Studio** выбери одну из 108 сцен или создай свою. Проверь реплики с таймером, сохрани сцену и скопируй текст.
3. В **Рынке** выбери Casa Grande или Vice City. Можно найти предмет среди 10 845 позиций по ID или названию. Для расчёта сделки уточни цену в игре. В приложении хранятся данные за 18 октября – 16 ноября 2026 года.
4. В **Сменах** запусти таймер, записывай доходы и расходы, затем выгрузи отчёт в CSV. В **Проектах** можно закрепить ссылки на главной.

## Как сохранить профиль

Сначала сохрани отредактированную сцену. В настройках выбери **Экспорт JSON**, скопируй весь текст и сохрани в личном файле. Для переноса на другое устройство выбери **Импорт** и вставь текст. Импорт заменяет текущий профиль. APK и браузер хранят данные раздельно.

> [!IMPORTANT]
> У этой беты одноразовая тестовая подпись. Перед обновлением сохрани профиль. Следующая версия может потребовать переустановки.

## Проверка и сборка

[Контрольные суммы](SHA256SUMS.txt) · [Инструкция](README_RU.txt) · [Манифест](android/AndroidManifest.xml) · [Интерфейс](app/) · [Тесты](tests/)

Сверены подпись, структура APK и встроенная страница. Интерфейс проверен на шести размерах экрана в браузерном движке. Проверка не включала запуск на телефоне или в эмуляторе и системное меню Android.

Запусти из каталога `mobile` в виртуальном окружении Python 3.10+ с поддержкой UTF-8.

```sh
python3 -m pip install cryptography
python3 tools/build.py
python3 tests/check_apk.py
```

APK и HTML появятся в `dist/`. При локальной сборке создаётся новый ключ, поэтому подпись и хеш APK будут отличаться. Закрытого ключа в проекте нет. Собрать только HTML можно командой `python3 tools/mobile.py` без дополнительных зависимостей.

[MainActivity.java](android/MainActivity.java) описывает поведение оболочки. В этой сборке её байткод создаёт [tools/dex.py](tools/dex.py). Правки только в Java-файле в APK не попадут.

Для тестов интерфейса установи Playwright и Chromium.

```sh
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tests/mobile.py
```

Шрифт Manrope распространяется по [лицензии OFL](ui/OFL.txt).
