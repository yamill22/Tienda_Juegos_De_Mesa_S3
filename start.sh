#!/bin/sh
set -e

mkdir -p "$RAILWAY_VOLUME_MOUNT_PATH/media"

if [ ! -f "$RAILWAY_VOLUME_MOUNT_PATH/db.sqlite3" ]; then
    cp db.sqlite3 "$RAILWAY_VOLUME_MOUNT_PATH/db.sqlite3"
    cp -a media/. "$RAILWAY_VOLUME_MOUNT_PATH/media/"
fi

python manage.py collectstatic --noinput
python manage.py migrate

exec gunicorn config.wsgi:application --bind 0.0.0.0:${PORT:-8080}