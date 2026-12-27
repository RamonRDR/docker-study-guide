"""Start Stockyard 0.2.0 from a clean clone: create the local password, start everything and wait."""
import secrets
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
PASSWORD = FOLDER / "secrets" / "db_password.txt"


def create_password(path=PASSWORD):
    """Create the password file once. An existing file is never changed."""
    if path.exists():
        return False
    path.parent.mkdir(exist_ok=True)
    path.write_text(secrets.token_urlsafe(24), encoding="utf-8")
    # The containers read the file as regular users with other numbers.
    path.chmod(0o644)
    return True


def main():
    print("password file: " + ("created" if create_password() else "already there"), flush=True)
    return subprocess.run(["docker", "compose", "--file", str(FOLDER / "compose.yaml"), "up",
                           "--build", "--detach", "--wait", "--wait-timeout", "120"]).returncode


if __name__ == "__main__":
    sys.exit(main())
