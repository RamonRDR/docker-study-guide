"""Start the PostgreSQL project as a learner does, and check what the guide promises about it."""
import json
import subprocess
import sys
import uuid

from scripts.compose_contract import ROOT, STACK
from scripts.container_smoke import ENVIRONMENT, call, docker, expect

SMOKE = "stockyard-stack-" + uuid.uuid4().hex[:8]
PASSWORD = STACK.parent / "secrets" / "db_password.txt"
TESTS = STACK.with_name("compose.test.yaml")
STACK_ENVIRONMENT = dict(ENVIRONMENT, COMPOSE_PROJECT_NAME=SMOKE)


def compose(*args, project=SMOKE, files=(STACK,), **options):
    names = [part for file in files for part in ("-f", str(file))]
    return docker("compose", "-p", project, *names, *args, **options)


def start():
    subprocess.run([sys.executable, str(STACK.parent / "start.py")], check=True, cwd=ROOT,
                   env=STACK_ENVIRONMENT, timeout=600)


def run():
    start()
    expect("the API and the database answer", call("GET", "/health"), (200, {"status": "ok"}))
    item = {"sku": "BOLT-M8", "quantity": 99}
    expect("an item is replaced", call("POST", "/items", item), (201, item))

    start()
    expect("starting again repeats no migration", compose("run", "--rm", "migrate").stdout.strip(), "nothing to apply")
    expect("the data is still there", call("GET", "/items"), (200, [item, {"sku": "NUT-M8", "quantity": 30}]))

    password = PASSWORD.read_text(encoding="utf-8").strip()
    containers = compose("ps", "--all", "--quiet").stdout.split()
    expect("three containers, none running as root",
           sorted(docker("inspect", "--format", "{{.Config.User}}", name).stdout.strip() for name in containers),
           ["10001:10001", "10001:10001", "70:70"])
    expect("the password is not in the configuration or in the logs",
           password in docker("inspect", *containers).stdout + compose("logs").stdout, False)
    ports = [json.loads(docker("inspect", "--format", "{{json .HostConfig.PortBindings}}", name).stdout)
             for name in containers]
    expect("only one port is published", sum(len(port or {}) for port in ports), 1)

    compose("stop", "db")
    try:
        call("GET", "/health")
        status = 200
    except OSError as error:
        status = getattr(error, "code", None)
    expect("without the database, the API says that it is unavailable", status, 503)

    tests = compose("run", "--rm", "tests", project=SMOKE + "-test", files=(STACK, TESTS), check=False)
    expect("the integration tests pass with a database of their own", (tests.returncode, "OK" in tests.stderr), (0, True))


if __name__ == "__main__":
    existed = PASSWORD.exists()
    try:
        run()
    except BaseException:
        print(compose("logs", "--no-color", check=False).stdout[-3000:])
        raise
    finally:
        compose("down", "--volumes", "--remove-orphans", "--rmi", "local", check=False)
        compose("down", "--volumes", "--remove-orphans", project=SMOKE + "-test", files=(STACK, TESTS), check=False)
        if not existed:
            PASSWORD.unlink(missing_ok=True)
