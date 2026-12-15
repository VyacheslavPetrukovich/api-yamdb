# YaMDb — каталог произведений и API отзывов

YaMDb помогает выбрать, что посмотреть, почитать или послушать. Гость может найти произведение по названию, жанру, категории или году, посмотреть его рейтинг и прочитать отзывы. После регистрации пользователь может оценить произведение, оставить отзыв и обсудить его в комментариях.

Учебный проект трёх разработчиков Яндекс Практикума.

## Мой вклад — каталог произведений

Я, Вячеслав Петрукович, реализовал часть API, которая связывает произведения с категориями и жанрами.

- Спроектировал модели произведения, категории и жанра. У произведения одна категория и может быть несколько жанров.
- Реализовал API каталога, фильтрацию по категории, жанру и году и поиск по фрагменту названия. Подключил постраничную выдачу.
- Написал команду Django `import_csv`. Она загружает справочники, затем произведения и связи с жанрами, сохраняя идентификаторы из исходных файлов.

[Коммит с реализацией каталога](https://github.com/VyacheslavPetrukovich/api-yamdb/commit/2bbea0201b70ea9ca83ee8888fed3132c24afb7b) · [Фильтры каталога](api_yamdb/api/filters.py) · [Импорт CSV](api_yamdb/reviews/management/commands/import_csv.py)

## Стек

| Компонент | Технологии |
| --- | --- |
| Приложение и API | Python 3.12, Django 5.1, Django REST Framework 3.15 |
| Хранение и выборка данных | SQLite, Django ORM, django-filter |
| Аутентификация | JWT, Simple JWT |
| Проверка API | pytest, pytest-django |

## Локальный запуск

Понадобятся Git и Python 3.12. Команды установки и запуска выполняются из корня репозитория.

```sh
git clone https://github.com/VyacheslavPetrukovich/api-yamdb.git
cd api-yamdb
```

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux и macOS**

```sh
python3.12 -m venv .venv
source .venv/bin/activate
```

**Установка и первый запуск** — после активации окружения команды одинаковы для обеих систем.

```sh
python -m pip install -r requirements.txt
python api_yamdb/manage.py migrate
python api_yamdb/manage.py import_csv
python api_yamdb/manage.py runserver
```

Миграции создают локальную базу SQLite. Выполните `import_csv` один раз на пустой базе: команда добавляет 32 произведения и связанные справочники. Для следующих запусков достаточно последней команды.

## Как попробовать API

Откройте каталог в браузере. В ответе поле `count` показывает общее число найденных произведений, а `results` содержит текущую страницу. Попробуйте добавить `?category=movie`, чтобы вывести только фильмы. [Каталог на локальном сервере](http://127.0.0.1:8000/api/v1/titles/) · [Документация ReDoc](http://127.0.0.1:8000/redoc/)

| Запрос | Результат |
| --- | --- |
| `GET /api/v1/titles/?category=book` | Книги из каталога |
| `GET /api/v1/titles/{id}/reviews/` | Отзывы о выбранном произведении |
| `POST /api/v1/auth/signup/` | Регистрация по полям `username` и `email`. При локальном запуске письмо с кодом сохраняется в `api_yamdb/sent_emails/` |
| `POST /api/v1/auth/token/` | JWT в обмен на `username` и `confirmation_code`. Для запросов с авторизацией передайте заголовок `Authorization: Bearer <token>` |

## Тесты

В активированном окружении выполните команду из корня проекта.

```sh
python -m pytest
```

## Команда

[Вячеслав Петрукович](https://github.com/VyacheslavPetrukovich) · [Андрей Бурков](https://github.com/Micro-Ice88) · [Александр Голубятников](https://github.com/AlexandrGolubyatnikov)

В этой копии сохранена история командной разработки. [Командный репозиторий](https://github.com/Micro-Ice88/api-yamdb) · [Лицензия MIT](LICENSE)
