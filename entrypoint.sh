#!/bin/bash
set -e
if [ -f /app/.env ]; then
  export $(grep -v '^#' /app/.env | xargs -d '\n')
fi
echo "Waiting for Postgres at $POSTGRES_HOST:$POSTGRES_PORT..."
until nc -z "$POSTGRES_HOST" "$POSTGRES_PORT"; do
  sleep 1
done
echo "Postgres is up."
python manage.py migrate --noinput
python manage.py bootstrap_app || true
python manage.py runserver 0.0.0.0:8000
