"""Regression tests for the exact six-root (9,3,2,2,2,2) exclusion."""
from __future__ import annotations

import itertools
import unittest

import sympy as sp

from attack_degree20_six_root_9_3_2_2_2_2 import (
    DEGREES,
    ELEMENTARY_DEGREES,
    EXPECTED_ORBITS,
    PRIME,
    PROFILE,
    T,
    VARIABLES,
    canonical_witness_assignments,
    check_all,
    hasse_root_difference_equations,
    polynomial_mod_prime,
    root_coordinates,
    symmetry_actions,
    valuation_charts,
)


class SixRoot932222Tests(unittest.TestCase):
    def test_all_valuation_charts_are_present(self):
        charts = valuation_charts()
        self.assertEqual(len(charts), 7)
        self.assertEqual(set(charts), set(EXPECTED_ORBITS))
        self.assertEqual(sum(EXPECTED_ORBITS.values()), 2562)

    def test_stabilizer_orbits_cover_all_labelled_assignments(self):
        for chart in valuation_charts():
            actions = symmetry_actions(chart)
            representatives = set(canonical_witness_assignments(chart))
            self.assertEqual(len(representatives), EXPECTED_ORBITS[chart])
            for assignment in itertools.product(range(6), repeat=4):
                orbit = [
                    tuple(action[label] for label in assignment)
                    for action in actions
                ]
                self.assertIn(min(orbit), representatives)

    def test_hasse_equations_match_direct_taylor_expansion(self):
        # Independently construct [T^d] f(alpha_j+T) for all six roots,
        # four Hasse orders, and all seven charts, then reduce the result mod 19.
        for chart in valuation_charts():
            roots = root_coordinates(chart)
            equations = hasse_root_difference_equations(chart)
            for witness in range(6):
                for derivative_order, elementary_degree in zip(
                    DEGREES, ELEMENTARY_DEGREES
                ):
                    self.assertGreaterEqual(derivative_order, chart[witness])
                    shifted = T ** chart[witness] * sp.prod(
                        (roots[witness] - roots[other] + T) ** chart[other]
                        for other in range(6)
                        if other != witness
                    )
                    expanded = sp.Poly(
                        sp.expand(shifted), T, *VARIABLES, domain=sp.QQ
                    )
                    direct_coefficient = sum(
                        coefficient
                        * VARIABLES[0] ** monomial[1]
                        * VARIABLES[1] ** monomial[2]
                        * VARIABLES[2] ** monomial[3]
                        for monomial, coefficient in expanded.terms()
                        if monomial[0] == derivative_order
                    )
                    self.assertEqual(
                        polynomial_mod_prime(direct_coefficient),
                        equations[witness, elementary_degree],
                    )

    def test_all_2562_fixed_prime_systems_have_unit_ideal(self):
        results = check_all()
        self.assertEqual(len(results), 7)
        self.assertEqual(
            [result["symmetry_orbits"] for result in results],
            [EXPECTED_ORBITS[chart] for chart in valuation_charts()],
        )
        self.assertEqual(
            [result["unit_ideals"] for result in results],
            [EXPECTED_ORBITS[chart] for chart in valuation_charts()],
        )
        self.assertEqual(sum(result["unit_ideals"] for result in results), 2562)


if __name__ == "__main__":
    unittest.main(verbosity=2)
