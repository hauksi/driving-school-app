#!/bin/sh
# Seed the database on first start only. seed.py drops and recreates every
# table, so it must never run against a database that already holds users.
set -e

db_path=""
case "$DATABASE_URL" in
  sqlite*:///*) db_path="/${DATABASE_URL#*:////}" ;;
esac

if [ "${FORCE_RESEED:-false}" = "true" ] || { [ -n "$db_path" ] && [ ! -s "$db_path" ]; }; then
  echo "Seeding database ${db_path:-($DATABASE_URL)} ..."
  python seed.py
fi

if [ "${SECRET_KEY:-}" = "" ] || [ "$SECRET_KEY" = "dev-secret-key-change-in-production" ]; then
  echo "WARNING: SECRET_KEY is not set; login tokens use the insecure development key." >&2
fi

exec "$@"
