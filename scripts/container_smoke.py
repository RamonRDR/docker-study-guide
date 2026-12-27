"""Run Stockyard in real Linux containers and check what the guide promises about them."""
import json
import os
import subprocess
import time
import urllib.error
import urllib.request
import uuid

from scripts.compose_contract import COMPOSE

PROJECT = "stockyard-smoke-" + uuid.uuid4().hex[:8]
PORT = os.environ.get("SMOKE_PORT", "18080")
ENVIRONMENT = dict(os.environ, STOCKYARD_PORT=PORT)


def docker(*args, check=True, timeout=300):
    result = subprocess.run(["docker", *args], capture_output=True, text=True,
                            timeout=timeout, env=ENVIRONMENT)
    if check and result.returncode:
        raise RuntimeError("docker %s failed:\n%s" % (" ".join(args), result.stderr[-3000:]))
    return result


def compose(*args, **options):
    return docker("compose", "-p", PROJECT, "-f", str(COMPOSE), *args, **options)


def call(method, path, payload=None):
    body = None if payload is None else json.dumps(payload).encode()
    request = urllib.request.Request("http://127.0.0.1:%s%s" % (PORT, path), body,
                                     {"Content-Type": "application/json"}, method=method)
    # Never send this local request through a proxy.
    with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(request, timeout=10) as reply:
        return reply.status, json.loads(reply.read())


def expect(label, actual, expected):
    if actual != expected:
        raise AssertionError("%s: expected %r, got %r" % (label, expected, actual))
    print("ok  " + label)


def run():
    compose("build", timeout=600)
    compose("up", "--detach", "--wait", "--wait-timeout", "60")
    expect("the API answers when Compose says it is healthy", call("GET", "/health"), (200, {"status": "ok"}))
    item = {"sku": "BOLT-M8", "quantity": 12}
    expect("an item is stored", call("POST", "/items", item), (201, item))

    expect("the process is not root", compose("exec", "-T", "api", "id", "-u").stdout.strip(), "10001")
    write = compose("exec", "-T", "api", "python", "-c", "open('/srv/x', 'w')", check=False)
    expect("the root filesystem is read-only",
           (write.returncode != 0, "Read-only file system" in write.stderr), (True, True))

    old = compose("ps", "--quiet", "api").stdout.strip()
    compose("up", "--detach", "--wait", "--wait-timeout", "60", "--force-recreate")
    new = compose("ps", "--quiet", "api").stdout.strip()
    expect("the container was replaced", bool(old and new and old != new), True)
    expect("the data survives in the volume", call("GET", "/items"), (200, [item]))

    started = time.monotonic()
    compose("stop", "--timeout", "10")
    seconds = time.monotonic() - started
    code = docker("inspect", "--format", "{{.State.ExitCode}}", new).stdout.strip()
    expect("the stop signal ends the process cleanly (exit 0, before the 10 s limit)",
           (code, seconds < 9), ("0", True))

    compose("down", "--volumes")
    expect("the volume is gone after down --volumes",
           docker("volume", "ls", "--quiet", "--filter", "name=" + PROJECT).stdout.strip(), "")


if __name__ == "__main__":
    try:
        run()
    except BaseException:
        print(compose("logs", "--no-color", check=False).stdout[-3000:])
        raise
    finally:
        compose("down", "--volumes", "--remove-orphans", check=False)
    print("Container smoke: 8 checks passed.")
