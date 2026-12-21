#!/bin/bash
set -e

python3 -m venv /tmp/build_venv
/tmp/build_venv/bin/pip install --no-cache-dir -r requirements.txt
/tmp/build_venv/bin/python manage.py collectstatic --noinput --clear

mkdir -p staticfiles_build/static staticfiles_build/media
cp -r staticfiles/. staticfiles_build/static/
cp -r media/. staticfiles_build/media/
