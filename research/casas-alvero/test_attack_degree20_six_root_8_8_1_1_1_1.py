"""Regression tests for the mixed F_31/Q exclusion of (8,8,1,1,1,1)."""
from __future__ import annotations

import itertools
import unittest

import sympy as sp

from attack_degree20_six_root_8_8_1_1_1_1 import (
    EXPECTED_MODULAR_UNITS,
    EXPECTED_ORBITS,
    PROFILE,
    PRIME,
    check_profile,
    rational_hasse_root_difference_equations,
)
from degree20_six_root_fixed_prime import (
    ELEMENTARY_DEGREES,
    VARIABLES,
    canonical_witness_assignments,
    hasse_root_difference_equations,
    polynomial_mod_prime,
    root_coordinates,
    symmetry_actions,
    valuation_charts,
)

T = sp.Symbol("T")


class SixRoot881111Tests(unittest.TestCase):
    def test_four_charts_and_full_stabilizers(self):
        charts = valuation_charts(PROFILE)
        self.assertEqual(len(charts), 4)
        self.assertEqual(set(charts), set(EXPECTED_ORBITS))
        self.assertEqual(
            [len(symmetry_actions(chart)) for chart in charts],
            [4, 6, 6, 24],
        )
        for chart in charts:
            self.assertEqual(
                len(canonical_witness_assignments(chart)),
                EXPECTED_ORBITS[chart],
            )

    def test_orbit_representatives_cover_all_raw_witness_assignments(self):
        for chart in valuation_charts(PROFILE):
            actions = symmetry_actions(chart)
            representatives = set(canonical_witness_assignments(chart))
            for assignment in itertools.product(range(6), repeat=4):
                orbit = [
                    tuple(action[label] for label in assignment)
                    for action in actions
                ]
                self.assertIn(min(orbit), representatives)

    def test_rational_builder_reduces_to_the_independent_modular_builder(self):
        for chart in valuation_charts(PROFILE):
            rational = rational_hasse_root_difference_equations(chart)
            modular = hasse_root_difference_equations(chart, PRIME)
            for witness in range(6):
                for degree in ELEMENTARY_DEGREES:
                    self.assertEqual(
                        polynomial_mod_prime(rational[witness, degree].as_expr(), PRIME),
                        modular[witness, degree],
                    )

    def test_all_96_hasse_equations_match_direct_taylor_expansion(self):
        for chart in valuation_charts(PROFILE):
            roots = root_coordinates(chart, PRIME)
            equations = hasse_root_difference_equations(chart, PRIME)
            for witness in range(6):
                for degree in ELEMENTARY_DEGREES:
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
                        if monomial[0] == 20 - degree
                    )
                    self.assertEqual(
                        polynomial_mod_prime(direct_coefficient, PRIME),
                        equations[witness, degree],
                    )

    def test_mixed_certificate_covers_all_1349_witness_systems(self):
        results = check_profile()
        self.assertEqual(
            [row["witness_orbits"] for row in results],
            [EXPECTED_ORBITS[chart] for chart in valuation_charts(PROFILE)],
        )
        self.assertEqual(
            [row["F31_unit_ideals"] for row in results],
            [EXPECTED_MODULAR_UNITS[chart] for chart in valuation_charts(PROFILE)],
        )
        self.assertEqual(
            sum(row["F31_unit_ideals"] for row in results), 1319
        )
        self.assertEqual(sum(row["Q_unit_ideals"] for row in results), 30)
        self.assertEqual(sum(row["unresolved"] for row in results), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
