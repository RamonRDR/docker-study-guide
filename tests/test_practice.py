import copy
import io
import runpy
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

from practice.check import (ROOT, compose_errors, dockerfile_errors, file_errors, instructions, line_errors, main,
                            read_exercise, relation_errors, run_errors)
from scripts.practice_contract import contract_errors, names
from tests.test_compose_contract import VALID

FROM = "FROM python:3.12-slim@sha256:" + "a" * 64
GOOD = FROM + '\nUSER 10001\nCMD ["python", "-m", "app"]\n'
ROOT_USER = "the final stage runs as root"
SHELL_FORM = "the final CMD is not in exec form"


class DockerfileTests(unittest.TestCase):
    def test_instructions(self):
        text = "# comment\nfrom a\n\nRUN one \\\n    # inside\n    two\n"
        self.assertEqual(instructions(text), [("FROM", "a"), ("RUN", "one two")])

    def test_valid(self):
        for text in (GOOD, GOOD.replace("FROM ", "from --platform=linux/amd64 "),
                     FROM + ' AS base\nUSER 10001\nCMD ["a"]\nFROM base\nRUN true\n'):
            with self.subTest(text=text):
                self.assertEqual(dockerfile_errors(text), [])

    def test_defects(self):
        for text, expected in (
                ("", ["no FROM instruction"]),
                (GOOD.replace("@sha256:" + "a" * 64, ""), ["FROM without tag and digest: python:3.12-slim"]),
                (GOOD.replace(":3.12-slim", ""), ["FROM without tag and digest: python@sha256:" + "a" * 64]),
                (GOOD.replace("USER 10001", "USER 0:0"), [ROOT_USER]),
                (GOOD.replace('["python", "-m", "app"]', "python -m app"), [SHELL_FORM]),
                (GOOD.replace('["python", "-m", "app"]', "[]"), [SHELL_FORM]),
                (GOOD + FROM + "\n", [ROOT_USER, SHELL_FORM])):
            with self.subTest(text=text):
                self.assertEqual(dockerfile_errors(text), expected)

    def test_required_line_must_be_in_the_final_stage(self):
        text = FROM + " AS build\nCOPY app ./app\n" + GOOD
        self.assertEqual(dockerfile_errors(text, {"required": ["COPY app ./app"]}), ["missing instruction: COPY app ./app"])

    def test_lines(self):
        exercise = {"required": ["a"], "forbidden": ["x"], "order": [["a", "b"]]}
        self.assertEqual(line_errors(["a", "b"], exercise), [])
        self.assertEqual(line_errors(["x"], exercise), ["missing instruction: a", "remove this instruction: x"])
        self.assertEqual(line_errors(["b", "a"], exercise), ["wrong order: a must come before b"])

    def test_exercises(self):
        self.assertTrue(names(("dockerfile", "lines")))
        for name in names(("dockerfile", "lines")):
            with self.subTest(name=name):
                self.assertEqual(contract_errors(name), [])


class ComposeTests(unittest.TestCase):
    def test_port_and_volume(self):
        self.assertEqual(compose_errors(VALID), [])
        config = copy.deepcopy(VALID)
        config["services"]["api"].update(ports=[], volumes=[])
        self.assertEqual(compose_errors(config), ["api: container port 8080 is not published", "api: no volume at /data"])

    def test_tmpfs_and_environment(self):
        exercise = {"tmpfs": ["/tmp"], "environment": {"MODE": "test"}}
        self.assertEqual(compose_errors(VALID, exercise), ["api: no tmpfs at /tmp", "api: MODE is not test"])
        config = copy.deepcopy(VALID)
        config["services"]["api"].update(tmpfs=["/tmp:size=16m"], environment={"MODE": "test"})
        self.assertEqual(compose_errors(config, exercise), [])


class RelationTests(unittest.TestCase):
    exercise = {
        "services": ["api", "db"], "volumes": [], "mounts": {}, "internal": ["back"], "healthchecks": ["db"],
        "networks": {"db": ["back"]}, "depends": {"api": {"db": "service_healthy"}},
        "secrets": {"api": ["password"]}, "noVariables": {"db": ["POSTGRES_PASSWORD"]},
    }

    def config(self):
        config = copy.deepcopy(VALID)
        db = copy.deepcopy(config["services"]["api"])
        db.update(ports=[], networks={"back": None}, healthcheck={"test": ["CMD", "true"]}, environment={})
        config["services"]["db"] = db
        config["services"]["api"].update(depends_on={"db": {"condition": "service_healthy"}},
                                         secrets=[{"source": "password"}])
        config["networks"] = {"back": {"internal": True}}
        return config

    def test_valid(self):
        self.assertEqual(compose_errors(self.config(), self.exercise), [])

    def test_each_defect_is_reported(self):
        for service, change, expected in (
                ("db", {"ports": VALID["services"]["api"]["ports"]}, "db: this service must not publish a port"),
                ("db", {"networks": {"back": None, "front": None}}, "db: networks are back, front, not back"),
                ("db", {"healthcheck": None}, "db: no health check"),
                ("db", {"environment": {"POSTGRES_PASSWORD": "x"}}, "db: remove the variable POSTGRES_PASSWORD"),
                ("api", {"depends_on": {"db": {"condition": "service_started"}}},
                 "api: does not wait for db (service_healthy)"),
                ("api", {"secrets": []}, "api: no secret password")):
            with self.subTest(expected=expected):
                config = self.config()
                config["services"][service].update(change)
                self.assertEqual(compose_errors(config, self.exercise), [expected])
        config = self.config()
        config["networks"]["back"] = {}
        self.assertEqual(compose_errors(config, self.exercise), ["network back: not internal"])


