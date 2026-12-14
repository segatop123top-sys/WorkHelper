<p align="center">
  <img src="docs/cover.png" width="100%" alt="WorkHelper ULTRA от FEP mods — отыгровки, рынок и учёт смен для Arizona RP">
</p>

# WorkHelper — бесплатный хелпер для Arizona RP

**WorkHelper ULTRA** от **FEP mods** — Lua-скрипт для игроков «Аризона РП» (SA-MP) на ПК. В одном меню собраны RP-отыгровки для работ и больницы, поиск по игровому чату, спидометр, каталог рынка и учёт смен. Для Windows нужны MoonLoader и mimgui.

**FEP Mobile** для Android — отдельная панель с репликами поверх игры. Сообщения отправляешь сам.

<p align="center">
  <a href="https://github.com/segatop123top-sys/WorkHelper/releases"><img alt="Загрузки файлов всех релизов" src="https://img.shields.io/github/downloads/segatop123top-sys/WorkHelper/total?color=ff8647&amp;label=%D0%97%D0%B0%D0%B3%D1%80%D1%83%D0%B7%D0%BA%D0%B8%20%D1%84%D0%B0%D0%B9%D0%BB%D0%BE%D0%B2"></a>
  <a href="https://github.com/segatop123top-sys/WorkHelper/stargazers"><img alt="Звёзды на GitHub" src="https://img.shields.io/github/stars/segatop123top-sys/WorkHelper?style=flat&amp;color=ffc163&amp;label=%D0%97%D0%B2%D1%91%D0%B7%D0%B4%D1%8B"></a>
</p>

<p align="center">
  <strong><a href="https://segatop123top-sys.github.io/WorkHelper/">Сайт WorkHelper</a></strong> ·
  <a href="https://segatop123top-sys.github.io/WorkHelper/#features">Снимки интерфейса</a> ·
  <a href="https://segatop123top-sys.github.io/WorkHelper/#install">Установка</a> ·
  <a href="https://segatop123top-sys.github.io/WorkHelper/#faq">Частые вопросы</a>
</p>

<h2 align="center">Скачать для ПК или Android · PC / Mobile</h2>

<p align="center">
  <a href="https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/WorkHelper-Setup.exe"><img src="docs/pc.svg" width="47%" alt="Скачать WorkHelper ULTRA для PC — Windows x64, EXE"></a>
  &nbsp;
  <a href="https://github.com/segatop123top-sys/WorkHelper/releases/download/mobile-v1.0.0-beta.2/FEP-Mobile-1.0-beta.2.apk"><img src="docs/mobile.svg" width="47%" alt="Скачать FEP Mobile для Android 9+ — APK, бета"></a>
</p>

