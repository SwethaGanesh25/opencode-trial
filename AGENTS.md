# AGENTS.md

## Setup & commands
- Django 6.1.4 on Python 3.14; dependencies exist only in `.venv` (no `requirements.txt`/`pyproject.toml`). Always use the active `.venv` interpreter: activate `.venv\Scripts\activate` then `python manage.py ...`, or call `".venv/Scripts/python.exe" manage.py ...` directly (quote paths — repo root contains a space). System Python has no Django.
- `manage.py` sets `DJANGO_SETTINGS_MODULE=config.settings`. `config/` is the project package: settings, root URLconf (`config/urls.py` wires only `admin/`), and wsgi/asgi entrypoints.

## App layout & workflow
- `core/` is the existing Django app (currently an empty `startapp` scaffold: blank models/views/tests/admin) and is **not** in `INSTALLED_APPS`. Add `'core'` to `INSTALLED_APPS` in `config/settings.py` before using its models, migrations, or tests.
- Keep new models, views, forms, URLs, and templates inside `core/` (e.g. `core/urls.py`, `core/templates/`); wire app URLs into `config/urls.py`.
- After model changes, run `python manage.py makemigrations` then `python manage.py migrate`.
- Write unit tests in `core/tests.py` and run `python manage.py test` before finishing (`python manage.py test core.tests` for a focused run). There are currently 0 tests; Django's test runner creates its own test database.
- `db.sqlite3` is committed and already migrated for Django's built-in apps, with no superuser; run `python manage.py createsuperuser` if `/admin/` login is needed.

## Quirks
- Django 6.1 email config is `MAILERS` in `config/settings.py` (console backend). Do not add `EMAIL_BACKEND` alongside it — accessing `EMAIL_BACKEND` then raises `AttributeError`.
- `config/settings.py` is dev-only: `DEBUG = True`, `ALLOWED_HOSTS = []`, hardcoded insecure `SECRET_KEY`.
- No README, CI, linter, formatter, or root `.gitignore`; compiled `__pycache__/*.pyc` files are tracked in git.
