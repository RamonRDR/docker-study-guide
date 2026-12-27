"""Apply each SQL file of migrations/ once, in order. Running it again changes nothing."""
from pathlib import Path

from app.database import connect

FOLDER = Path(__file__).resolve().parents[1] / "migrations"


def migrate(connection, folder=FOLDER):
    """Return the names applied now. One transaction covers them all."""
    applied = []
    with connection.transaction():
        # Two migrations started together wait for each other here.
        connection.execute("SELECT pg_advisory_xact_lock(20260101)")
        connection.execute("CREATE TABLE IF NOT EXISTS schema_migrations (name TEXT PRIMARY KEY)")
        done = {name for name, in connection.execute("SELECT name FROM schema_migrations")}
        for path in sorted(folder.glob("*.sql")):
            if path.name not in done:
                connection.execute(path.read_text(encoding="utf-8"))
                connection.execute("INSERT INTO schema_migrations VALUES (%s)", (path.name,))
                applied.append(path.name)
    return applied


if __name__ == "__main__":
    with connect() as database:
        names = migrate(database)
    print("applied: " + ", ".join(names) if names else "nothing to apply")
