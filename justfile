set windows-shell := ["powershell.exe", "-NoLogo", "-Command"]
set shell := ["sh", "-c"]

lint:
    uv run ruff format
    uv run ruff check --fix
    uv run lint-imports
    uv run ty check

migrate:
    uv run alembic upgrade head

makemigrations name:
    uv run alembic revision --autogenerate -m "{{ replace(name, "_", " ") }}"

up-deps:
    docker compose up -d

up-all:
    docker compose --profile=production up -d --build --force-recreate

down:
    docker compose --profile=production down

run:
    uv run alembic upgrade head
    uv run uvicorn --factory backend.app:create_app --host 127.0.0.1 --port 8000 --reload

test: up-deps migrate
    uv run pytest

test-cov: up-deps migrate
    uv run pytest --cov=backend
