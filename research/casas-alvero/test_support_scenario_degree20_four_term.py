import unittest

from support_scenario_degree20_four_term import run_three_root_prefix


class DegreeTwentyFourTermSupportSliceTests(unittest.TestCase):
    def test_prefix_234_all_three_witness_partitions_are_excluded(self):
        result = run_three_root_prefix((2, 3, 4), 5, 19)
        self.assertEqual(result["supports_checked"], 15)
        self.assertEqual(result["scenarios_checked"], 90)
        self.assertEqual(result["excluded"], 90)
        self.assertEqual(result["unresolved"], [])
        self.assertEqual(result["resultant_degree_range"], [18, 361])


if __name__ == "__main__":
    unittest.main(verbosity=2)
