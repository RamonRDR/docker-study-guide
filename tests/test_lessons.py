"""Checks across the published lessons that the curriculum contract does not make."""
import re
import unittest

from scripts.pages import FENCE, SUFFIXES, answers_path, lesson_page_errors, published
from scripts.practice_contract import names, read_exercise
from scripts.validate import ROOT
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json

def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class LessonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = parse_json(read(MANIFEST))
        cls.lessons = published(cls.manifest, "lesson")
        cls.contents = {path: read(path) for entry in cls.lessons for locale in LOCALES
                        for path in (entry["localizedPaths"][locale], answers_path(entry, locale))}

    def test_code_and_answers_match_in_every_language(self):
        self.assertTrue(self.lessons)
        self.assertEqual(lesson_page_errors(self.manifest, self.contents), [])

    def test_changed_code_and_lost_answers_are_found(self):
        path = self.lessons[0]["localizedPaths"]["es"]
        for old, new, message in (("```bash\n", "```bash\necho other\n", "the code differs"),
                                  ("(../answers/README.es.md#", "(../answers/README.md#", "its own answer")):
            with self.subTest(message=message):
                self.assertIn(old, self.contents[path])
                changed = {**self.contents, path: self.contents[path].replace(old, new)}
                errors = lesson_page_errors(self.manifest, changed)
                self.assertEqual([message in error and path in error for error in errors], [True])

    def test_every_run_command_drops_root_and_capabilities(self):
        # ADR-0004: a regular user, no extra capabilities and ports only on this machine.
        commands = [line for entry in self.lessons
                    for path in (entry["localizedPaths"]["en"], answers_path(entry, "en"))
                    for block in FENCE.findall(read(path))
                    for line in block.splitlines() if re.match(r"docker (container )?(run|create)\b", line)]
        self.assertTrue(commands)
        for command in commands:
            with self.subTest(command=command):
                self.assertIn(" --cap-drop ALL ", command)
                self.assertNotRegex(command, r"--privileged|--cap-add|docker\.sock|--network host|\\$")
                # Images built in the lessons set their own user; the base image does not.
                if " practice-python:" in command or " python:" in command:
                    self.assertIn(" --user 10001 ", command)
                if " practice-postgres:" in command or " postgres:" in command:
                    self.assertRegex(command, r" --user 70(:70)? ")
                for port in re.findall(r"(?:-p|--publish) (\S+)", command):
                    self.assertTrue(port.startswith("127.0.0.1:"), port)

    def test_lessons_show_the_real_problems_of_each_exercise(self):
        # Projects (m09) and challenges (m11) have pages of their own, with other rules.
        for name in [name for name in names() if name < "m09"]:
            for locale in LOCALES:
                content = read("modules/%s/README%s.md" % (name, SUFFIXES[locale]))
                for error in read_exercise(name)["startErrors"]:
                    with self.subTest(name=name, locale=locale, error=error):
                        self.assertIn("\nproblem: %s\n" % error, content)


if __name__ == "__main__":
    unittest.main()
