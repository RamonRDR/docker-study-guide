"""Open connections to PostgreSQL. The password comes from a file, never from a variable."""
import os
from pathlib import Path

import psycopg


def connect():
    password = Path(os.environ["DB_PASSWORD_FILE"]).read_text(encoding="utf-8").strip()
    return psycopg.connect(host=os.environ.get("DB_HOST", "db"), port=os.environ.get("DB_PORT", "5432"),
                           dbname=os.environ.get("DB_NAME", "stockyard"),
                           user=os.environ.get("DB_USER", "stockyard"),
                           password=password, connect_timeout=3)
