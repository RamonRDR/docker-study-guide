"""Checks of the reference: the planned number of entries, equal in every language, each with its lesson."""
import re
import unittest

from scripts.validate import ROOT
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json

FENCE = re.compile(r"^```[a-z]*\n.*?^```$", re.MULTILINE | re.DOTALL)
FIELDS = {"en": ("**Syntax**", "**Example**", "**Note:** ", "**Lesson:** "),
          "pt-BR": ("**Sintaxe**", "**Exemplo**", "**Observação:** ", "**Aula:** "),
          "es": ("**Sintaxis**", "**Ejemplo**", "**Nota:** ", "**Lección:** ")}
LESSON = re.compile(r"\[[^\]]+\]\(\.\./\.\./modules/(m[0-9]{2}/[a-z0-9-]+)/README[^)]*\) · "
                    r"\[[^\]]+\]\(https://docs\.docker\.com/[^)]+\)")


def entries_of(path):
    """Return {heading: text} for each entry of a page."""
    parts = re.split(r"^## (.+)$", (ROOT / path).read_text(encoding="utf-8"), flags=re.MULTILINE)
    return dict(zip(parts[1::2], parts[2::2]))


class ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        manifest = parse_json((ROOT / MANIFEST).read_text(encoding="utf-8"))
        entries = [entry for module in manifest["modules"] for entry in module["entries"]]
        cls.lessons = {entry["id"].replace(".", "/") for entry in entries
                       if entry["type"] == "lesson" and entry["status"] == "published"}
        cls.categories = [entry for entry in entries
                          if entry["type"] == "reference-category" and entry["status"] == "published"]

    def test_every_entry_is_complete_in_every_language(self):
        for category in self.categories:
            english = entries_of(category["localizedPaths"]["en"])
            self.assertEqual(len(english), category["targetEntries"], category["id"])
            for locale in LOCALES:
                localized = entries_of(category["localizedPaths"][locale])
                self.assertEqual(list(localized), list(english), category["id"])
                for heading, text in localized.items():
                    with self.subTest(category=category["id"], locale=locale, heading=heading):
                        positions = [text.find(field) for field in FIELDS[locale]]
                        self.assertNotIn(-1, positions)
                        self.assertEqual(positions, sorted(positions))
                        self.assertEqual(FENCE.findall(text), FENCE.findall(english[heading]))
                        self.assertEqual(len(FENCE.findall(text)), 2)
                        found = LESSON.search(text)
                        self.assertIsNotNone(found)
                        self.assertIn(found[1], self.lessons)

    def test_no_entry_is_repeated(self):
        headings = [heading for category in self.categories
                    for heading in entries_of(category["localizedPaths"]["en"])]
        self.assertEqual(len(headings), len(set(headings)))

    def test_examples_follow_the_safety_rules(self):
        for category in self.categories:
            for block in FENCE.findall((ROOT / category["localizedPaths"]["en"]).read_text(encoding="utf-8")):
                for line in block.splitlines():
                    if block.startswith("```bash") and re.match(r"docker (container )?(run|create)\b", line):
                        with self.subTest(command=line):
                            self.assertIn(" --cap-drop ALL ", line)
                            self.assertNotRegex(line, r"--privileged|--cap-add|docker\.sock|--network host|\\$")
                            for port in re.findall(r"(?:-p|--publish) (\S+)", line):
                                self.assertTrue(port.startswith("127.0.0.1:"), port)


if __name__ == "__main__":
    unittest.main()
