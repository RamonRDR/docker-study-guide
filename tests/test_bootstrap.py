import ast
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

from scripts.validate import (SECRET, PRIVATE_DRIVE, required_groups, safe_target,
                              validate, confined_regular, tracked_regular_files,
                              dockerfile_errors)

ROOT = Path(__file__).resolve().parents[1]
DIGEST = "@sha256:" + "a" * 64

class BootstrapTests(unittest.TestCase):
    def test_repository(self):
        errors, count = validate()
        self.assertEqual(errors, [])
        self.assertGreater(count, 0)

    def test_unique_locale_paths(self):
        groups = list(required_groups())
        paths = [p for group in groups for p in group]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertTrue(all(len(group) == 3 for group in groups))

    def test_links_confined(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "repo"
            root.mkdir()
            source = root / "README.md"
            source.write_text("# Hello", encoding="utf-8")
            (base / "outside.md").write_text("outside", encoding="utf-8")
            self.assertTrue(safe_target(root, source, "README.md"))
            self.assertFalse(safe_target(root, source, "../outside.md"))
            self.assertFalse(safe_target(root, source, "%2e%2e/outside.md"))
            self.assertFalse(safe_target(root, source, "missing.md"))
            self.assertFalse(safe_target(root, source, "/README.md"))
            self.assertFalse(safe_target(root, source, "file:///tmp/test"))
            self.assertTrue(safe_target(root, source, "https://example.com"))

    def test_secret_heuristic(self):
        self.assertIsNotNone(SECRET.search("ghp_" + "a" * 36))
        self.assertIsNotNone(SECRET.search("-----BEGIN " + "PRIVATE KEY-----"))
        self.assertIsNone(SECRET.search("example-token"))

    def test_private_drive_heuristic(self):
        self.assertIsNotNone(PRIVATE_DRIVE.search("https://" + "docs.google.com/document/d/example"))
        self.assertIsNone(PRIVATE_DRIVE.search("https://github.com/example"))

    def test_path_preflight_rejects_nonregular_and_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "plain.md").write_text("# fixture", encoding="utf-8")
            (root / "directory").mkdir()
            self.assertTrue(confined_regular(root, "plain.md"))
            for bad in ("directory", "missing", "../outside.md", "/plain.md",
                        "directory/../plain.md", "C:/plain.md", "directory\\plain.md"):
                with self.subTest(bad=bad):
                    self.assertFalse(confined_regular(root, bad))

    def test_git_symlink_modes_rejected_before_content_read(self):
        # Simulate core.symlinks=false: index says symlink, working tree is
        # a regular text file. Works without symlink privileges on Windows.
        for relative in ("docs/localized/README.pt-BR.md", "LICENSE"):
            with self.subTest(relative=relative), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp).resolve()
                subprocess.run(["git", "init", "-q"], cwd=root, check=True,
                               capture_output=True)
                fixture = root / relative
                fixture.parent.mkdir(parents=True, exist_ok=True)
                fixture.write_text("synthetic-link-target", encoding="utf-8")
                oid = subprocess.run(["git", "hash-object", "-w", "--stdin"],
                                     cwd=root, input=b"synthetic-link-target",
                                     check=True, capture_output=True).stdout.decode().strip()
                subprocess.run(["git", "update-index", "--add", "--cacheinfo",
                                "120000," + oid + "," + relative],
                               cwd=root, check=True, capture_output=True)
                self.assertTrue(fixture.is_file())
                _, preflight_errors = tracked_regular_files(root)
                self.assertIn("unsupported Git mode 120000: " + relative, preflight_errors)
                with patch.object(Path, "read_text", side_effect=AssertionError("premature read")):
                    errors, count = validate(root)
                self.assertIn("unsupported Git mode 120000: " + relative, errors)
                self.assertEqual(count, 0)

    def test_missing_required_files_fail_before_read(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            subprocess.run(["git", "init", "-q"], cwd=root, check=True,
                           capture_output=True)
            (root / "LICENSE").write_text("MIT License", encoding="utf-8")
            subprocess.run(["git", "add", "LICENSE"], cwd=root, check=True,
                           capture_output=True)
            with patch.object(Path, "read_text", side_effect=AssertionError("premature read")):
                errors, count = validate(root)
            self.assertIn("missing tracked locale: README.md", errors)
            self.assertEqual(count, 0)


    def test_dockerfile_accepts_pinned_non_root(self):
        text = "FROM python:3.12-slim" + DIGEST + " AS build\nFROM build\nUSER 10001:10001\n"
        self.assertEqual(dockerfile_errors(text), [])

    def test_dockerfile_rejects_unpinned_or_root(self):
        pinned = "FROM python:3.12-slim" + DIGEST + "\n"
        root = "Dockerfile final stage runs as root"
        unpinned = "Dockerfile line 1: base image without tag and digest"
        self.assertIn(unpinned, dockerfile_errors("FROM python:latest\nUSER 10001\n"))
        self.assertIn(unpinned, dockerfile_errors("FROM python" + DIGEST + "\nUSER 10001\n"))
        self.assertIn(root, dockerfile_errors(pinned))
        self.assertIn(root, dockerfile_errors(pinned + "USER 0:0\n"))
        self.assertIn(root, dockerfile_errors(pinned.strip() + " AS a\nUSER 10001\n" + pinned))
        self.assertIn("Dockerfile has no base image", dockerfile_errors(""))

    def test_quality_tooling_uses_standard_library_only(self):
        for relative in ("scripts/validate.py", "scripts/compose_contract.py", "scripts/container_smoke.py",
                         "scripts/validate_curriculum.py", "scripts/practice_contract.py", "practice/check.py",
                         "tests/test_curriculum.py", "tests/test_practice.py", "tests/test_lessons.py",
                         "tests/test_bootstrap.py", "tests/test_compose_contract.py", "tests/test_reference.py",
                         "tests/test_projects.py", "tests/test_assessments.py", "scripts/projects.py", "scripts/assessments.py",
                         "stockyard/app/server.py", "stockyard/tests/test_server.py",
                         "scripts/stack_smoke.py", "stockyard-postgresql/start.py"):
            tree = ast.parse((ROOT / relative).read_text(encoding="utf-8"))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    names = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom) and node.level == 0:
                    names = [node.module]
                else:
                    continue
                for name in names:
                    top = name.split(".")[0]
                    with self.subTest(relative=relative, module=name):
                        self.assertTrue(top in sys.stdlib_module_names or top in ("scripts", "practice", "tests", "app"))


if __name__ == "__main__":
    unittest.main()
