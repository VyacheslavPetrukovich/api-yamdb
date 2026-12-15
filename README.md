# YaMDb — API каталога произведений и отзывов

Командный учебный проект трёх разработчиков. Читатель может найти книгу, фильм или музыкальное произведение в каталоге, посмотреть рейтинг и прочитать отзывы. После регистрации можно поставить оценку, написать отзыв и обсудить его в комментариях.

## Мой вклад

Я, Вячеслав Петрукович, отвечал за каталог произведений.

- Создал модели произведений, категорий и жанров и реализовал API для работы с ними.
- Добавил фильтрацию каталога по категории, жанру и году и поиск по фрагменту названия.
- Написал команду Django для импорта категорий, жанров, произведений и связей между произведениями и жанрами из CSV.

[Коммит с реализацией каталога](https://github.com/VyacheslavPetrukovich/api-yamdb/commit/2bbea0201b70ea9ca83ee8888fed3132c24afb7b)

## Локальный запуск

Из каталога, где вы храните проекты, выполните команды в PowerShell.

```powershell
git clone https://github.com/VyacheslavPetrukovich/api-yamdb.git
cd api-yamdb
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe api_yamdb/manage.py migrate
.\.venv\Scripts\python.exe api_yamdb/manage.py runserver
```

[Документация API на локальном сервере](http://127.0.0.1:8000/redoc/)

## Авторы

- Вячеслав Петрукович — [VyacheslavPetrukovich](https://github.com/VyacheslavPetrukovich)
- Андрей Бурков — [Micro-Ice88](https://github.com/Micro-Ice88)
- Александр Голубятников — [AlexandrGolubyatnikov](https://github.com/AlexandrGolubyatnikov)

[Командный репозиторий](https://github.com/Micro-Ice88/api-yamdb) · [Лицензия](LICENSE)
