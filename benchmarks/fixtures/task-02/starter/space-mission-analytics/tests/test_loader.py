"""Tests for loading mission records."""

import unittest
from pathlib import Path

from mission_analytics.loader import load_missions


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class TestMissionLoader(unittest.TestCase):

    def test_loads_all_missions(self):
        missions = load_missions(PROJECT_ROOT / "data" / "missions.csv")
        self.assertEqual(len(missions), 15)

    def test_loads_first_mission_correctly(self):
        missions = load_missions(PROJECT_ROOT / "data" / "missions.csv")
        first = missions[0]

        self.assertEqual(first.mission_id, "M001")
        self.assertEqual(first.mission_name, "Apollo 11")
        self.assertEqual(first.agency, "NASA")
        self.assertEqual(first.launch_year, 1969)
        self.assertEqual(first.status, "Success")


if __name__ == "__main__":
    unittest.main()
