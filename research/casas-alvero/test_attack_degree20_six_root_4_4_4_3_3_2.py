"""Regression tests for the exact six-root (4,4,4,3,3,2) profile scan."""
from __future__ import annotations

import itertools
import unittest

import sympy as sp

from attack_degree20_six_root_4_4_4_3_3_2 import (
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


class SixRoot444332Tests(unittest.TestCase):
    def test_all_eight_valuation_charts_and_orbit_counts(self):
        charts = valuation_charts(PROFILE)
        self.assertEqual(len(charts), 8)
        self.assertEqual(set(charts), set(EXPECTED_ORBITS))
        self.assertEqual(sum(EXPECTED_ORBITS.values()), 4353)

    def test_full_multiplicity_stabilizers_cover_all_witness_assignments(self):
        expected_group_sizes = [6, 4, 6, 6, 2, 4, 2, 2]
        for chart, expected_size in zip(valuation_charts(PROFILE), expected_group_sizes):
            actions = symmetry_actions(chart)
            self.assertEqual(len(actions), expected_size)
            representatives = set(canonical_witness_assignments(chart))
            self.assertEqual(len(representatives), EXPECTED_ORBITS[chart])
            for assignment in itertools.product(range(6), repeat=4):
                orbit = [
                    tuple(action[label] for label in assignment)
                    for action in actions
                ]
                self.assertIn(min(orbit), representatives)

    def test_hasse_equations_match_taylor_shift_and_prior_builder(self):
        for chart in valuation_charts(PROFILE):
            roots = root_coordinates(chart, PRIME)
            equations = hasse_root_difference_equations(chart, PRIME)
            previous = independent_existing_equation_builder(chart)
            for witness in range(6):
                for degree in ELEMENTARY_DEGREES:
                    self.assertEqual(
                        equations[witness, degree],
                        previous[witness, degree],
                    )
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

    def test_all_4353_fixed_prime_systems_are_unit_ideals(self):
        results = check_profile(PROFILE, EXPECTED_ORBITS, PRIME)
        self.assertEqual(len(results), 8)
        self.assertEqual(
            [result["symmetry_orbits"] for result in results],
            [EXPECTED_ORBITS[chart] for chart in valuation_charts(PROFILE)],
        )
        self.assertEqual(
            [result["unit_ideals"] for result in results],
            [EXPECTED_ORBITS[chart] for chart in valuation_charts(PROFILE)],
        )
        self.assertEqual(sum(result["unit_ideals"] for result in results), 4353)


if __name__ == "__main__":
    unittest.main(verbosity=2)
