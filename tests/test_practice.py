import copy
import io
import unittest
from contextlib import redirect_stdout

from practice.check import compose_errors, dockerfile_errors, instructions, main, read_exercise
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
        self.assertEqual(dockerfile_errors(text, ["COPY app ./app"]), ["missing instruction: COPY app ./app"])

    def test_exercises(self):
        self.assertTrue(names(("dockerfile",)))
        for name in names(("dockerfile",)):
            with self.subTest(name=name):
                self.assertEqual(contract_errors(name), [])


class ComposeTests(unittest.TestCase):
    def test_port_and_volume(self):
        self.assertEqual(compose_errors(VALID), [])
        config = copy.deepcopy(VALID)
        config["services"]["api"].update(ports=[], volumes=[])
        self.assertEqual(compose_errors(config), ["api: container port 8080 is not published", "api: no volume at /data"])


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


if __name__ == "__main__":
    unittest.main()
