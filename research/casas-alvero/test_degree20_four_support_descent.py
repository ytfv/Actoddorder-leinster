import unittest
from itertools import combinations
from math import comb

import sympy as sp

from degree20_four_support_descent import (
    FINAL_PRIME,
    X,
    Y,
    pair_possible,
    run,
    singleton_possible,
    support3_equations_mod_p,
    support_sieve,
)


class DegreeTwentyFourSupportDescentTests(unittest.TestCase):
    def test_exhaustive_support_counts(self):
        result = support_sieve()
        self.assertEqual(result["total_supports"], 3060)
        self.assertEqual(
            [(x["prime"], x["survivors"]) for x in result["stages"]],
            [(2, 1240), (5, 252), (17, 60), (19, 4)],
        )

    def test_exact_final_supports(self):
        result = support_sieve()
        self.assertEqual(
            result["survivors"],
            [
                (3, 4, 10, 19),
                (3, 10, 16, 19),
                (4, 10, 17, 19),
                (10, 16, 17, 19),
            ],
        )

    def test_singleton_and_pair_formulas(self):
        self.assertFalse(singleton_possible(3, 13))
        self.assertFalse(pair_possible(3, 4, 13))
        self.assertFalse(pair_possible(3, 19, 13))
        self.assertTrue(pair_possible(5, 15, 5))
        self.assertFalse(pair_possible(5, 10, 5))
        self.assertFalse(pair_possible(10, 15, 5))

    def test_pair_formula_against_direct_univariate_gcd(self):
        # Independent formulation: a two-term support {a,b} admits a
        # nonzero second witness y exactly when the root equation and the
        # order-(20-b) Hasse equation have a common nonzero root over F_pbar.
        # This direct polynomial-gcd check does not use the t,u power relation
        # implemented by pair_possible.
        z = sp.Symbol("z_pair")
        checked = 0
        for p in (2, 5, 13, 17, 19):
            for a in range(2, 20):
                for b in range(a + 1, 20):
                    A = comb(20, a) % p
                    B = comb(20, b) % p
                    if A == 0 or B == 0:
                        continue
                    K = comb(b, a) % p
                    if A == 1:
                        # The coefficient of the b-term is A-1, hence zero:
                        # this is not a genuine two-term support.
                        direct = False
                    else:
                        root_equation = sp.Poly(
                            z**b - A*z**(b-a) + A - 1,
                            z, modulus=p,
                        )
                        derivative_equation = sp.Poly(
                            B*z**b - B*K*z**(b-a) + A - 1,
                            z, modulus=p,
                        )
                        # A != 1 makes the root equation nonzero at z=0,
                        # so any common root is a valid nonzero witness.
                        direct = sp.gcd(
                            root_equation, derivative_equation
                        ).degree() > 0
                    self.assertEqual(
                        pair_possible(a, b, p),
                        direct,
                        msg=f"pair mismatch for p={p}, a={a}, b={b}",
                    )
                    checked += 1
        self.assertEqual(checked, 92)

    def test_all_final_mod_13_triples(self):
        result = run()
        self.assertEqual(result["status"], "all 3060 support quadruples excluded")
        cases = result["mod_13_certificates"]
        self.assertEqual(
            [x["residual_support_mod_13"] for x in cases],
            [[3, 4, 19], [3, 16, 19], [4, 17, 19], [16, 17, 19]],
        )
        self.assertEqual(
            [x["triple_resultant"]["resultant_degrees"] for x in cases],
            [[361, 136], [361, 352], [361, 357], [361, 357]],
        )
        self.assertTrue(
            all(x["triple_resultant"]["gcd_degree"] == 0 for x in cases)
        )

    def test_independent_mod_13_groebner_certificates(self):
        # Cross-check resultant gcds with a different exact elimination algorithm.
        for support in ((3, 4, 19), (3, 16, 19), (4, 17, 19), (16, 17, 19)):
            equations = support3_equations_mod_p(support, FINAL_PRIME)
            basis = sp.groebner(
                [poly.as_expr() for poly in equations],
                X, Y, order="grevlex", domain=sp.GF(FINAL_PRIME)
            )
            self.assertEqual([poly.as_expr() for poly in basis.polys], [sp.Integer(1)])


if __name__ == "__main__":
    unittest.main(verbosity=2)
