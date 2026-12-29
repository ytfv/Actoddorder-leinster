"""Regression tests for the two additional four-plus-two six-root profiles."""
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

PROFILES = (
    (2, 2, 2, 2, 6, 6),
    (2, 2, 4, 4, 4, 4),
)
EXPECTED_COUNTS = {
    (2, 2, 2, 2, 6, 6): (456, 371, 371, 151),
    (2, 2, 4, 4, 4, 4): (151, 371, 371, 456),
}


def _orbit_key(multiplicities, assignment):
    masks = [0] * 6
    for bit, root_index in enumerate(assignment):
        masks[root_index] |= 1 << bit
    tail = tuple(sorted(
        (multiplicities[j], masks[j]) for j in range(2, 6)
    ))
    return masks[0], masks[1], tail


def _check_hasse_identity(profile, chart):
    equations = root_difference_equations(chart)
    x_value, y_value, z_value = 2, 3, 5
    w_value = -sp.Rational(
        chart[1] + chart[2] * x_value
        + chart[3] * y_value + chart[4] * z_value,
        chart[5],
    )
    roots = (0, 1, x_value, y_value, z_value, w_value)
    if len(set(roots)) != 6:
        return False
    if sum(m * r for m, r in zip(chart, roots)) != 0:
        return False

    t = sp.symbols("t")
    polynomial = sp.Poly(
        sp.prod(
            (t - root) ** multiplicity
            for root, multiplicity in zip(roots, chart)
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
            if sp.Rational(shifted.nth(order)) != sp.Rational(
                equations[j, symmetric_order].as_expr().subs(substitutions)
            ):
                return False
    return True


class Degree20FourPlusTwoSixRootTests(unittest.TestCase):
    def test_all_centroid_minimum_root_chart_counts(self):
        for profile in PROFILES:
            with self.subTest(profile=profile):
                charts = charted_profiles(profile)
                counts = tuple(
                    len(canonical_witness_assignments(tuple(chart)))
                    for chart in charts
                )
                self.assertEqual(counts, EXPECTED_COUNTS[profile])
                self.assertEqual(sum(counts), 1349)

    def test_equal_multiplicity_orbits_cover_every_labelled_assignment(self):
        raw = list(itertools.product(range(6), repeat=4))
        self.assertEqual(len(raw), 1296)
        for profile in PROFILES:
            for chart in charted_profiles(profile):
                chart = tuple(chart)
                representatives = canonical_witness_assignments(chart)
                keys = {_orbit_key(chart, assignment) for assignment in representatives}
                self.assertEqual(len(keys), len(representatives))
                self.assertTrue(all(_orbit_key(chart, assignment) in keys for assignment in raw))

    def test_root_difference_hasse_identity_for_both_profiles(self):
        for profile in PROFILES:
            chart = tuple(charted_profiles(profile)[0])
            with self.subTest(profile=profile, chart=chart):
                self.assertTrue(_check_hasse_identity(profile, chart))


if __name__ == "__main__":
    unittest.main(verbosity=2)
