"""Prove that the exercise checker accepts each answer and rejects the start and every planted defect.

    python -m scripts.practice_contract          reads the files (Compose files need the Docker client)
    python -m scripts.practice_contract --run    also builds and starts each answer with Docker
"""
import shutil
import sys
import tempfile
from pathlib import Path

from practice.check import PRACTICE, file_errors, read_exercise, run_errors


def names(kinds=("dockerfile", "lines", "compose")):
    found = sorted(path.parent.relative_to(PRACTICE).as_posix() for path in PRACTICE.glob("*/*/exercise.json"))
    return [name for name in found if read_exercise(name)["kind"] in kinds]


def contract_errors(name):
    exercise = read_exercise(name)
    folder = PRACTICE / name
    answer = folder / "answer" / exercise["file"]
    problems = []

    def compare(label, path, expected):
        actual = file_errors(exercise, path)
        if actual != expected:
            problems.append("%s: %s: expected %r, got %r" % (name, label, expected, actual))

    compare("answer", answer, [])
    if not exercise["startErrors"] or not exercise["defects"]:
        problems.append(name + ": the start or the planted defects are missing")
    compare("start", folder / "start" / exercise["file"], exercise["startErrors"])
    for defect in exercise["defects"]:
        # A defect is in the file that the learner edits, unless it names another one.
        target = defect.get("file", exercise["file"])
        text = (answer.parent / target).read_text(encoding="utf-8")
        if text.count(defect["find"]) != 1 or not defect["errors"]:
            problems.append("%s: %s: invalid planted defect" % (name, defect["name"]))
            continue
        with tempfile.TemporaryDirectory() as temporary:
            # Other files of the answer, such as a second Compose file, are part of what is checked.
            shutil.copytree(answer.parent, temporary, dirs_exist_ok=True)
            path = Path(temporary) / exercise["file"]
            (Path(temporary) / target).write_text(text.replace(defect["find"], defect["replace"]), encoding="utf-8")
            compare(defect["name"], path, defect["errors"])
    return problems


def main():
    problems = []
    for name in names():
        found = contract_errors(name)
        if "--run" in sys.argv[1:] and not found:
            exercise = read_exercise(name)
            found = [name + ": " + error for error in run_errors(exercise, PRACTICE / name / "answer" / exercise["file"])]
        print(("ok  " if not found else "FAILED  ") + name)
        problems.extend(found)
    for problem in problems:
        print(problem, file=sys.stderr)
    print("Practice contract: %d exercises, %d errors." % (len(names()), len(problems)))
    return bool(problems)


if __name__ == "__main__":
    raise SystemExit(main())
