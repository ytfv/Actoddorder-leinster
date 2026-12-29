"""Regression tests for the degree-20 six-root (4,4,4,4,2,2) exclusion."""
from __future__ import annotations

import itertools
import unittest

import sympy as sp

from degree20_six_root_4_4_4_4_2_2 import (
    EXPECTED_CHARTS,
    EXPECTED_ORBIT_COUNTS,
    PROFILE,
    canonical_witness_assignments,
    equal_multiplicity_groups,
    run_audit,
    symmetry_actions,
    valuation_charts,
)


class Degree20SixRoot444422Tests(unittest.TestCase):
    def test_all_centroid_and_minimum_valuation_charts_are_present(self):
        charts = valuation_charts(PROFILE)
        self.assertEqual(charts, EXPECTED_CHARTS)
        self.assertEqual(len(charts), 4)
        self.assertTrue(all(sorted(chart) == sorted(PROFILE) for chart in charts))

    def test_equal_multiplicity_orbits_cover_all_1296_labelled_assignments(self):
        for chart, expected in zip(EXPECTED_CHARTS, EXPECTED_ORBIT_COUNTS):
            groups = equal_multiplicity_groups(chart)
            actions = symmetry_actions(groups)
            representatives = set(canonical_witness_assignments(groups))
            self.assertEqual(len(representatives), expected)
            for raw in itertools.product(range(6), repeat=4):
                orbit_minimum = min(
                    tuple(action[label] for label in raw) for action in actions
                )
                self.assertIn(orbit_minimum, representatives)

    def test_hasse_root_difference_formula_by_direct_taylor_expansion(self):
        t = sp.symbols("t")
        # Choose a rational six-root configuration satisfying the centroid
        # equation in each chart, then compare direct Taylor coefficients with
        # elementary symmetric values at every root and for all four orders.
        for chart in EXPECTED_CHARTS:
            m = chart
            w = sp.Rational(-(m[1] + 2 * m[2] + 3 * m[3] + 5 * m[4]), m[5])
            roots = [sp.Integer(0), sp.Integer(1), sp.Integer(2), sp.Integer(3), sp.Integer(5), w]
            self.assertEqual(len(set(roots)), 6)
            for witness in range(6):
                differences = [
                    roots[witness] - roots[other]
                    for other in range(6) if other != witness
                    for _ in range(m[other])
                ]
                elementary = [sp.Integer(1)] + [sp.Integer(0)] * 5
                for difference in differences:
                    for degree in range(5, 0, -1):
                        elementary[degree] += difference * elementary[degree - 1]
                shifted = t ** m[witness] * sp.prod(
                    (t + roots[witness] - roots[other]) ** m[other]
                    for other in range(6) if other != witness
                )
                polynomial = sp.Poly(sp.expand(shifted), t)
                for degree in range(2, 6):
                    self.assertEqual(
                        polynomial.coeff_monomial(t ** (20 - degree)),
                        elementary[degree],
                    )

    def test_all_1349_exact_finite_field_ideals_are_unit(self):
        results = run_audit()
        self.assertEqual(
            [result["orbit_representatives"] for result in results],
            list(EXPECTED_ORBIT_COUNTS),
        )
        self.assertEqual(
            [result["unit_ideals"] for result in results],
            list(EXPECTED_ORBIT_COUNTS),
        )
        self.assertEqual(sum(result["unit_ideals"] for result in results), 1349)
        self.assertTrue(all(not result["survivors"] for result in results))


if __name__ == "__main__":
    unittest.main(verbosity=2)
