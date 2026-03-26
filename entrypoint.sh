#!/usr/bin/env sh
set -eu

alembic upgrade head
exec uvicorn --factory backend.app:create_app --host 0.0.0.0 --port 8000
