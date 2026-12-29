import unittest

from degree20_five_support_frontier import support_five_frontier


class DegreeTwentyFiveSupportFrontierTests(unittest.TestCase):
    def test_complete_prime_sieve_counts(self):
        result = support_five_frontier()
        self.assertEqual(result["initial_supports"], 8568)
        self.assertEqual(
            [(row["prime"], row["survivors"]) for row in result["prime_stages"]],
            [
                (2, 4200),
                (3, 2605),
                (5, 1065),
                (7, 1065),
                (11, 1065),
                (13, 943),
                (17, 351),
                (19, 54),
            ],
        )
        self.assertEqual(result["after_prime_sieve"], 54)

    def test_mod_13_triple_certificates_leave_38_supports(self):
        result = support_five_frontier()
        self.assertEqual(result["excluded_by_mod_13_triple_certificates"], 16)
        self.assertEqual(result["unresolved_count"], 38)
        self.assertTrue(
            all(
                row["certificate"]["gcd_degree"] == 0
                for row in result["excluded_supports"]
            )
        )
        self.assertTrue(
            all(
                row["mod_13_residual_support"] in (
                    (3, 4, 19),
                    (3, 16, 19),
                    (4, 17, 19),
                    (16, 17, 19),
                )
                for row in result["excluded_supports"]
            )
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
