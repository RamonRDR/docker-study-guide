"""Check the file you repaired in an exercise. Standard library only.

    python practice/check.py m00/the-stockyard-project
    python practice/check.py m00/running-stockyard --run

Without --run, the file is only read. With --answer, the published answer is checked instead of yours. With --run, it is also built and started with Docker, and
everything the checker creates is removed at the end. Passing does not prove that an image is secure.
"""
import argparse
import importlib.util
import json
import os
import re
import socket
import subprocess
import sys
import time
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


def line_errors(lines, exercise):
    """Compare complete lines, or instructions, with what the exercise asks for."""
    errors = ["missing instruction: " + line for line in exercise.get("required", ()) if line not in lines]
    errors.extend("remove this instruction: " + line for line in exercise.get("forbidden", ()) if line in lines)
    for first, second in exercise.get("order", ()):
        if first in lines and second in lines and lines.index(first) > lines.index(second):
            errors.append("wrong order: %s must come before %s" % (first, second))
    return errors


def dockerfile_errors(text, exercise=None):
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
    exercise = exercise or {}
    # The other fields look only at the final stage; "anywhere" also covers the build stages.
    complete = [(name + " " + arguments).strip() for name, arguments in instructions(text)]
    return errors + line_errors(stage["lines"], exercise) + line_errors(complete, exercise.get("anywhere", {}))


def compose_errors(config, exercise=None):
    exercise = exercise or {}
    services = config.get("services", {})
    errors = contract_errors(config, exercise.get("services", ["api"]), exercise.get("volumes", ["data"]))
    published = exercise.get("published", {"api": 8080})
    for name, service in sorted(services.items()):
        ports = [port.get("target") for port in service.get("ports", [])]
        if name in published and published[name] not in ports:
            errors.append("%s: container port %d is not published" % (name, published[name]))
        elif name not in published and ports:
            errors.append(name + ": this service must not publish a port")
    for name, target in exercise.get("mounts", {"api": "/data"}).items():
        if target not in [volume.get("target") for volume in services.get(name, {}).get("volumes", [])]:
            errors.append("%s: no volume at %s" % (name, target))
    errors.extend(relation_errors(config, exercise))
    api = services.get("api", {})
    # Compose accepts tmpfs options after the path, such as /tmp:size=16m.
    mounted = [path.split(":")[0] for path in api.get("tmpfs") or []]
    errors.extend("api: no tmpfs at " + path for path in exercise.get("tmpfs", ()) if path not in mounted)
    environment = api.get("environment") or {}
    errors.extend("api: %s is not %s" % (name, value) for name, value in exercise.get("environment", {}).items()
                  if environment.get(name) != value)
    return errors


def relation_errors(config, exercise):
    """Networks, startup order, health checks, secrets and profiles of each service."""
    errors = []
    services = config.get("services", {})
    networks = config.get("networks") or {}
    errors.extend("network %s: not internal" % name for name in exercise.get("internal", ())
                  if (networks.get(name) or {}).get("internal") is not True)
    for name, wanted in exercise.get("networks", {}).items():
        found = sorted(services.get(name, {}).get("networks") or {})
        if found != sorted(wanted):
            errors.append("%s: networks are %s, not %s" % (name, ", ".join(found), ", ".join(sorted(wanted))))
    for name, wanted in exercise.get("depends", {}).items():
        found = services.get(name, {}).get("depends_on") or {}
        errors.extend("%s: does not wait for %s (%s)" % (name, other, condition)
                      for other, condition in wanted.items() if found.get(other, {}).get("condition") != condition)
    errors.extend(name + ": no health check" for name in exercise.get("healthchecks", ())
                  if not (services.get(name, {}).get("healthcheck") or {}).get("test"))
    for name, wanted in exercise.get("secrets", {}).items():
        found = [secret.get("source") for secret in services.get(name, {}).get("secrets") or []]
        errors.extend("%s: no secret %s" % (name, secret) for secret in wanted if secret not in found)
    for name, forbidden in exercise.get("noVariables", {}).items():
        environment = services.get(name, {}).get("environment") or {}
        errors.extend("%s: remove the variable %s" % (name, key) for key in forbidden if key in environment)
    for name, wanted in exercise.get("settings", {}).items():
        errors.extend("%s: %s is not %s" % (name, key, value) for key, value in wanted.items()
                      if setting(services.get(name, {}), key) != str(value))
    errors.extend("%s is not %s" % (key, value) for key, value in exercise.get("config", {}).items()
                  if setting(config, key) != str(value))
    return errors


