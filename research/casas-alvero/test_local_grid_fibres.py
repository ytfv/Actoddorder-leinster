import unittest
from fractions import Fraction

import sympy as sp

from local_grid_fibres import (
    coefficient_grid,
    q_system,
    restricted_growth_words,
    run_degree,
)


class LocalGridFibreTests(unittest.TestCase):
    def test_degree_five_symmetry_and_grid_counts(self):
        self.assertEqual(len(restricted_growth_words(5)), 15)
        self.assertEqual(len(coefficient_grid(5)), 6)

    def test_degree_five_formula_and_exact_rational_coefficients(self):
        word = (1, 1, 1, 1)
        ys, equations = q_system(5, word, (Fraction(1),) * 3)
        x, y, z = ys
        self.assertEqual(len(equations), 3)
        self.assertTrue(all(sp.Poly(e, *ys, domain=sp.QQ).as_expr() == e for e in equations))
        # For j_4=1, Q_4=e_1(y)+e_2(y) at c_4=1.
        self.assertEqual(sp.expand(equations[-1] - sum(ys)), x*y + x*z + y*z)

    def test_positive_dimensional_global_fibre_is_not_mislabelled(self):
        x, y = sp.symbols("x y")
        # The zero set is the isolated origin together with the line y=1.
        # A global dimension test therefore cannot decide local isolation.
        result = sp.groebner(
            [x * (y - 1), y * (y - 1)], x, y,
            order="grevlex", domain=sp.QQ
        )
        self.assertFalse(result.is_zero_dimensional)

    def test_complete_degree_five_screen(self):
        result = run_degree(5)
        self.assertEqual(result["symmetry_representatives"], 15)
        self.assertEqual(result["grid_size"], 6)
        self.assertEqual(result["premise_c1_zero_dimensional"], 15)
        self.assertEqual(result["premise_c1_total"], 15)
        self.assertEqual(result["grid_zero_dimensional"], 90)
        self.assertEqual(result["grid_total"], 90)
        self.assertEqual(result["grid_inconclusive"], [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
