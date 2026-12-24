import unittest
from mission_data import Mission
from mission_filter import filter_missions, summarize_missions

class TestMissionFilter(unittest.TestCase):
    def setUp(self):
        self.missions = [
            Mission('NASA', 'Success'),
            Mission('NASA', 'Failure'),
            Mission('ESA', 'Success'),
            Mission('ESA', 'Partial Failure'),
            Mission('NASA', 'Success')
        ]

    def test_filter_by_agency(self):
        filtered = filter_missions(self.missions, agency='NASA')
        self.assertEqual(len(filtered), 3)
        self.assertEqual(filtered[0].agency, 'NASA')
        self.assertEqual(filtered[1].agency, 'NASA')
        self.assertEqual(filtered[2].agency, 'NASA')

    def test_filter_by_status(self):
        filtered = filter_missions(self.missions, status='Success')
        self.assertEqual(len(filtered), 3)
        self.assertEqual(filtered[0].status, 'Success')
        self.assertEqual(filtered[1].status, 'Success')
        self.assertEqual(filtered[2].status, 'Success')

    def test_combined_filter(self):
        filtered = filter_missions(self.missions, agency='NASA', status='Success')
        self.assertEqual(len(filtered), 2)
        self.assertEqual(filtered[0].agency, 'NASA')
        self.assertEqual(filtered[0].status, 'Success')
        self.assertEqual(filtered[1].agency, 'NASA')
        self.assertEqual(filtered[1].status, 'Success')

    def test_case_insensitive_filter(self):
        filtered = filter_missions(self.missions, agency='nasa', status='success')
        self.assertEqual(len(filtered), 3)
        self.assertEqual(filtered[0].agency, 'NASA')
        self.assertEqual(filtered[1].agency, 'NASA')
        self.assertEqual(filtered[2].agency, 'NASA')
        self.assertEqual(filtered[0].status, 'Success')
        self.assertEqual(filtered[1].status, 'Success')
        self.assertEqual(filtered[2].status, 'Success')

    def test_leading_trailing_whitespace(self):
        filtered = filter_missions(self.missions, agency='  NASA  ', status='  Success  ')
        self.assertEqual(len(filtered), 3)
        self.assertEqual(filtered[0].agency, 'NASA')
        self.assertEqual(filtered[1].agency, 'NASA')
        self.assertEqual(filtered[2].agency, 'NASA')
        self.assertEqual(filtered[0].status, 'Success')
        self.assertEqual(filtered[1].status, 'Success')
        self.assertEqual(filtered[2].status, 'Success')

    def test_no_matching_missions(self):
        filtered = filter_missions(self.missions, agency='ISS', status='Failure')
        self.assertEqual(len(filtered), 0)

    def test_correct_success_rate(self):
        filtered = filter_missions(self.missions, agency='NASA')
        summary = summarize_missions(filtered)
        self.assertEqual(summary['matching_missions'], 3)
        self.assertEqual(summary['successful_missions'], 2)
        self.assertEqual(summary['success_rate'], 66.7)

    def test_empty_result_success_rate(self):
        filtered = filter_missions(self.missions, agency='ISS')
        summary = summarize_missions(filtered)
        self.assertEqual(summary['matching_missions'], 0)
        self.assertEqual(summary['successful_missions'], 0)
        self.assertEqual(summary['success_rate'], 0.0)

if __name__ == '__main__':
    unittest.main()
