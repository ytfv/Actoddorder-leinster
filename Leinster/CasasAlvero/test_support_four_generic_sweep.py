"""Regression tests for the support-four generic resultant certificate."""
from __future__ import annotations

import unittest

from support_four_generic_sweep import (
    DEFAULT_PRIME,
    certify_support,
    maximum_weight_assignment,
    poly_gcd,
    poly_resultant,
)


class ModularArithmeticTests(unittest.TestCase):
    def test_linear_resultant_orientation(self):
        # Res(2X+3, 5X+7) = 2*7 - 3*5 = -1.
        self.assertEqual(
            poly_resultant([3, 2], [7, 5], DEFAULT_PRIME),
            DEFAULT_PRIME - 1,
        )

    def test_quadratic_linear_resultant(self):
        # Res(X^2+1, X+1) = (-1)^2 + 1 = 2.
        self.assertEqual(poly_resultant([1, 0, 1], [1, 1], DEFAULT_PRIME), 2)

    def test_degree_swap_uses_resultant_sign(self):
        # Res(X+1, X^3+2)=1, and swapping arguments changes the sign.
        p = DEFAULT_PRIME
        linear = [1, 1]
        cubic = [2, 0, 0, 1]
        self.assertEqual(poly_resultant(linear, cubic, p), 1)
        self.assertEqual(poly_resultant(cubic, linear, p), p - 1)

    def test_resultant_symmetry_for_odd_degree_product(self):
        p = DEFAULT_PRIME
        left = [3, 2]
        right = [7, 5]
        forward = poly_resultant(left, right, p)
        backward = poly_resultant(right, left, p)
        self.assertEqual(forward, (-backward) % p)

    def test_hungarian_matching(self):
        weights = [
            [7, 8, None],
            [6, 4, 9],
            [None, 5, 3],
        ]
        # Best matching: row0->col0 (7), row1->col2 (9), row2->col1 (5).
        self.assertEqual(maximum_weight_assignment(weights), 21)

    def test_gcd_normalization(self):
        p = DEFAULT_PRIME
        # (Z-1)^2 * (Z+2) and (Z-1) * (Z+2)^2.
        a = [2, -3, 0, 1]
        b = [-4, 0, 3, 1]
        self.assertEqual(poly_gcd(a, b, p), [p - 2, 1, 1])


class SupportFourGenericTests(unittest.TestCase):
    def test_support_1234_generic_branch(self):
        result = certify_support(2, 3, 4, DEFAULT_PRIME)
        self.assertEqual(result["rs_degree"], result["rs_bound"])
        self.assertEqual(result["rt_degree"], result["rt_bound"])
        self.assertEqual(result["forced_factor_degree"], 111)
        self.assertEqual(result["raw_gcd_degree"], 111)
        self.assertEqual(result["quotient_gcd_degree"], 0)

    def test_support_1245_generic_branch(self):
        result = certify_support(2, 4, 5, DEFAULT_PRIME)
        self.assertEqual(result["rs_degree"], result["rs_bound"])
        self.assertEqual(result["rt_degree"], result["rt_bound"])
        self.assertEqual(result["forced_factor_degree"], 124)
        self.assertEqual(result["raw_gcd_degree"], 124)
        self.assertEqual(result["quotient_gcd_degree"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
