import unittest

from support_scenario_degree20_m1_3 import run_scan


class DegreeTwentySupportM1ThreeTests(unittest.TestCase):
    def test_all_120_support_triples_are_excluded(self):
        result = run_scan()
        self.assertEqual(result["support_triples_checked"], 120)
        self.assertEqual(result["excluded"], 120)
        self.assertEqual(result["unresolved"], [])
        self.assertEqual(result["resultant_degree_ranges"]["R12"], (25, 361))
        self.assertEqual(result["resultant_degree_ranges"]["R13"], (24, 360))


if __name__ == "__main__":
    unittest.main(verbosity=2)
