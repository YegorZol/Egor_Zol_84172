# Минисервис статей

Учебный проект на Django для просмотра, создания и редактирования статей. Данные хранятся в SQLite.

## Запуск

```bash
cd vuz-trpo
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Откройте [http://127.0.0.1:8000/articles/](http://127.0.0.1:8000/articles/).

## Страницы

- `/articles` и `/articles/` — список статей
- `/articles/create` — создание статьи
- `/articles/<id>/edit` — редактирование статьи

Для запуска тестов: `python manage.py test`.
