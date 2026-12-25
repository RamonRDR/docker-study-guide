"""Check the file you repaired in an exercise. Standard library only.

    python practice/check.py m00/the-stockyard-project
    python practice/check.py m00/running-stockyard --run

Without --run, the file is only read. With --run, it is also built and started with Docker, and
everything the checker creates is removed at the end. Passing does not prove that an image is secure.
"""
import argparse
import json
import os
import re
import socket
import subprocess
import sys
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.compose_contract import contract_errors, load  # noqa: E402

PRACTICE = ROOT / "practice"
EXERCISE_ID = re.compile(r"m[0-9]{2}/[a-z0-9]+(?:-[a-z0-9]+)*")
PINNED = re.compile(r"[a-z0-9./_-]+(?::[0-9]+/[a-z0-9./_-]+)?:[A-Za-z0-9._-]+@sha256:[0-9a-f]{64}")


def instructions(text):
    """Return (NAME, arguments) for each instruction, with continued lines joined."""
    result, pending = [], ""
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        if line.endswith("\\"):
            pending += line[:-1] + " "
            continue
        name, _, arguments = (pending + line).strip().partition(" ")
        result.append((name.upper(), " ".join(arguments.split())))
        pending = ""
    return result


def dockerfile_errors(text, required=()):
    errors, stages, stage = [], {}, None
    for name, arguments in instructions(text):
        if name == "FROM":
            words = [word for word in arguments.split() if not word.startswith("--")]
            source = words[0] if words else ""
            parent = stages.get(source.lower())
            if parent is None and not PINNED.fullmatch(source):
                errors.append("FROM without tag and digest: " + source)
            # A stage that starts from an earlier one inherits its user and command.
            stage = {"user": parent["user"], "cmd": parent["cmd"]} if parent else {"user": "", "cmd": ""}
            stage["lines"] = []
            if len(words) == 3 and words[1].upper() == "AS":
                stages[words[2].lower()] = stage
        elif stage is not None:
            stage["lines"].append((name + " " + arguments).strip())
            if name in ("USER", "CMD"):
                stage[name.lower()] = arguments
    if stage is None:
        return ["no FROM instruction"]
    if stage["user"].split(":")[0] in ("", "root", "0"):
        errors.append("the final stage runs as root")
    try:
        command = json.loads(stage["cmd"])
    except ValueError:
        command = None
    if not isinstance(command, list) or not command or not all(isinstance(word, str) for word in command):
        errors.append("the final CMD is not in exec form")
    errors.extend("missing instruction: " + line for line in required if line not in stage["lines"])
    return errors


def compose_errors(config):
    errors = contract_errors(config)
    api = config.get("services", {}).get("api", {})
    if 8080 not in [port.get("target") for port in api.get("ports", [])]:
        errors.append("api: container port 8080 is not published")
    if "/data" not in [volume.get("target") for volume in api.get("volumes", [])]:
        errors.append("api: no volume at /data")
    return errors


def read_exercise(name):
    if not EXERCISE_ID.fullmatch(name) or not (PRACTICE / name / "exercise.json").is_file():
        raise ValueError("unknown exercise: " + name)
    return json.loads((PRACTICE / name / "exercise.json").read_text(encoding="utf-8"))


def file_errors(exercise, path):
    if exercise["kind"] == "dockerfile":
        return dockerfile_errors(path.read_text(encoding="utf-8"), exercise.get("required", ()))
    return compose_errors(load(path))


def docker(*args, check=True, environment=None):
    result = subprocess.run(["docker", *args], capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=600, env=environment)
    if check and result.returncode:
        raise RuntimeError("docker %s failed:\n%s" % (args[0], result.stderr[-2000:]))
    return result.stdout.strip()


def run_dockerfile(path):
    """Build the image with Stockyard's files and check it in a container without a network."""
    image = "stockyard-check:" + uuid.uuid4().hex[:12]
    try:
        docker("build", "--quiet", "--tag", image, "--file", str(path), str(ROOT / "stockyard"))
        code = "import os, app.server; print(os.getuid())"
        user = docker("run", "--rm", "--network", "none", "--cap-drop", "ALL", image, "python", "-c", code)
        return [] if user.isdigit() and user != "0" else ["the container runs as root"]
    finally:
        docker("image", "rm", "--force", image, check=False)


def run_compose(path):
    """Start the project under a name of its own, call the API from this machine and remove it."""
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = str(probe.getsockname()[1])
    environment = dict(os.environ, STOCKYARD_PORT=port)
    project = ("compose", "-p", "stockyard-check-" + uuid.uuid4().hex[:12], "-f", str(path))
    try:
        docker(*project, "up", "--build", "--detach", "--wait", "--wait-timeout", "60", environment=environment)
        # Never send this local request through a proxy.
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open("http://127.0.0.1:%s/health" % port, timeout=10) as reply:
            return [] if json.load(reply) == {"status": "ok"} else ["the API gave an unexpected answer"]
    except OSError as error:
        return ["the API did not answer on this machine: %s" % error]
    finally:
        docker(*project, "down", "--volumes", "--rmi", "all", check=False, environment=environment)


def run_errors(exercise, path):
    return (run_dockerfile if exercise["kind"] == "dockerfile" else run_compose)(path)


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Check the file you repaired in an exercise.")
    parser.add_argument("exercise", help="for example: m00/the-stockyard-project")
    parser.add_argument("--run", action="store_true", help="also build and start it with Docker")
    options = parser.parse_args(arguments)
    try:
        exercise = read_exercise(options.exercise)
        path = PRACTICE / options.exercise / "start" / exercise["file"]
        print("Checking " + path.relative_to(ROOT).as_posix())
        errors = file_errors(exercise, path)
        if options.run and not errors:
            errors = run_errors(exercise, path)
    except subprocess.CalledProcessError as error:
        errors = ["Docker could not read the file: " + error.stderr.decode("utf-8", "replace").strip()]
    except FileNotFoundError as error:
        errors = ["not found: %s (is Docker installed?)" % (error.filename or error)]
    except (OSError, RuntimeError, ValueError, subprocess.TimeoutExpired) as error:
        errors = [str(error)]
    for error in errors:
        print("problem: " + error)
    print("Result: %d problem(s)." % len(errors) if errors else "Result: no problem found.")
    return bool(errors)


if __name__ == "__main__":
    raise SystemExit(main())
