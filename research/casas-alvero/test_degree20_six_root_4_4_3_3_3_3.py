"""Regression tests for the profile (4,4,3,3,3,3) exact exclusion."""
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

PROFILE = (3, 3, 3, 3, 4, 4)
EXPECTED = {
    (3, 3, 3, 3, 4, 4): 456,
    (3, 4, 3, 3, 3, 4): 371,
    (4, 3, 3, 3, 3, 4): 371,
    (4, 4, 3, 3, 3, 3): 151,
}


def _orbit_key(multiplicities, assignment):
    masks = [0] * 6
    for bit, root_index in enumerate(assignment):
        masks[root_index] |= 1 << bit
    tail = tuple(sorted(
        (multiplicities[j], masks[j]) for j in range(2, 6)
    ))
    return masks[0], masks[1], tail


class Degree20Profile443333Tests(unittest.TestCase):
    def test_all_four_centroid_minimum_root_charts(self):
        charts = charted_profiles(PROFILE)
        self.assertEqual(
            {tuple(chart): len(canonical_witness_assignments(tuple(chart)))
             for chart in charts},
            EXPECTED,
        )
        self.assertEqual(sum(EXPECTED.values()), 1349)

    def test_equal_multiplicity_quotients_cover_all_labelled_assignments(self):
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

    def test_root_difference_hasse_identity_in_this_profile(self):
        chart = (3, 3, 3, 3, 4, 4)
        equations = root_difference_equations(chart)
        x_value, y_value, z_value = 2, 3, 5
        multiplicities = chart
        w_value = -sp.Rational(
            multiplicities[1]
            + multiplicities[2] * x_value
            + multiplicities[3] * y_value
            + multiplicities[4] * z_value,
            multiplicities[5],
        )
        roots = (0, 1, x_value, y_value, z_value, w_value)
        self.assertEqual(
            sum(m * r for m, r in zip(multiplicities, roots)), 0
        )
        self.assertEqual(len(set(roots)), 6)

        t = sp.symbols("t")
        polynomial = sp.Poly(
            sp.prod(
                (t - root) ** multiplicity
                for root, multiplicity in zip(roots, multiplicities)
            ),
            t,
            domain=sp.QQ,
        )
        substitutions = dict(zip(VARIABLES, (x_value, y_value, z_value)))
        orders = (18, 17, 16, 15)
        for j, root in enumerate(roots):
            shifted = sp.Poly(
                sp.expand(polynomial.as_expr().subs(t, root + t)),
                t,
                domain=sp.QQ,
            )
            for order, symmetric_order in zip(orders, SYMMETRIC_ORDERS):
                lhs = shifted.nth(order)
                rhs = equations[j, symmetric_order].as_expr().subs(substitutions)
                self.assertEqual(sp.Rational(lhs), sp.Rational(rhs))


if __name__ == "__main__":
    unittest.main(verbosity=2)
