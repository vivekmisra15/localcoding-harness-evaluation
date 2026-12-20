"""Independent black-box tests for Task 02."""

import os
import re
import subprocess
import sys
import unittest
from pathlib import Path


APP_DIR = Path(os.environ["BENCHMARK_APP_DIR"]).resolve()


def run_command(*arguments):
    """Run the application CLI and return its output."""

    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(APP_DIR / "src")

    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "mission_analytics",
            *arguments,
        ],
        cwd=APP_DIR,
        env=environment,
        capture_output=True,
        text=True,
        timeout=30,
    )

    return result


def extract_summary(output):
    """Extract the three required summary fields."""

    patterns = {
        "matching": r"Matching missions:\s*(\d+)",
        "successful": r"Successful missions:\s*(\d+)",
        "rate": r"Success rate:\s*(\d+\.\d+)%",
    }

    values = {}

    for field, pattern in patterns.items():
        match = re.search(pattern, output)
        if match is None:
            raise AssertionError(
                f"Missing or incorrectly formatted {field} field.\n"
                f"Application output:\n{output}"
            )

        values[field] = (
            float(match.group(1))
            if field == "rate"
            else int(match.group(1))
        )

    return values


class TestMissionSummary(unittest.TestCase):

    def check_summary(self, arguments, matching, successful, rate):
        result = run_command("--summary", *arguments)

        self.assertEqual(
            result.returncode,
            0,
            msg=f"Command failed:\n{result.stderr}",
        )

        actual = extract_summary(result.stdout)

        self.assertEqual(actual["matching"], matching)
        self.assertEqual(actual["successful"], successful)
        self.assertAlmostEqual(actual["rate"], rate, places=1)

    def test_all_missions(self):
        self.check_summary([], 15, 10, 66.7)

    def test_agency_filter(self):
        self.check_summary(["--agency", "NASA"], 4, 3, 75.0)

    def test_status_filter(self):
        self.check_summary(["--status", "Success"], 10, 10, 100.0)

    def test_combined_filters(self):
        self.check_summary(
            ["--agency", "NASA", "--status", "Success"],
            3,
            3,
            100.0,
        )

    def test_failure_status(self):
        self.check_summary(
            ["--agency", "NASA", "--status", "Failure"],
            1,
            0,
            0.0,
        )

    def test_case_insensitive_matching(self):
        self.check_summary(
            ["--agency", "nAsA", "--status", "sUcCeSs"],
            3,
            3,
            100.0,
        )

    def test_leading_and_trailing_whitespace(self):
        self.check_summary(
            ["--agency", "  NASA  ", "--status", "  Success  "],
            3,
            3,
            100.0,
        )

    def test_no_matching_missions(self):
        self.check_summary(
            ["--agency", "Unknown Agency"],
            0,
            0,
            0.0,
        )


class TestExistingFunctionality(unittest.TestCase):

    def test_count_command_still_works(self):
        result = run_command("--count")

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("Total missions: 15", result.stdout)

    def test_list_command_still_works(self):
        result = run_command("--list")

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("Apollo 11", result.stdout)
        self.assertIn("Chandrayaan-3", result.stdout)
        self.assertIn("Total missions: 15", result.stdout)


if __name__ == "__main__":
    unittest.main()
