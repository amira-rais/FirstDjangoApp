# FirstDjangoApp

## Prerequisites

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)

## Run locally

```powershell
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Set `DJANGO_SECRET_KEY` to a private, randomly generated value before deploying.
The default key is only for local development.