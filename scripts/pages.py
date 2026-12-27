"""Checks of the published lessons and of the reference in the three languages. Standard library only.

manifest is the parsed curriculum, and contents maps tracked paths to their text.
"""
import re

SUFFIXES = {"en": "", "pt-BR": ".pt-BR", "es": ".es"}
FENCE = re.compile(r"^```[a-z]*\n.*?^```$", re.MULTILINE | re.DOTALL)
ANSWER = re.compile(r"\(\.\./answers/(README[^)#]*)#([^)]+)\)")
FIELDS = {"en": ("**Syntax**", "**Example**", "**Note:** ", "**Lesson:** "),
          "pt-BR": ("**Sintaxe**", "**Exemplo**", "**Observação:** ", "**Aula:** "),
          "es": ("**Sintaxis**", "**Ejemplo**", "**Nota:** ", "**Lección:** ")}
LESSON = re.compile(r"\[[^\]]+\]\(\.\./\.\./modules/(m[0-9]{2}/[a-z0-9-]+)/README[^)]*\) · "
                    r"\[[^\]]+\]\(https://docs\.docker\.com/[^)]+\)")


def published(manifest, kind):
    return [entry for module in manifest["modules"] for entry in module["entries"]
            if entry["type"] == kind and entry["status"] == "published"]


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def answers_path(entry, locale):
    return f"modules/{entry['moduleId'].lower()}/answers/README{SUFFIXES[locale]}.md"


def lesson_page_errors(manifest, contents):
    """Require the same code in every language, and in each lesson a link to its own answer."""
    errors = []
    for entry in published(manifest, "lesson"):
        for paths in (entry["localizedPaths"], {k: answers_path(entry, k) for k in SUFFIXES}):
            english = FENCE.findall(contents[paths["en"]])
            errors += [paths[locale] + ": the code differs from the English page" for locale in SUFFIXES
                       if FENCE.findall(contents[paths[locale]]) != english]
        for locale, suffix in SUFFIXES.items():
            path, title = entry["localizedPaths"][locale], entry["titles"][locale]
            if (set(ANSWER.findall(contents[path])) != {(f"README{suffix}.md", slug(title))}
                    or f"\n## {title}\n" not in contents[answers_path(entry, locale)]):
                errors.append(path + ": a link to its own answer is required")
    return errors


def reference_entries(text):
    """Return the headings of a page, in order, and {heading: text}."""
    parts = re.split(r"^## (.+)$", text, flags=re.MULTILINE)
    return parts[1::2], dict(zip(parts[1::2], parts[2::2]))


def reference_errors(manifest, contents):
    """Require the planned number of entries, each one complete, unique and equal in every language."""
    lessons = {entry["id"].replace(".", "/") for entry in published(manifest, "lesson")}
    errors, seen = [], set()
    for category in published(manifest, "reference-category"):
        headings, english = reference_entries(contents[category["localizedPaths"]["en"]])
        if len(headings) != category["targetEntries"]:
            errors.append(category["id"] + ": wrong number of entries")
        if len(set(headings)) != len(headings) or seen & set(headings):
            errors.append(category["id"] + ": repeated entry")
        seen |= set(headings)
        for locale in SUFFIXES:
            path = category["localizedPaths"][locale]
            found, texts = reference_entries(contents[path])
            if found != headings:
                errors.append(path + ": the entries differ from the English page")
                continue
            for heading, text in texts.items():
                where, code = f"{path} {heading}", FENCE.findall(text)
                positions = [text.find(field) for field in FIELDS[locale]]
                if -1 in positions or positions != sorted(positions):
                    errors.append(where + ": missing field, or fields out of order")
                if len(code) != 2 or code != FENCE.findall(english[heading]):
                    errors.append(where + ": two code blocks, equal in every language, are required")
                lesson = LESSON.search(text)
                if lesson is None or lesson[1] not in lessons:
                    errors.append(where + ": a published lesson and the official page are required")
    return errors
