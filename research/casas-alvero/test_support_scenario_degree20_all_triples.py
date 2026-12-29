import math
import unittest

from support_scenario_degree20_all_triples import run


class DegreeTwentyAllSupportTripleTests(unittest.TestCase):
    def test_all_816_support_triples_are_excluded(self):
        result = run(min_first_exponent=2)
        self.assertEqual(result["support_triples_checked"], 816)
        self.assertEqual(result["excluded"], 816)
        self.assertEqual(result["unresolved"], 0)
        self.assertEqual(result["max_resultant_12_degree"], 361)
        self.assertEqual(result["max_resultant_13_degree"], 360)

        for m1 in range(2, 18):
            block = result["by_first_exponent"][str(m1)]
            expected = math.comb(19 - m1, 2)
            self.assertEqual(block["checked"], expected)
            self.assertEqual(block["excluded"], expected)
            self.assertEqual(block["unresolved"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
