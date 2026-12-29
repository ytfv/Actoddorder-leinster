"""Regression tests for the six-root profile (2,2,2,2,4,8)."""
import itertools
import unittest

import sympy as sp

from degree20_six_root_profile15 import (
    SYMMETRIC_ORDERS,
    VARIABLES,
    canonical_witness_assignments,
    root_difference_equations,
)
from degree20_six_root_profile_sweep import charted_profiles

PROFILE = (2, 2, 2, 2, 4, 8)
EXPECTED_COUNTS = {
    (2, 2, 2, 2, 4, 8): 776,
    (2, 4, 2, 2, 2, 8): 371,
    (2, 8, 2, 2, 2, 4): 371,
    (4, 2, 2, 2, 2, 8): 371,
    (4, 8, 2, 2, 2, 2): 151,
    (8, 2, 2, 2, 2, 4): 371,
    (8, 4, 2, 2, 2, 2): 151,
}


def _orbit_key(multiplicities, assignment):
    masks = [0] * 6
    for bit, root_index in enumerate(assignment):
        masks[root_index] |= 1 << bit
    tail = tuple(sorted(
        (multiplicities[j], masks[j]) for j in range(2, 6)
    ))
    return masks[0], masks[1], tail


class Degree20Profile222248Tests(unittest.TestCase):
    def test_all_centroid_minimum_root_charts(self):
        charts = charted_profiles(PROFILE)
        observed = {
            tuple(chart): len(canonical_witness_assignments(tuple(chart)))
            for chart in charts
        }
        self.assertEqual(observed, EXPECTED_COUNTS)
        self.assertEqual(sum(observed.values()), 2562)

    def test_equal_multiplicity_orbits_cover_all_labelled_assignments(self):
        raw = list(itertools.product(range(6), repeat=4))
        self.assertEqual(len(raw), 1296)
        for chart in charted_profiles(PROFILE):
            chart = tuple(chart)
            representatives = canonical_witness_assignments(chart)
            representative_keys = {
                _orbit_key(chart, assignment) for assignment in representatives
            }
            self.assertEqual(len(representative_keys), len(representatives))
            self.assertTrue(all(
                _orbit_key(chart, assignment) in representative_keys
                for assignment in raw
            ))

    def test_root_difference_hasse_identity(self):
        chart = (2, 2, 2, 2, 4, 8)
        equations = root_difference_equations(chart)
        x_value, y_value, z_value = 2, 3, 5
        m = chart
        w_value = -sp.Rational(
            m[1] + m[2] * x_value + m[3] * y_value + m[4] * z_value,
            m[5],
        )
        roots = (0, 1, x_value, y_value, z_value, w_value)
        self.assertEqual(sum(mult * root for mult, root in zip(m, roots)), 0)
        self.assertEqual(len(set(roots)), 6)

        t = sp.symbols("t")
        polynomial = sp.Poly(
            sp.prod(
                (t - root) ** multiplicity
                for root, multiplicity in zip(roots, m)
            ),
            t,
            domain=sp.QQ,
        )
        substitutions = dict(zip(VARIABLES, (x_value, y_value, z_value)))
        for j, root in enumerate(roots):
            shifted = sp.Poly(
                sp.expand(polynomial.as_expr().subs(t, root + t)),
                t,
                domain=sp.QQ,
            )
            for order, symmetric_order in zip((18, 17, 16, 15), SYMMETRIC_ORDERS):
                lhs = sp.Rational(shifted.nth(order))
                rhs = sp.Rational(
                    equations[j, symmetric_order].as_expr().subs(substitutions)
                )
                self.assertEqual(lhs, rhs)


if __name__ == "__main__":
    unittest.main(verbosity=2)
