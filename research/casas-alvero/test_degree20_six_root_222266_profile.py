"""Regression checks for the (2,2,2,2,6,6) six-root profile."""
import itertools
import unittest

import sympy as sp

from degree20_six_root_222266_profile import (
    EXPECTED_CHARTS,
    PRIME,
    RAW_ASSIGNMENTS,
    X,
    Y,
    Z,
    canonical_assignments,
    chart_configurations,
    group_actions,
    hasse_root_difference_equations,
    to_modular_polynomial,
)


class Degree20SixRoot222266Tests(unittest.TestCase):
    def test_all_centroid_and_minimum_valuation_charts_are_covered(self):
        charts = chart_configurations()
        expected = [(multiplicities, groups)
                    for multiplicities, groups, _count in EXPECTED_CHARTS]
        self.assertEqual(charts, expected)
        self.assertEqual(len(charts), 4)

    def test_stabilizer_orbits_cover_all_1296_labelled_witness_maps(self):
        for _multiplicities, groups, expected_count in EXPECTED_CHARTS:
            representatives = set(canonical_assignments(groups))
            self.assertEqual(len(representatives), expected_count)
            actions = group_actions(groups)
            for raw in RAW_ASSIGNMENTS:
                orbit_minimum = min(
                    tuple(action[witness] for witness in raw)
                    for action in actions
                )
                self.assertIn(orbit_minimum, representatives)

    def test_hasse_root_difference_identity_by_direct_expansion(self):
        multiplicities, _groups, _count = EXPECTED_CHARTS[0]
        roots, equations = hasse_root_difference_equations(multiplicities)
        t = sp.symbols("t")
        shifted_product = t ** multiplicities[0] * sp.prod(
            (roots[0] - roots[ell] + t) ** multiplicities[ell]
            for ell in range(1, 6)
        )
        shifted = sp.Poly(
            sp.expand(shifted_product),
            t,
            domain=sp.QQ.frac_field(X, Y, Z),
        )
        for order in (18, 17, 16, 15):
            coefficient = shifted.coeff_monomial(t**order)
            actual = to_modular_polynomial(coefficient)
            expected = equations[0, 20 - order]
            self.assertTrue(
                sp.Poly(actual - expected, X, Y, Z, modulus=PRIME).is_zero,
                msg=f"Hasse order {order}",
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
