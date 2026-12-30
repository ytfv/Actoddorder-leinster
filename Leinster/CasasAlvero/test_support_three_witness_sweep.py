"""Independent direct-Hasse checks for the support-three recurrence."""
from __future__ import annotations

import itertools
import unittest

import sympy as sp

from support_three_witness_sweep import (
    DEGREE,
    PERMUTATIONS,
    U,
    V,
    scenario_polynomials,
)


def hasse_value(coefficients, order, root):
    """Evaluate D^[order] f at root directly from the monomial expansion."""
    value = sp.Integer(0)
    for deficiency, coefficient in coefficients.items():
        exponent = DEGREE - deficiency
        if exponent >= order:
            value += (
                coefficient
                * sp.binomial(exponent, order)
                * root ** (exponent - order)
            )
    return sp.expand(value)


def recurrence_coefficients(support, sigma):
    """Rebuild coefficients independently from the documented recurrence."""
    witnesses = {1: sp.Integer(1), 2: U, 3: V}
    coefficients = {0: sp.Integer(1)}
    for deficiency, label in zip(support, sigma):
        witness = witnesses[label]
        coefficients[deficiency] = sp.expand(
            -sum(
                sp.binomial(DEGREE - previous, deficiency - previous)
                * coefficient
                * witness ** (deficiency - previous)
                for previous, coefficient in coefficients.items()
            )
        )
    return coefficients


class DirectHasseRecurrenceTests(unittest.TestCase):
    # Includes low/high supports, the central region, and binomially
    # exceptional indices. Every bijective assignment is checked.
    SUPPORTS = (
        (2, 3, 4),
        (2, 18, 19),
        (8, 9, 10),
        (9, 10, 16),
        (17, 18, 19),
    )

    def test_all_selected_hasse_derivatives_vanish_identically(self):
        witnesses = {1: sp.Integer(1), 2: U, 3: V}
        for support in self.SUPPORTS:
            for sigma in PERMUTATIONS:
                with self.subTest(support=support, assignment=sigma):
                    coefficients = recurrence_coefficients(support, sigma)
                    for deficiency, label in zip(support, sigma):
                        order = DEGREE - deficiency
                        self.assertEqual(
                            hasse_value(coefficients, order, witnesses[label]),
                            0,
                        )

    def test_root_equations_are_exactly_the_polynomial_values(self):
        witnesses = (sp.Integer(1), U, V)
        for support in self.SUPPORTS:
            for sigma in PERMUTATIONS:
                with self.subTest(support=support, assignment=sigma):
                    coefficients = recurrence_coefficients(support, sigma)
                    equations = scenario_polynomials(support, sigma)
                    for witness, equation in zip(witnesses, equations):
                        direct_value = sp.expand(
                            sum(
                                coefficient
                                * witness ** (DEGREE - deficiency)
                                for deficiency, coefficient in coefficients.items()
                            )
                        )
                        self.assertEqual(sp.expand(equation - direct_value), 0)

    def test_all_816_supports_and_4896_assignments_directly(self):
        """Exhaustively audit the recurrence and root equations over Z[u,v]."""
        witnesses = {1: sp.Integer(1), 2: U, 3: V}
        roots = (sp.Integer(1), U, V)
        supports = tuple(itertools.combinations(range(2, DEGREE), 3))
        self.assertEqual(len(supports), 816)
        checked = 0

        for support in supports:
            for sigma in PERMUTATIONS:
                coefficients = recurrence_coefficients(support, sigma)

                # Check each active Hasse equation from the original
                # monomial formula, independently of scenario_polynomials.
                for deficiency, label in zip(support, sigma):
                    self.assertEqual(
                        hasse_value(
                            coefficients,
                            DEGREE - deficiency,
                            witnesses[label],
                        ),
                        0,
                    )

                # Check each of the three equations passed to Groebner
                # against direct evaluation of the polynomial at that root.
                equations = scenario_polynomials(support, sigma)
                for root, equation in zip(roots, equations):
                    direct_value = sp.expand(
                        sum(
                            coefficient * root ** (DEGREE - deficiency)
                            for deficiency, coefficient in coefficients.items()
                        )
                    )
                    self.assertEqual(sp.expand(equation - direct_value), 0)

                checked += 1

        self.assertEqual(checked, 4896)

    def test_all_six_assignments_are_enumerated(self):
        self.assertEqual(len(PERMUTATIONS), 6)
        self.assertEqual(set(PERMUTATIONS), set(itertools.permutations((1, 2, 3))))


if __name__ == "__main__":
    unittest.main()
