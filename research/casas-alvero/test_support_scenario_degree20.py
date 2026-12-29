import itertools
import unittest

import sympy as sp

from support_scenario_degree20 import (
    X,
    Y,
    eliminate_support,
    remove_nonzero_coordinate_monomial,
    scenario_equations,
)


class DegreeTwentySupportTripleCrossCheckTests(unittest.TestCase):
    def test_exactly_816_three_term_supports(self):
        supports = list(itertools.combinations(range(2, 20), 3))
        self.assertEqual(len(supports), 816)

    def test_smallest_support_has_unit_resultant_gcd(self):
        result = eliminate_support((2, 3, 4))
        self.assertEqual(result["status"], "excluded")
        self.assertEqual(result["gcd_degree"], 0)
        self.assertGreater(result["resultant_degrees"][0], 0)
        self.assertGreater(result["resultant_degrees"][1], 0)

    def test_smallest_support_also_has_unit_groebner_basis(self):
        equations = scenario_equations((2, 3, 4))
        basis = sp.groebner(
            [poly.as_expr() for poly in equations],
            X,
            Y,
            order="lex",
            domain=sp.QQ,
        )
        # A unit ideal has 1 in its reduced Groebner basis.
        self.assertEqual([poly.as_expr() for poly in basis.polys], [sp.Integer(1)])

    def test_coordinate_monomial_cancellation_is_exact(self):
        poly = sp.Poly(X**3 * Y**2 + 2 * X**4 * Y**3, X, Y, domain=sp.ZZ)
        reduced = remove_nonzero_coordinate_monomial(poly)
        common = sp.Poly(X**3 * Y**2, X, Y, domain=sp.ZZ)
        self.assertEqual(poly, common * reduced)


if __name__ == "__main__":
    unittest.main(verbosity=2)
