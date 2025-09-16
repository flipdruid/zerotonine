#!/usr/bin/env bash

# python manage.py collectstatic --noinput
# python manage.py migrate --noinput
# python -m gunicorn --bind 0.0.0.0:8000 --workers 3 kmsystem.wsgi:application

set -e

# Optional: wait for database to be ready
sleep 5

# Run migrations and collect static files
python manage.py migrate --noinput --fake-initial
python manage.py collectstatic --noinput
python -m gunicorn --bind 0.0.0.0:8000 --workers 3 --reload core.wsgi:application

# Start Gunicorn
# exec gunicorn core.wsgi:application \
#     --bind 0.0.0.0:8000 \
#     --workers 3 \
#     --timeout 120