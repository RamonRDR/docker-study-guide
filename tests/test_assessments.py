import copy
import json
import unittest
from unittest import mock

from scripts.assessments import (LEVELS, MINUTES, PER_LEVEL, PREFIX, SLUGS, assessment_errors,
                                 check_errors, data_errors, lesson_titles, pages, read_contents)
from scripts.validate import ROOT

LOCALES = ("en", "pt-BR", "es")


def text(value="Text."):
    return dict.fromkeys(LOCALES, value)


def lines(count=3):
    return {locale: ["Line."] * count for locale in LOCALES}


def record(kind, level, number):
    """One valid record of each kind."""
    base = {"id": f"{PREFIX[kind]}-{SLUGS[level]}" + (f"-{number:02}" if kind != "mocks" else ""),
            "seniority": level, "difficulty": "easy", "lessons": ["m00.one"]}
    stage = {"title": text(), "prompt": text(), "answer": text(), "rubric": lines()}
    return base | {
        "quizzes": {"type": "choice", "prompt": text(), "answer": "b", "explanation": text(),
                    "options": [{"id": i, "text": text(f"Option {i}.")} for i in "abcd"]},
        "challenges": {"title": text(), "exercise": "m11/one", "statement": text(),
                       "explanation": text()},
        "questions": {"question": text(), "answer": text(), "rubric": lines()},
        "mocks": {"stages": [stage | {"minutes": 10},
                             stage | {"minutes": MINUTES[level] - 10}]},
    }[kind]


def entry(slug, folder):
    suffixes = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
    return {"id": "m11." + slug, "type": "assessment", "status": "published", "titles": text("Title"),
            "localizedPaths": {k: f"{folder}/README{s}.md" for k, s in suffixes.items()}}


class AssessmentTests(unittest.TestCase):
    def setUp(self):
        self.data = {kind: {"schemaVersion": 1, kind: [
            record(kind, level, number) for level in LEVELS
            for number in range(1, PER_LEVEL[kind] + 1)]} for kind in PREFIX}
        lesson = entry("one", "modules/m00/one") | {"id": "m00.one", "type": "lesson"}
        self.entries = [entry("quiz-junior", "quizzes/junior"), entry("challenges", "challenges"),
                        entry("technical-questions", "interviews/questions"),
                        entry("mock-mid", "interviews/mocks/mid")]
        self.manifest = {"modules": [{"entries": [lesson]}, {"entries": self.entries}]}

    def contents(self):
        """The tracked files, with pages that match the data."""
        found = {f"assessments/{kind}.json": json.dumps(value) for kind, value in self.data.items()}
        found["practice/m11/one/exercise.json"] = '{"kind": "dockerfile", "file": "Dockerfile"}'
        found["practice/m11/one/answer/Dockerfile"] = "FROM scratch\n"
        titles = lesson_titles(self.manifest)
        for item in self.entries:
            found.update(pages(item, self.data, titles, dict(found)))
        return found

    def assert_error(self, kind, message, **changes):
        data = copy.deepcopy(self.data[kind])
        data[kind][0].update(changes)
        errors = data_errors(kind, data, {"m00.one"}, {"m11/one"})
        self.assertTrue(any(message in error for error in errors), errors)

    def test_valid_data(self):
        for kind, data in self.data.items():
            self.assertEqual(data_errors(kind, data, {"m00.one"}, {"m11/one"}), [])

    def test_count_and_order_are_fixed(self):
        self.data["quizzes"]["quizzes"].pop()
        self.assertIn("IDs or order mismatch",
                      data_errors("quizzes", self.data["quizzes"], {"m00.one"}, set())[0])

    def test_unknown_field(self):
        self.assert_error("quizzes", "missing or unknown field", score=1)

    def test_common_fields(self):
        self.assert_error("quizzes", "wrong seniority", seniority="senior")
        self.assert_error("quizzes", "wrong difficulty", difficulty="extreme")
        self.assert_error("quizzes", "a published lesson is required", lessons=["m00.two"])
        self.assert_error("quizzes", "a published lesson is required", lessons=[])

    def test_languages(self):
        self.assert_error("quizzes", "three languages are required", prompt={"en": "Text."})
        self.assert_error("quizzes", "empty text", prompt=text() | {"es": " "})
        self.assert_error("quizzes", "different code between languages",
                          prompt=text("Use `one`.") | {"es": "Usa `two`."})
        self.assert_error("questions", "different length", rubric=lines() | {"es": ["Line."]})

    def test_quiz_answers(self):
        self.assert_error("quizzes", "the answer must be an option", answer="e")
        self.assert_error("quizzes", "four options", options=[])
        self.assert_error("quizzes", "only a choice has options", type="boolean", answer=True)
        self.assert_error("quizzes", "unknown type", type="essay")
        for answer in ("true", 1):
            self.assert_error("quizzes", "true or false", type="boolean", answer=answer)
        self.assert_error("quizzes", "one line of text", type="text", answer=" 3")

    def test_code_and_checks(self):
        self.assert_error("quizzes", "code and language", code="USER 10001")
        self.assert_error("quizzes", "unknown language", code="puts 1", language="ruby")
        self.assert_error("quizzes", "a check has", check={"dockerfile": "FROM scratch"})
        self.assert_error("quizzes", "needs a check with the same output", type="text", answer="3")
        self.assert_error("quizzes", "needs a check with the same output", type="text", answer="3",
                          check={"compose": "", "key": "a", "output": "4"})

    def test_a_check_compares_the_output_and_removes_the_image(self):
        quiz = {"id": "one", "check": {"dockerfile": "FROM scratch", "arguments": ["id"], "output": "10001"}}
        with mock.patch("scripts.assessments.docker", side_effect=["", "10001", ""]) as docker:
            self.assertEqual(check_errors(quiz), [])
            self.assertEqual(docker.call_args[0][:2], ("image", "rm"))
        with mock.patch("scripts.assessments.docker", return_value="0"):
            self.assertIn("got '0'", check_errors(quiz)[0])

    def test_assessments_of_the_guide(self):
        manifest = json.loads((ROOT / "curriculum/manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(assessment_errors(manifest, read_contents()), [])

    def test_other_kinds(self):
        self.assert_error("challenges", "unknown exercise", exercise="m11/two")
        self.assert_error("mocks", "must take 30 minutes",
                          stages=self.data["mocks"]["mocks"][1]["stages"])

    def test_pages_match_the_data(self):
        contents = self.contents()
        self.assertEqual(assessment_errors(self.manifest, contents), [])
        page = contents["quizzes/junior/README.md"]
        self.assertNotIn("**Answer:**", page)
        self.assertIn("**Answer:** b) Option b.", contents["quizzes/junior/answers/README.md"])
        self.assertIn("FROM scratch", contents["challenges/answers/README.md"])
        self.assertNotIn("FROM scratch", contents["challenges/README.md"])
        contents["quizzes/junior/README.md"] += "Edited by hand.\n"
        self.assertEqual(assessment_errors(self.manifest, contents),
                         ["quizzes/junior/README.md: run python -m scripts.assessments --write"])

    def test_a_missing_answers_page_is_reported(self):
        contents = self.contents()
        del contents["challenges/answers/README.es.md"]
        self.assertEqual(len(assessment_errors(self.manifest, contents)), 1)

    def test_published_entries_need_their_data(self):
        contents = self.contents()
        del contents["assessments/mocks.json"]
        self.assertIn("without its data file", assessment_errors(self.manifest, contents)[0])


if __name__ == "__main__":
    unittest.main()
