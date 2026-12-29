"""Regression tests for the support-four generic resultant certificate."""
from __future__ import annotations

import unittest

import sympy as sp

from support_four_generic_sweep import (
    DEFAULT_PRIME,
    X,
    Z,
    certify_support,
    coefficient_arrays_in_z,
    interpolate_consecutive,
    maximum_weight_assignment,
    phi_valuation,
    poly_eval,
    poly_gcd,
    poly_resultant,
    sylvester_degree_bound,
    sylvester_min_valuation,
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


class IndependentKernelCrossChecks(unittest.TestCase):
    def test_euclidean_resultant_matches_sympy_on_small_degree_grid(self):
        """Cross-check the custom F_p resultant against exact SymPy determinants."""
        prime = DEFAULT_PRIME

        def coefficients(degree, seed):
            values = [
                (seed * 101 + index * index * 37 + index * 19 + 11)
                % (prime - 1) + 1
                for index in range(degree)
            ]
            # Keep the leading coefficient a unit and nonzero.
            values.append(seed + degree + 1)
            return values

        for degree_left in range(5):
            for degree_right in range(5):
                for seed in (1, 7, 23):
                    left = coefficients(degree_left, seed)
                    right = coefficients(degree_right, seed + 3)
                    left_expr = sum(value * X**i for i, value in enumerate(left))
                    right_expr = sum(value * X**i for i, value in enumerate(right))
                    expected = int(sp.resultant(left_expr, right_expr, X)) % prime
                    actual = poly_resultant(left, right, prime)
                    self.assertEqual(
                        actual,
                        expected,
                        (degree_left, degree_right, seed, left, right),
                    )

    def test_newton_interpolation_with_nonzero_offsets(self):
        """Recover exact coefficient arrays from consecutive values away from zero."""
        prime = DEFAULT_PRIME
        expected = [31, 0, 1907, 11, 23, 5, 2]
        for start in (0, 2, 37, 1001, 23456):
            values = [
                poly_eval(expected, start + index, prime)
                for index in range(len(expected))
            ]
            recovered = interpolate_consecutive(values, start, prime)
            target = [coefficient % prime for coefficient in expected]
            while len(target) > 1 and target[-1] == 0:
                target.pop()
            self.assertEqual(recovered, target, start)

    def test_sylvester_degree_matching_is_tight_on_small_exact_example(self):
        """Compare the combinatorial degree bound with an exact Q[z] resultant."""
        f = (Z + 1) * X**2 + (Z**2 + 3) * X + (Z + 2)
        g = (2 * Z**2 + 2 * Z + 4) * X + (3 * Z**3 + 5)
        _, f_degrees = coefficient_arrays_in_z(f, DEFAULT_PRIME)
        _, g_degrees = coefficient_arrays_in_z(g, DEFAULT_PRIME)
        bound = sylvester_degree_bound(f_degrees, g_degrees)
        exact = sp.Poly(sp.resultant(f, g, X), Z, domain=sp.ZZ)
        self.assertEqual(exact.degree(), 7)
        self.assertEqual(bound, exact.degree())

    def test_sylvester_minimum_valuation_matches_exact_resultant(self):
        """The assignment bound must be no larger than the true q-adic order."""
        q = Z - 1
        factor = sp.Poly(q, Z, domain=sp.ZZ)
        f = q * (X**2 + Z * X + 1)
        g = q * (X + Z)
        lower_bound = sylvester_min_valuation(f, g, factor)
        exact_resultant = sp.resultant(f, g, X)
        exact_order = phi_valuation(exact_resultant, factor)
        self.assertEqual(exact_order, 3)
        self.assertLessEqual(lower_bound, exact_order)
        self.assertEqual(lower_bound, exact_order)

    def test_hungarian_assignment_handles_negative_valuation_weights(self):
        weights = [
            [-1, -2, None],
            [-3, -1, -2],
            [None, -4, -1],
        ]
        self.assertEqual(maximum_weight_assignment(weights), -3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