def setting(service, key):
    """Read a key of the resolved configuration, such as restart or ports.0.target, as text."""
    for part in key.split("."):
        if isinstance(service, list) and part.isdigit():
            service = service[int(part)] if int(part) < len(service) else None
        else:
            service = service.get(part) if isinstance(service, dict) else None
    return str(service)


def read_exercise(name):
    if not EXERCISE_ID.fullmatch(name) or not (PRACTICE / name / "exercise.json").is_file():
        raise ValueError("unknown exercise: " + name)
    return json.loads((PRACTICE / name / "exercise.json").read_text(encoding="utf-8"))


def compose_files(exercise, path):
    return [path.parent / name for name in exercise.get("files", [exercise["file"]])]


def variants(exercise):
    """Other environments of the same exercise, such as tests: each one has its own files and expectations."""
    return {name: dict(variant, kind="compose", file=exercise["file"])
            for name, variant in exercise.get("variants", {}).items()}


def file_errors(exercise, path):
    if exercise["kind"] == "compose":
        # "files" lists every Compose file in order; the learner may edit only one of them.
        errors = compose_errors(load(*compose_files(exercise, path)), exercise)
        for name, variant in variants(exercise).items():
            errors.extend("[%s] %s" % (name, error) for error in file_errors(variant, path))
        return errors
    if exercise["kind"] == "dockerfile":
        errors = dockerfile_errors(path.read_text(encoding="utf-8"), exercise)
    else:
        errors = line_errors(plain_lines(path), exercise)
    # "also" covers a second file that the learner edits, such as .dockerignore.
    for name, expected in exercise.get("also", {}).items():
        errors.extend("%s: %s" % (name, error) for error in line_errors(plain_lines(path.parent / name), expected))
    return errors


def plain_lines(path):
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()] if path.is_file() else []
    return [line for line in lines if line and not line.startswith("#")]


def docker(*args, check=True, environment=None):
    result = subprocess.run(["docker", *args], capture_output=True, text=True, encoding="utf-8",
                            errors="replace", timeout=600, env=environment)
    if check and result.returncode:
        raise RuntimeError("docker %s failed:\n%s" % (args[0], result.stderr[-2000:]))
    return result.stdout.strip()


def run_image(exercise, path):
    """Build the image and check it in containers without a network."""
    # The context is a folder of the repository, or the folder of the exercise when it has its own program.
    context = exercise.get("context", "stockyard")
    context = path.parent if context == "exercise" else ROOT / context
    dockerfile = path if exercise["kind"] == "dockerfile" else path.parent / "Dockerfile"
    name = "stockyard-check:" + uuid.uuid4().hex[:12]
    container = name.replace(":", "-")
    isolated = ("--network", "none", "--cap-drop", "ALL")
    errors = []
    try:
        secret = exercise.get("buildSecret")
        extra = ("--secret", "id=%s,src=%s" % (secret["id"], path.parent / secret["file"])) if secret else ()
        docker("build", "--quiet", *extra, "--tag", name, "--file", str(dockerfile), str(context))
        if secret:
            value = (path.parent / secret["file"]).read_text(encoding="utf-8").strip()
            if value in docker("history", "--no-trunc", name):
                errors.append("the secret is in the history of the image")
        user = docker("run", "--rm", *isolated, "--entrypoint", "python", name, "-c", "import os; print(os.getuid())")
        if not user.isdigit() or user == "0":
            errors.append("the container runs as root")
        if "output" in exercise:
            output = docker("run", "--rm", *isolated, name, *exercise.get("arguments", ()))
            if output.splitlines() != exercise["output"]:
                errors.append("unexpected output: " + output)
        else:
            errors.extend(service_errors(name, container, isolated))
        return errors
    finally:
        docker("rm", "--force", "--volumes", container, check=False)
        docker("image", "rm", "--force", name, check=False)


