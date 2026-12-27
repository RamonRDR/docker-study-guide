"""Check the Compose file as the Docker client resolves it. No Docker engine is needed.

The Windows runner of GitHub Actions has the Docker client, but CI does not count on it to run
Linux containers. This check covers what Windows can prove; container_smoke covers the rest.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPOSE = ROOT / "stockyard" / "compose.yaml"
STACK = ROOT / "stockyard-postgresql" / "compose.yaml"
STACK_SERVICES = ("api", "db", "migrate")


def load(*paths):
    files = [part for path in paths or (COMPOSE,) for part in ("-f", str(path))]
    environment = {k: v for k, v in os.environ.items() if not k.upper().startswith("STOCKYARD_")}
    result = subprocess.run(["docker", "compose", *files, "config", "--format", "json"],
                            check=True, capture_output=True, timeout=60, env=environment)
    return json.loads(result.stdout)


def contract_errors(config, expected=("api",), volumes=("data",)):
    errors = []
    services = config.get("services", {})
    if set(services) != set(expected):
        errors.append("unexpected services: " + ", ".join(sorted(services)))
    for name, service in sorted(services.items()):
        for port in service.get("ports", []):
            if port.get("host_ip") != "127.0.0.1":
                errors.append(name + ": port published beyond this machine")
        if service.get("privileged"):
            errors.append(name + ": privileged container")
        if service.get("read_only") is not True:
            errors.append(name + ": writable root filesystem")
        if service.get("cap_drop") != ["ALL"] or service.get("cap_add"):
            errors.append(name + ": Linux capabilities not dropped")
        if "no-new-privileges:true" not in service.get("security_opt", []):
            errors.append(name + ": privilege escalation allowed")
        for volume in service.get("volumes", []):
            if volume.get("type") != "volume":
                errors.append(name + ": only named volumes are allowed")
        if service.get("network_mode") == "host":
            errors.append(name + ": host network")
    errors.extend("missing %s volume" % name for name in volumes if name not in (config.get("volumes") or {}))
    return errors


def stack_errors(config):
    """The PostgreSQL project: only the API is reachable, and the password is only in a file."""
    errors = contract_errors(config, STACK_SERVICES)
    services = config.get("services", {})
    errors.extend(name + ": port published" for name in ("db", "migrate") if services.get(name, {}).get("ports"))
    if list(services.get("db", {}).get("networks") or {}) != ["back"] or \
            (config.get("networks") or {}).get("back", {}).get("internal") is not True:
        errors.append("db: reachable beyond the internal network")
    for name, service in sorted(services.items()):
        if any(key.endswith("PASSWORD") for key in service.get("environment") or {}):
            errors.append(name + ": password in a variable")
    return errors


if __name__ == "__main__":
    problems = contract_errors(load()) + stack_errors(load(STACK))
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Compose contract: %d errors." % len(problems))
    raise SystemExit(bool(problems))
