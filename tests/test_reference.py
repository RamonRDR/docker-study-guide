"""Checks of the reference: the planned number of entries, equal in every language, each with its lesson."""
import re
import unittest

from scripts.pages import FENCE, published, reference_errors
from scripts.validate import ROOT
from scripts.validate_curriculum import LOCALES, MANIFEST, parse_json


class ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest = parse_json((ROOT / MANIFEST).read_text(encoding="utf-8"))
        cls.categories = published(cls.manifest, "reference-category")
        cls.contents = {path: (ROOT / path).read_text(encoding="utf-8")
                        for category in cls.categories for path in category["localizedPaths"].values()}

    def test_every_entry_is_complete_and_unique_in_every_language(self):
        self.assertEqual(len(self.categories), 12)
        self.assertEqual(reference_errors(self.manifest, self.contents), [])

    def test_incomplete_entries_are_found(self):
        path = self.categories[0]["localizedPaths"]["pt-BR"]
        for old, new, message in (("**Observação:** ", "", "missing field"), ("```bash\n", "```bash\nls\n", "code blocks"),
                                  ("https://docs.docker.com/", "https://example.com/", "official page"),
                                  ("\n## ", "\n## Other ", "entries differ")):
            with self.subTest(message=message):
                self.assertIn(old, self.contents[path])
                changed = {**self.contents, path: self.contents[path].replace(old, new, 1)}
                errors = reference_errors(self.manifest, changed)
                self.assertTrue(errors and all(message in error for error in errors), errors)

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