def service_errors(name, container, isolated):
    """A service must become healthy, when it has a health check, and stop before it is killed."""
    docker("run", "--detach", "--name", container, *isolated, name)
    state = "{{.State.Status}} {{if .State.Health}}{{.State.Health.Status}}{{else}}none{{end}}"
    status = health = ""
    for _ in range(60):
        status, health = docker("inspect", "--format", state, container).split()
        if status != "running" or health in ("healthy", "unhealthy"):
            break
        if health == "none":
            time.sleep(1)
            status = docker("inspect", "--format", "{{.State.Status}}", container)
            break
        time.sleep(0.5)
    if status != "running":
        return ["the container stopped: " + docker("logs", container, check=False)[-300:]]
    if health not in ("healthy", "none"):
        return ["the container is not healthy"]
    docker("stop", "--time", "10", container)
    code = docker("inspect", "--format", "{{.State.ExitCode}}", container)
    return [] if code == "0" else ["the container did not stop cleanly: exit code " + code]


def local_password():
    """Create the local password of the PostgreSQL project, as its start.py does. Return the file, if new."""
    location = ROOT / "stockyard-postgresql" / "start.py"
    spec = importlib.util.spec_from_file_location("stockyard_start", location)
    start = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(start)
    return start.PASSWORD if start.create_password() else None


def run_compose(exercise, path):
    """Start the project under a name of its own, check it and remove it.

    Without probes and steps, the check calls the API from this machine. Each probe runs a command in a
    service. Each step is a command of Compose, in order, such as replacing a container or a backup.
    """
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = str(probe.getsockname()[1])
    environment = dict(os.environ, STOCKYARD_PORT=port)
    files = [part for file in compose_files(exercise, path) for part in ("-f", str(file))]
    project = ("compose", "-p", "stockyard-check-" + uuid.uuid4().hex[:12], *files)
    built = {service["image"] for service in load(*compose_files(exercise, path))["services"].values()
             if "build" in service and "image" in service}
    password = local_password() if exercise.get("password") else None
    try:
        docker(*project, "up", "--build", "--detach", "--wait", "--wait-timeout", "90", environment=environment)
        errors = []
        for probe in exercise.get("probes", ()):
            output = docker(*project, "exec", "-T", probe["service"], *probe["command"], environment=environment)
            if output.splitlines() != probe["output"]:
                errors.append("%s: unexpected output: %s" % (probe["service"], output))
        for step in exercise.get("steps", ()):
            output = docker(*project, *step["arguments"], environment=environment)
            if "output" in step and output.splitlines() != step["output"]:
                errors.append("after %s: unexpected output: %s" % (" ".join(step["arguments"]), output))
        if exercise.get("probes") or exercise.get("steps"):
            return errors
        # Never send this local request through a proxy.
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open("http://127.0.0.1:%s/health" % port, timeout=10) as reply:
            return [] if json.load(reply) == {"status": "ok"} else ["the API gave an unexpected answer"]
    except OSError as error:
        return ["the API did not answer on this machine: %s" % error]
    finally:
        # Remove only what this check built: a downloaded image, such as PostgreSQL, stays for the next one.
        docker(*project, "down", "--volumes", "--rmi", "local", check=False, environment=environment)
        for image in sorted(built):
            docker("image", "rm", "--force", image, check=False)
        if password:
            password.unlink()


def run_errors(exercise, path):
    if exercise["kind"] != "compose":
        return run_image(exercise, path)
    errors = run_compose(exercise, path)
    for name, variant in variants(exercise).items():
        errors.extend("[%s] %s" % (name, error) for error in run_compose(variant, path))
    return errors


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Check the file you repaired in an exercise.")
    parser.add_argument("exercise", help="for example: m00/the-stockyard-project")
    parser.add_argument("--run", action="store_true", help="also build and start it with Docker")
    parser.add_argument("--answer", action="store_true", help="check the published answer instead of your file")
    options = parser.parse_args(arguments)
    try:
        exercise = read_exercise(options.exercise)
        path = PRACTICE / options.exercise / ("answer" if options.answer else "start") / exercise["file"]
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
