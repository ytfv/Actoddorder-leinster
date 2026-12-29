import unittest
from math import comb

import sympy as sp

from degree20_five_support_frontier import support_five_frontier
from degree20_four_support_descent import pair_possible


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

    def test_pair_filter_matches_direct_polynomial_gcd(self):
        # Independent formulation of the two-witness equations. The direct
        # gcd test does not use the t,u power relation in pair_possible.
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
                        # The second coefficient is A-1, hence this is not
                        # a genuine two-term support.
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
                        # A != 1 ensures that any common root is nonzero.
                        direct = sp.gcd(
                            root_equation, derivative_equation
                        ).degree() > 0
                    self.assertEqual(
                        pair_possible(a, b, prime),
                        direct,
                        msg=f"pair mismatch at p={prime}, ({a},{b})",
                    )
                    checked += 1
        self.assertEqual(checked, 107)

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
