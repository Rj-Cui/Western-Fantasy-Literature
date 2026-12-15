from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "scripts" / "check_prose.py"


def run_checker(*args: str) -> tuple[int, dict]:
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return proc.returncode, json.loads(proc.stdout)


class ProseCheckerTests(unittest.TestCase):
    def test_good_zh_passes(self) -> None:
        code, result = run_checker(
            "--file", str(HERE / "checker-good-zh.md"), "--lang", "zh",
            "--min-chars", "100", "--max-chars", "300",
        )
        self.assertEqual(code, 0, result)
        self.assertEqual(result["verdict"], "pass")
        self.assertEqual(result["failed"], [])

    def test_bad_zh_fails_quote_and_placeholder(self) -> None:
        code, result = run_checker(
            "--file", str(HERE / "checker-bad-zh.md"), "--lang", "zh",
        )
        self.assertEqual(code, 1, result)
        self.assertIn("ascii_double_quote", result["failed"])
        self.assertIn("placeholder", result["failed"])
        self.assertIn("paragraph_length", result["warnings"])

    def test_good_en_passes(self) -> None:
        code, result = run_checker(
            "--file", str(HERE / "checker-good-en.md"), "--lang", "en",
            "--min-words", "60", "--max-words", "200", "--strict",
        )
        self.assertEqual(code, 0, result)
        self.assertEqual(result["verdict"], "pass")
        self.assertEqual(result["failed"], [])

    def test_length_failure(self) -> None:
        code, result = run_checker(
            "--file", str(HERE / "checker-good-zh.md"), "--lang", "zh",
            "--min-chars", "1000",
        )
        self.assertEqual(code, 1, result)
        self.assertIn("length", result["failed"])

    def test_missing_file_fails(self) -> None:
        code, result = run_checker(
            "--file", str(HERE / "does-not-exist.md"), "--lang", "zh",
        )
        self.assertEqual(code, 1, result)
        self.assertIn("file_exists", result["failed"])

    def test_strict_turns_warning_into_failure(self) -> None:
        code, result = run_checker(
            "--file", str(HERE / "checker-bad-zh.md"), "--lang", "zh", "--strict",
        )
        self.assertEqual(code, 1, result)
        self.assertEqual(result["verdict"], "fail")
        self.assertIn("paragraph_length", result["warnings"])


if __name__ == "__main__":
    unittest.main()