class SettingTests(unittest.TestCase):
    def test_nested_settings_are_compared_as_text(self):
        config = copy.deepcopy(VALID)
        exercise = {"settings": {"api": {"restart": "on-failure:3", "logging.options.max-size": "1m", "cpus": 0.5}}}
        config["services"]["api"].update(restart="on-failure:3", cpus=0.5, logging={"options": {"max-size": "1m"}})
        self.assertEqual(compose_errors(config, exercise), [])
        config["services"]["api"].update(restart="always", logging=None)
        self.assertEqual(compose_errors(config, exercise), [
            "api: restart is not on-failure:3", "api: logging.options.max-size is not 1m"])


class StageTests(unittest.TestCase):
    def test_build_stages_are_checked_apart_from_the_final_one(self):
        base = "python:3.12-slim@sha256:" + "a" * 64
        text = 'FROM %s AS build\nRUN make\nFROM %s\nUSER 10001\nCMD ["python"]\n' % (base, base)
        self.assertEqual(dockerfile_errors(text, {"forbidden": ["RUN make"], "anywhere": {"required": ["RUN make"]}}), [])
        self.assertEqual(dockerfile_errors(text, {"anywhere": {"forbidden": ["RUN make"]}}),
                         ["remove this instruction: RUN make"])


class StartTests(unittest.TestCase):
    def test_the_password_is_created_once(self):
        scope = runpy.run_path(str(ROOT / "stockyard-postgresql" / "start.py"))
        with TemporaryDirectory() as folder:
            path = Path(folder) / "secrets" / "db_password.txt"
            self.assertTrue(scope["create_password"](path))
            first = path.read_text(encoding="utf-8")
            self.assertGreaterEqual(len(first), 32)
            self.assertFalse(scope["create_password"](path))
            self.assertEqual(path.read_text(encoding="utf-8"), first)


class CommandTests(unittest.TestCase):
    def test_unknown_exercises_are_refused(self):
        for name in ("m00/unknown", "../stockyard", "m00", "m00/the-stockyard-project/"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                read_exercise(name)

    def test_start_is_reported_as_broken(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertTrue(main(["m00/the-stockyard-project"]))
        self.assertIn("Result: 2 problem(s).", output.getvalue())


class ProjectOptionTests(unittest.TestCase):
    def test_config_and_lists(self):
        config = copy.deepcopy(VALID)
        config["name"] = "shop"
        config["services"]["api"]["ports"] = [{"target": 8080, "host_ip": "127.0.0.1"}]
        self.assertEqual(relation_errors(config, {"config": {"name": "shop", "services.api.ports.0.target": "8080"}}), [])
        self.assertEqual(relation_errors(config, {"config": {"name": "tests", "services.api.ports.5": "1"}}),
                         ["name is not tests", "services.api.ports.5 is not 1"])

    def test_a_second_file_is_checked(self):
        exercise = {"kind": "dockerfile", "file": "Dockerfile", "also": {".dockerignore": {"required": [".env"]}}}
        with TemporaryDirectory() as folder:
            path = Path(folder) / "Dockerfile"
            path.write_text(GOOD, encoding="utf-8")
            self.assertEqual(file_errors(exercise, path), [".dockerignore: missing instruction: .env"])
            (Path(folder) / ".dockerignore").write_text("# private\n.env\n", encoding="utf-8")
            self.assertEqual(file_errors(exercise, path), [])

    def test_each_variant_has_its_own_expectations(self):
        exercise = {"kind": "compose", "file": "compose.yaml", "files": ["compose.yaml"],
                    "variants": {"test": {"files": ["compose.yaml", "test.yaml"], "published": {}}}}
        with mock.patch("practice.check.load", return_value=copy.deepcopy(VALID)):
            self.assertEqual(file_errors(exercise, Path("compose.yaml")),
                             ["[test] api: this service must not publish a port"])

    def test_steps_run_in_order_and_compare_the_output(self):
        exercise = {"kind": "compose", "file": "compose.yaml", "steps": [
            {"arguments": ["up", "--force-recreate"]}, {"arguments": ["exec", "api", "id"], "output": ["10001"]}]}
        with mock.patch("practice.check.load", return_value={"services": {}}), \
                mock.patch("practice.check.docker", return_value="0") as docker:
            self.assertEqual(run_errors(exercise, Path("compose.yaml")), ["after exec api id: unexpected output: 0"])
        self.assertEqual([call[0][5:7] for call in docker.call_args_list][1:3], [("up", "--force-recreate"), ("exec", "api")])


if __name__ == "__main__":
    unittest.main()
