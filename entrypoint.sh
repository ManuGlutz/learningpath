#!/bin/sh
# Container-Entrypoint: führt vor dem App-Start die Datenbank-Migrationen aus,
# damit Schema und Code nie auseinanderlaufen (gilt für Dev und Prod).
set -e

alembic upgrade head

exec "$@"
