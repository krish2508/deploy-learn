#!/bin/sh
set -e

echo "Waiting for Postgres at ${DATABASE_URL:-db:5432} ..."

# loop until Python can connect using psycopg2
until python - <<'PY' 2>/dev/null
import os, sys, time
import psycopg2
dsn = os.getenv("DATABASE_URL", "postgresql+psycopg2://taskuser:taskpass@db:5432/tasks_db")
# psycopg2 expects a DSN without the sqlalchemy prefix:
if dsn.startswith("postgresql+psycopg2://"):
    dsn = dsn.replace("postgresql+psycopg2://", "postgresql://")
try:
    # connect (timeout short)
    conn = psycopg2.connect(dsn, connect_timeout=3)
    conn.close()
    sys.exit(0)
except Exception:
    sys.exit(1)
PY
do
  echo "Postgres is unavailable - sleeping 1s"
  sleep 1
done

echo "Postgres is up — starting gunicorn"
exec gunicorn -b 0.0.0.0:5000 app:app
