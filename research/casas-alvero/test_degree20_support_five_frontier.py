import unittest
from itertools import combinations
from math import comb

import sympy as sp

from degree20_support_five_frontier import (
    FINAL_PRIME,
    X,
    Y,
    pair_possible,
    run_frontier,
    singleton_possible,
    support_sieve,
    triple_certificate,
)


class DegreeTwentySupportFiveFrontierTests(unittest.TestCase):
    def test_exhaustive_sieve_counts(self):
        stages, candidates = support_sieve()
        self.assertEqual(sum(1 for _ in combinations(range(2, 20), 5)), 8568)
        self.assertEqual(
            stages,
            [
                {"prime": 2, "survivors": 4200},
                {"prime": 5, "survivors": 1184},
                {"prime": 17, "survivors": 415},
                {"prime": 19, "survivors": 58},
                {"prime": 3, "survivors": 54},
            ],
        )
        self.assertEqual(len(candidates), 54)

    def test_pair_filter_matches_direct_univariate_gcd(self):
        # Independent formulation of the two-witness equations. This tests
        # the finite-field pruning without using the t,u power relation.
        z = sp.Symbol("z_pair")
        checked = 0
        for prime in (2, 3, 5, 13, 17, 19):
            for a in range(2, 20):
                for b in range(a + 1, 20):
                    A = comb(20, a) % prime
                    B = comb(20, b) % prime
                    if A == 0 or B == 0:
                        continue
                    K = comb(b, a) % prime
                    if A == 1:
                        direct = False
                    else:
                        root_equation = sp.Poly(
                            z**b - A * z**(b-a) + A - 1,
                            z,
                            modulus=prime,
                        )
                        derivative_equation = sp.Poly(
                            B * z**b - B * K * z**(b-a) + A - 1,
                            z,
                            modulus=prime,
                        )
                        direct = sp.gcd(
                            root_equation, derivative_equation
                        ).degree() > 0
                    self.assertEqual(
                        pair_possible(a, b, prime),
                        direct,
                        msg=f"mismatch at p={prime}, support=({a},{b})",
                    )
                    checked += 1
        self.assertEqual(checked, 107)

    def test_all_mod_13_three_term_residuals_are_excluded(self):
        result = run_frontier()
        self.assertEqual(result["total_supports"], 8568)
        self.assertEqual(result["candidates_after_pruning"], 54)
        self.assertEqual(
            result["mod_13_eligible_size_counts"],
            {"1": 0, "2": 0, "3": 16, "4": 38, "5": 0},
        )
        self.assertEqual(result["eliminated_by_mod_13_triple_certificates"], 16)
        self.assertEqual(result["unresolved_supports"], 38)
        self.assertEqual(
            result["status"],
            "exploratory frontier only; support size five is not excluded",
        )

        certificates = {
            tuple(row["support"]): (
                row["resultant_degrees"], row["gcd_degree"], row["excluded"]
            )
            for row in result["unique_mod_13_triple_certificates"]
        }
        self.assertEqual(
            certificates,
            {
                (3, 4, 19): ([361, 136], 0, True),
                (3, 16, 19): ([361, 352], 0, True),
                (4, 17, 19): ([361, 357], 0, True),
                (16, 17, 19): ([361, 357], 0, True),
            },
        )

    def test_unresolved_frontier_has_four_mod_13_eligible_indices(self):
        result = run_frontier()
        self.assertEqual(len(result["unresolved_cases"]), 38)
        self.assertTrue(
            all(len(case["eligible_support_mod_13"]) == 4
                for case in result["unresolved_cases"])
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
