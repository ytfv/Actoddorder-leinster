import unittest

from degree20_support_scenario_m1_3 import (
    all_supports,
    eliminate_support,
    scenario_equations,
)


class Degree20SupportMinimumThreeTests(unittest.TestCase):
    def test_exhaustive_support_count(self):
        supports = all_supports()
        self.assertEqual(len(supports), 120)
        self.assertEqual(supports[0], (3, 4, 5))
        self.assertEqual(supports[-1], (3, 18, 19))

    def test_invalid_supports_rejected(self):
        for support in ((2, 4, 5), (3, 3, 5), (3, 4, 20)):
            with self.subTest(support=support):
                with self.assertRaises(ValueError):
                    scenario_equations(support)

    def test_boundary_supports_have_exact_coprime_resultants(self):
        for support in ((3, 4, 5), (3, 4, 19), (3, 10, 19), (3, 18, 19)):
            with self.subTest(support=support):
                result = eliminate_support(support)
                self.assertEqual(result["status"], "excluded")
                self.assertEqual(result["gcd_degree"], 0)
                self.assertTrue(all(d > 0 for d in result["resultant_degrees"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
