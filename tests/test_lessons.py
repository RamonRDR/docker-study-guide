"""Checks across the published lessons that the curriculum contract does not make."""
import re
import unittest

from scripts.practice_contract import names, read_exercise
from scripts.validate import ROOT
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json

SUFFIX = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
FENCE = re.compile(r"^```[a-z]*\n.*?^```$", re.MULTILINE | re.DOTALL)
ANSWER = re.compile(r"\(\.\./answers/(README[^)#]*)#([^)]+)\)")


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class LessonTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        entries = [e for m in parse_json(read(MANIFEST))["modules"] for e in m["entries"]]
        cls.lessons = [e for e in entries if e["type"] == "lesson" and e["status"] == "published"]

    def answers(self, entry, locale):
        return "modules/%s/answers/README%s.md" % (entry["moduleId"].lower(), SUFFIX[locale])

    def test_code_is_the_same_in_every_language(self):
        self.assertTrue(self.lessons)
        for entry in self.lessons:
            for paths in (entry["localizedPaths"], {k: self.answers(entry, k) for k in LOCALES}):
                english = FENCE.findall(read(paths["en"]))
                for locale in LOCALES[1:]:
                    with self.subTest(path=paths[locale]):
                        self.assertEqual(FENCE.findall(read(paths[locale])), english)

    def test_every_run_command_drops_root_and_capabilities(self):
        # ADR-0004: a regular user, no extra capabilities and ports only on this machine.
        commands = [line for entry in self.lessons
                    for path in (entry["localizedPaths"]["en"], self.answers(entry, "en"))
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

    def test_each_lesson_links_its_own_answer(self):
        for entry in self.lessons:
            for locale in LOCALES:
                with self.subTest(path=entry["localizedPaths"][locale]):
                    title = entry["titles"][locale]
                    self.assertEqual(set(ANSWER.findall(read(entry["localizedPaths"][locale]))),
                                     {("README%s.md" % SUFFIX[locale], slug(title))})
                    self.assertIn("\n## %s\n" % title, read(self.answers(entry, locale)))

    def test_lessons_show_the_real_problems_of_each_exercise(self):
        # Projects (m09) and challenges (m11) have pages of their own, with other rules.
        for name in [name for name in names() if name < "m09"]:
            for locale in LOCALES:
                content = read("modules/%s/README%s.md" % (name, SUFFIX[locale]))
                for error in read_exercise(name)["startErrors"]:
                    with self.subTest(name=name, locale=locale, error=error):
                        self.assertIn("\nproblem: %s\n" % error, content)


if __name__ == "__main__":
    unittest.main()
