"""Regression tests for the exact six-root (6,4,4,2,2,2) profile scan."""
from __future__ import annotations

import itertools
import unittest

import sympy as sp

from attack_degree20_six_root_6_4_4_2_2_2 import (
    EXPECTED_ORBITS,
    PRIME,
    PROFILE,
)
from degree20_six_root_fixed_prime import (
    ELEMENTARY_DEGREES,
    VARIABLES,
    canonical_witness_assignments,
    check_profile,
    hasse_root_difference_equations,
    polynomial_mod_prime,
    root_coordinates,
    symmetry_actions,
    valuation_charts,
)
from attack_degree20_six_root_9_3_2_2_2_2 import (
    hasse_root_difference_equations as independent_existing_equation_builder,
)

T = sp.Symbol("T")


class SixRoot644222Tests(unittest.TestCase):
    def test_eight_charts_and_multiple_symmetry_classes(self):
        charts = valuation_charts(PROFILE)
        self.assertEqual(len(charts), 8)
        self.assertEqual(set(charts), set(EXPECTED_ORBITS))
        self.assertEqual(
            [len(symmetry_actions(chart)) for chart in charts],
            [2, 2, 4, 2, 6, 6, 4, 6],
        )
        self.assertEqual(sum(EXPECTED_ORBITS.values()), 4353)

    def test_symmetry_orbits_cover_all_raw_witness_assignments(self):
        for chart in valuation_charts(PROFILE):
            actions = symmetry_actions(chart)
            representatives = set(canonical_witness_assignments(chart))
            self.assertEqual(len(representatives), EXPECTED_ORBITS[chart])
            for assignment in itertools.product(range(6), repeat=4):
                orbit = [
                    tuple(action[label] for label in assignment)
                    for action in actions
                ]
                self.assertIn(min(orbit), representatives)

    def test_hasse_equations_match_direct_taylor_shift_and_previous_builder(self):
        for chart in valuation_charts(PROFILE):
            roots = root_coordinates(chart, PRIME)
            equations = hasse_root_difference_equations(chart, PRIME)
            previous = independent_existing_equation_builder(chart)
            for witness in range(6):
                for degree in ELEMENTARY_DEGREES:
                    self.assertEqual(equations[witness, degree], previous[witness, degree])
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

    def test_all_4353_fixed_prime_systems_have_unit_ideal(self):
        results = check_profile(PROFILE, EXPECTED_ORBITS, PRIME)
        self.assertEqual(len(results), 8)
        self.assertEqual(
            [result["unit_ideals"] for result in results],
            [EXPECTED_ORBITS[chart] for chart in valuation_charts(PROFILE)],
        )
        self.assertEqual(sum(result["unit_ideals"] for result in results), 4353)


if __name__ == "__main__":
    unittest.main(verbosity=2)
