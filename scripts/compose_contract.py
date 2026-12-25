"""Check the Compose file as the Docker client resolves it. No Docker engine is needed.

The Windows runner of GitHub Actions has the Docker client, but CI does not count on it to run
Linux containers. This check covers what Windows can prove; container_smoke covers the rest.
"""
import json
import os
import subprocess
import sys
from pathlib import Path

COMPOSE = Path(__file__).resolve().parents[1] / "stockyard" / "compose.yaml"


def load(path=COMPOSE):
    environment = {k: v for k, v in os.environ.items() if not k.upper().startswith("STOCKYARD_")}
    result = subprocess.run(["docker", "compose", "-f", str(path), "config", "--format", "json"],
                            check=True, capture_output=True, timeout=60, env=environment)
    return json.loads(result.stdout)


def contract_errors(config):
    errors = []
    services = config.get("services", {})
    if set(services) != {"api"}:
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
    if "data" not in config.get("volumes", {}):
        errors.append("missing data volume")
    return errors


if __name__ == "__main__":
    problems = contract_errors(load())
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Compose contract: %d errors." % len(problems))
    raise SystemExit(bool(problems))