**[PC · WorkHelper ULTRA 4.4.0](https://github.com/segatop123top-sys/WorkHelper/releases/latest)** открывается в игре командой `/wh`. Введи `/whspeed` для настройки спидометра или `/whchat` для поиска по чату.

[Установщик EXE](https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/WorkHelper-Setup.exe) · [Архив ZIP](https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/WorkHelper.zip) · [Файл Lua](https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/WorkHelper.lua) · [SHA-256 для ПК](https://github.com/segatop123top-sys/WorkHelper/releases/latest/download/SHA256SUMS.txt)

**[Mobile · FEP Mobile 1.0 Beta 2](https://github.com/segatop123top-sys/WorkHelper/releases/tag/mobile-v1.0.0-beta.2)** показывает подсказки поверх Arizona Online на Android. Нажми **«В игру»**, выбери сцену и интервал от 4 до 15 секунд, затем нажми **«Панель и Arizona»**. Кнопка **«Старт»** включает смену реплик по таймеру. Скопируй нужную строку, вставь её в чат и отправь вручную. Изменять игровой клиент или устанавливать Lua на телефон не требуется.

[Скачать APK](https://github.com/segatop123top-sys/WorkHelper/releases/download/mobile-v1.0.0-beta.2/FEP-Mobile-1.0-beta.2.apk) · [HTML без установки](https://github.com/segatop123top-sys/WorkHelper/releases/download/mobile-v1.0.0-beta.2/FEP-Mobile.html) · [ZIP с исходниками](https://github.com/segatop123top-sys/WorkHelper/releases/download/mobile-v1.0.0-beta.2/FEP-Mobile-1.0-beta.2.zip) · [Инструкция и код](mobile/) · [SHA-256 для Android](https://github.com/segatop123top-sys/WorkHelper/releases/download/mobile-v1.0.0-beta.2/SHA256SUMS.txt)

<details>
<summary><b>Посмотреть FEP Mobile на телефоне</b></summary>

![Главная страница, выбор сцены и запуск панели FEP Mobile](mobile/FEP-Mobile-Preview.png)

**Для Android 9+** с актуальным WebView. Для плавающей панели разреши FEP Mobile β2 показ поверх приложений. Вернись и повтори запуск. Если лаунчер не найден, открой его вручную. Панель можно перетаскивать за заголовок. После игры закрой её кнопкой ×. В HTML плавающего окна нет.

У Beta 2 отдельный идентификатор и тестовая подпись. В Beta 1 выбери **Настройки → Экспорт JSON**, затем в Beta 2 нажми **Импорт** и вставь сохранённый текст. [Проверка в эмуляторе Android 15](https://github.com/segatop123top-sys/WorkHelper/actions/runs/49252233995) прошла без игрового клиента. На конкретных устройствах игра или система могут скрывать сторонние окна.

[Пошаговая инструкция](mobile/RELEASE.md) · [Предыдущая бета](https://github.com/segatop123top-sys/WorkHelper/releases/tag/mobile-v1.0.0-beta.1)

</details>

## Автор и поддержка

Если WorkHelper пригодился, нажми **★ Star** вверху страницы GitHub. Так проект будет проще найти в твоём списке избранного.

**Автор WorkHelper и FEP Mobile — FEP mods.** Если делишься хелпером, выкладываешь свою сборку или дорабатываешь код, пожалуйста, укажи автора и [ссылку на проект](https://github.com/segatop123top-sys/WorkHelper). Это просьба в знак уважения к работе автора.

**Все функции бесплатны.** [Поддержка разработки](SUPPORT.md) полностью добровольная. Донаты не дают преимуществ. В WorkHelper открой `/whabout` или `/whsupport`, чтобы скопировать подпись или перейти на страницу поддержки. В FEP Mobile открой настройки или прокрути главную страницу вниз.

## WorkHelper ULTRA для ПК

[Читать код Lua](docs/WorkHelper.lua.txt) · [Код установщика](src/setup.c) · [Все версии](https://github.com/segatop123top-sys/WorkHelper/releases) · [Что нового](CHANGELOG.md)

<p align="center">
  <a href="docs/main.png"><img src="docs/menu.gif" width="100%" alt="WorkHelper 4.2.0 — переключение между главной, редактором объявлений и приёмом в больнице"></a>
  <br>
  <sub>Демонстрация 4.2.0 в тестовой среде. Имена и цены в примере условные.</sub>
</p>

## Новое на ПК · 4.4.0

![Дуга, Лента, Мини и компактная карточка смены](docs/gauges.png)

**`/whspeed`** открывает предпросмотр. Выбери стиль и нажми «Включить спидометр». Сядь в транспорт и закрой меню. Масштаб, палитра, положение и прозрачность фона сохраняются. `/whclean` временно скрывает панели WorkHelper и возвращает их при повторном вводе.

**`/whchat груз склад`** находит строки, где встречаются оба слова. «Фраза» учитывает порядок слов. «По автору» ищет в поле имени. Нажми на результат, чтобы раскрыть текст и скопировать строку. Кнопка «Обновить» заново читает до 100 строк чата SA-MP. Снимок удаляется при закрытии. Если игровой веб-чат недоступен, может отображаться только журнал выплат из диагностики.

**`/wh проверяет связь`** находит отыгровку по тексту. Так же можно искать команды и разделы. Поиск ничего не отправляет.

<details>
<summary><b>Посмотреть настройки и пример поиска</b></summary>

![Предпросмотр спидометра](docs/drive.png)

![Пример поиска по слову «груз»](docs/chat.png)

Экраны отрисованы на тестовых данных. Спидометр выключен по умолчанию и не меняет штатный интерфейс. Настройки сервера могут влиять на показания скорости. Перед использованием сверь [правила Arizona RP](https://forum.arizona-rp.com/threads/9452103/). Отдельного согласования с администрацией нет.

</details>

## Быстрый приём в больнице

**Alt + M** или `/whfast` открывает мини-меню. Если знаешь ID заранее, введи `/whfast 42`. Вверху появятся имя игрока и ID. Проверь их перед началом приёма.

1. Выбери услугу, регион и цену. В «Репликах» можно прочитать сцену до запуска.
2. Нажми **«Начать RP + чат»**. Реплики отправятся автоматически через каждые 4–15 секунд. Кнопки «−» и «+» меняют общий интервал WorkHelper. Команду услуги в чате подтверждаешь сам клавишей Enter.
3. Если нужно дождаться ответа игрока, продолжи сцену через Alt + M или `/whpause`. Для остановки используй F11 или `/whstop`.

В разделе «Настройки» → «Быстрый приём» можно переназначить клавиши, отключить ожидание ответа и включить подсказки `/n`. Подробные реплики адаптированы из Hospital Helper 4.3 от MTG MODS. Короткие сцены и выписка доступны в том же окне.

<details>
<summary><b>Посмотреть мини-меню, список услуг и таймер</b></summary>

<img src="docs/quick.png" width="536" alt="Ввод ID, карточка игрока и настройка интервала отыгровки в тестовой среде">

</details>

## Три режима в одном окне

**Версия 4.4.0 для ПК.** Введи `/wh` и выбери режим в верхней строке. Перед обновлением сохрани свой `WorkHelper.json`. Путь покажет `/whdiag`. [Скачать предыдущую версию 4.3.1](https://github.com/segatop123top-sys/WorkHelper/releases/tag/v4.3.1)

| Режим | Быстрый вход | Что доступно |
| --- | --- | --- |
| [WorkHelper](docs/main.png) | `/whmode 1` | Отыгровки, расценки, рынок и учёт смен. |
| [AutoAd](docs/ads.png) | `/whmode 2` или `/whad` | Подготовка объявлений из торгового плана, 11 каналов и до 48 шаблонов. |
| [Больница](docs/clinic.png) | `/whmode 3` или `/whmed` | Поиск игроков рядом, очередь и [карточка пациента](docs/card.png). Команда `/whmed 42` сразу откроет карточку для ID 42. |

<details>
<summary><b>Как перенести шаблоны и цены из отдельных помощников</b></summary>

Останови таймеры старых помощников, закрой игру и перенеси их файлы `.lua` за пределы `moonloader`. Оставь файлы настроек на месте. Переключатель меняет разделы внутри WorkHelper. Уже запущенные сторонние скрипты продолжат работать независимо.

- В шаблонах AutoAd импортируй тексты из `moonloader\config\autoad.json`. Повторы и таймеры пропускаются.
- В приёмной нажми «Сравнить цены с Hospital Helper». Проверь отличия от `moonloader\Hospital Helper\Settings.json` перед переносом. В текущем сеансе перенос можно отменить до следующего редактирования прайса.

Оба файла настроек используются только для чтения.

</details>

<details>
<summary><b>Как управлять отправкой объявлений</b></summary>

Автоотправка изначально выключена. «Вставить в чат» подготавливает текст, который ты отправляешь клавишей Enter. Если правила сервера разрешают серию, выбери от 1 до 5 отправок и интервал от 60 до 3600 секунд. После подтверждения первая отправка произойдёт через 3 секунды. Радиостанцию и оплату подтверждаешь сам.

**Закрытие окна не остановит серию.** Для остановки введи `/whadstop` или `/whstop`. При смене раздела серия тоже отменяется.

</details>

## Первый запуск на ПК

1. Установи **MoonLoader** и **mimgui**. Для автоматического учёта по событиям сервера понадобится **SAMP.Lua**.
2. Запусти установщик и проверь найденную папку `moonloader`. Перед заменой он сохранит предыдущую версию. В `Program Files` Windows может попросить подтверждение прав.
3. Запусти игру или перезапусти её, если она уже была открыта. Введи **`/wh`** и выбери шесть нужных разделов через «Настроить».

Установщик без цифровой подписи. Для ручной установки сохрани старый скрипт отдельно и скопируй только `WorkHelper.lua` в `moonloader`. Устанавливать оба варианта не нужно.

## Как проверить сборку для ПК

[GitHub Actions](https://github.com/segatop123top-sys/WorkHelper/actions/workflows/release.yml) собирает установщик из исходников и проверяет, что в EXE встроена точная копия [WorkHelper.lua](WorkHelper.lua). У каждого [релиза для ПК](https://github.com/segatop123top-sys/WorkHelper/releases) есть ссылка на исходный коммит, журнал проверок и контрольные суммы.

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
| Чтение и фильтрация чата | [Снимок в памяти](docs/WorkHelper.lua.txt#L3978-L4059) |
| Расчёт скорости и отрисовка | [Поездка и панель](docs/WorkHelper.lua.txt#L4256-L4349) |
| Путь к настройкам и локальному профилю | [Хранение данных](docs/WorkHelper.lua.txt#L149-L224) |
| Отправка реплик и команда остановки | [Отыгровки](docs/WorkHelper.lua.txt#L2257-L2297) · [Команды](docs/WorkHelper.lua.txt#L7516-L7542) |
| Импорт шаблонов и управление сериями | [Импорт](docs/WorkHelper.lua.txt#L5765-L5788) · [Таймер](docs/WorkHelper.lua.txt#L5789-L5849) |
| Перенос цен и поиск игроков в больнице | [Сравнение и отмена](docs/WorkHelper.lua.txt#L6031-L6077) · [Игроки рядом](docs/WorkHelper.lua.txt#L6083-L6110) |
| Горячая клавиша и RP в мини-меню | [Клавиши](docs/WorkHelper.lua.txt#L6478-L6506) · [Реплики, паузы и команды](docs/WorkHelper.lua.txt#L6630-L6723) |
| Загрузка цен по ID сервера и предмета | [Запрос к ArizonaMarket.fun](docs/WorkHelper.lua.txt#L5324-L5346) |
| Страница автора и ссылки | [О проекте](docs/WorkHelper.lua.txt#L7036-L7077) |
| Проверка обновлений, отключённая в 4.4.0 | [Условия запуска](docs/WorkHelper.lua.txt#L5602-L5612) |

[Версия для чтения](docs/WorkHelper.lua.txt) пропускает строки трёх таблиц рынка и байты трёх PNG. [Проверка](tools/review.py) заново создаёт эту версию из полного скрипта и сравнивает каждый байт. В первых строках указан SHA-256 полного файла. Для установки используй только `WorkHelper.lua`.

</details>

<details>
<summary><b>Собрать установщик самостоятельно</b></summary>

Скачай исходники нужного тега и открой корень проекта в Ubuntu 24.04 x64. Для 4.4.0 выполни следующие команды.

```bash
sudo apt-get update
sudo apt-get install gcc binutils binutils-mingw-w64-x86-64 python3 luajit liblua5.4-0
python3 tools/release.py --tag v4.4.0
(cd dist && sha256sum --check SHA256SUMS.txt)
```

Результат появится в папке `dist`. Последняя команда проверяет целостность локальной сборки. Версии компилятора и компоновщика могут повлиять на хеш EXE. Их можно сверить с журналом релиза. [Тесты скрипта](tests/test.lua.txt) и [сценарии установщика](src/test_setup.py) используют симуляцию игры и Windows.

</details>

## Что открыть

| Задача | Команда | Что можно сделать |
| --- | --- | --- |
| Приборы | `/whspeed` | Включи спидометр, настрой вид и карточку смены. |
| Чат | `/whchat` | Ищи по фразе, автору и словам. |
| Хелпер | `/whfind` | Найди команду, сцену или услугу. |
| Автор и поддержка | `/whabout` или `/whsupport` | Скопируй подпись автора или открой [страницу проекта](SUPPORT.md). |
| Отыгровки | `/whstudio` | Собери сцену, проверь реплики и добавь её в избранное. |
| Расценки | `/whprice` | Укажи свои тарифы для 17 организаций и подготовь счёт. |
| Каталог | `/whmarket 554` | Найди предмет по ID или словам среди 10 845 позиций. |
| Лавки | `/whlive 554` | Выбери сервер и запроси предложения по предмету. |
| Задачи | `/whtasks` | Сохрани заметки и поставь напоминание на смену. |
| Оформление | `/whstyle` | Измени тему, скорость переходов и панораму. |

Для паузы во время отыгровки введи `/whpause`, для остановки — `/whstop`. Перед отправкой реплик проверь правила своего сервера.

<details>
<summary><b>Ночная панорама и настройки</b></summary>

Нажми на луну на главной, чтобы включить ночной вид. В настройках можно выбрать смену фона по времени компьютера. На этих двух снимках показана версия 4.1.0.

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
