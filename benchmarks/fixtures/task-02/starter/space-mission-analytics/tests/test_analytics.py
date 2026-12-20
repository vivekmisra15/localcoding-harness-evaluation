"""Tests for basic mission analytics."""

import unittest

from mission_analytics.analytics import count_by_status, total_missions
from mission_analytics.models import Mission


class TestMissionAnalytics(unittest.TestCase):

    def setUp(self):
        self.missions = [
            Mission("M001", "Apollo 11", "NASA", 1969, "Success"),
            Mission("M002", "Mars Climate Orbiter", "NASA", 1998, "Failure"),
            Mission("M003", "Rosetta", "ESA", 2004, "Success"),
            Mission("M004", "Beagle 2", "ESA", 2003, "Partial Failure"),
        ]

    def test_total_missions(self):
        self.assertEqual(total_missions(self.missions), 4)

    def test_total_missions_empty_list(self):
        self.assertEqual(total_missions([]), 0)

    def test_count_by_status(self):
        expected = {
            "Success": 2,
            "Failure": 1,
            "Partial Failure": 1,
        }
        self.assertEqual(count_by_status(self.missions), expected)

    def test_count_by_status_empty_list(self):
        self.assertEqual(count_by_status([]), {})


if __name__ == "__main__":
    unittest.main()
