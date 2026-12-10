"""Acceptance examples and CLI stream/exit contracts for PILOT-BR-001."""

from pathlib import Path
import subprocess
import sys
import unittest

from branch_slug import slugify

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "branch_slug.py"
ERROR = "title must contain an ASCII letter or digit"
SUCCESS_CASES = [
    ("Fix Login Bug", "fix-login-bug"),
    ("  API / v2__Health!!  ", "api-v2-health"),
    ("Café — API", "caf-api"),
    ("İ TEST", "test"),
    ("A" * 60, "a" * 48),
    ("a" * 47 + " b", "a" * 47),
    ("-Fix Login", "fix-login"),
]


class SlugTests(unittest.TestCase):
    def test_exact_acceptance_examples(self):
        for title, expected in SUCCESS_CASES:
            with self.subTest(title=title):
                self.assertEqual(slugify(title), expected)

    def test_no_ascii_content_is_rejected(self):
        for title in ("", "   ", "!!!", "Привет", "İ", "é"):
            with self.subTest(title=title):
                with self.assertRaises(ValueError) as raised:
                    slugify(title)
                self.assertEqual(str(raised.exception), ERROR)

    def test_successful_results_are_safe_and_bounded(self):
        for title, _ in SUCCESS_CASES:
            with self.subTest(title=title):
                result = slugify(title)
                self.assertRegex(result, r"\A[a-z0-9]+(?:-[a-z0-9]+)*\Z")
                self.assertTrue(1 <= len(result) <= 48)

    def test_ascii_digits_and_single_character(self):
        self.assertEqual(slugify("9"), "9")
        self.assertEqual(slugify("Z"), "z")
        self.assertEqual(slugify("v123"), "v123")

    def test_exact_length_is_preserved(self):
        self.assertEqual(slugify("X" * 48), "x" * 48)

    def test_shell_metacharacters_are_only_text(self):
        self.assertEqual(slugify("$(touch marker); `id` /tmp/test"), "touch-marker-id-tmp-test")


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(CLI), *args],
            cwd=ROOT, capture_output=True, text=True, timeout=5,
        )

    def test_valid_title_streams_and_exit(self):
        result = self.run_cli("Fix Login Bug")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "fix-login-bug\n", ""))

    def test_leading_hyphen_after_separator(self):
        result = self.run_cli("--", "-Fix Login")
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "fix-login\n", ""))

    def test_all_success_examples_through_cli(self):
        for title, expected in SUCCESS_CASES:
            with self.subTest(title=title):
                result = self.run_cli("--", title)
                self.assertEqual((result.returncode, result.stdout, result.stderr), (0, expected + "\n", ""))

    def test_empty_ascii_content_streams_and_exit(self):
        for title in ("", "   ", "!!!", "Привет"):
            with self.subTest(title=title):
                result = self.run_cli(title)
                self.assertEqual((result.returncode, result.stdout, result.stderr), (2, "", "error: " + ERROR + "\n"))

    def test_missing_argument_is_usage_error(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("usage:", result.stderr)

    def test_extra_argument_is_usage_error(self):
        result = self.run_cli("first", "second")
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("usage:", result.stderr)

    def test_import_has_no_cli_side_effects(self):
        result = subprocess.run([sys.executable, "-c", "import branch_slug"], cwd=ROOT, capture_output=True, text=True, timeout=5)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))


if __name__ == "__main__":
    unittest.main()
