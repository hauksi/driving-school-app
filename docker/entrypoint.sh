#!/bin/sh
# Rebuild the question database from data/ on every start. It holds only static
# content (progress is kept in each visitor's browser), so this is safe and
# makes new questions and pictures show up after an upgrade.
set -e

echo "Seeding database ..."
python seed.py

exec "$@"
