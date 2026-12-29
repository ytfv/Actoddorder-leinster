"""Regression tests for the degree-20 profile (6,6,2,2,2,2)."""
from __future__ import annotations

import unittest

from degree20_six_root_662222 import (
    CHARTS,
    EXPECTED_ORBIT_COUNTS,
    ORDERS,
    RAW_ASSIGNMENTS,
    canonical_assignments,
    direct_taylor_coefficient,
    equations_for_assignment,
    hasse_witness_equation,
    root_positions,
    stabilizer_actions,
)


class SixRoot662222Tests(unittest.TestCase):
    def test_four_charts_and_all_symmetry_orbits_cover_raw_assignments(self):
        self.assertEqual(
            [len(canonical_assignments(chart)) for chart in CHARTS],
            list(EXPECTED_ORBIT_COUNTS),
        )
        self.assertEqual(len(RAW_ASSIGNMENTS), 6**4)
        for chart in CHARTS:
            reps = set(canonical_assignments(chart))
            actions = stabilizer_actions(chart)
            for assignment in RAW_ASSIGNMENTS:
                canonical = min(
                    tuple(action[label] for label in assignment)
                    for action in actions
                )
                self.assertIn(canonical, reps)

    def test_centroid_elimination_is_exact_modulo_19(self):
        for chart in CHARTS:
            roots = root_positions(chart, 19)
            centroid = sum(
                (multiplicity * root
                 for multiplicity, root in zip(chart, roots)),
                roots[0],
            )
            self.assertEqual(centroid.as_expr(), 0)
            self.assertEqual(chart[5], 2)

    def test_root_difference_formula_matches_direct_taylor_shift(self):
        # 4 charts x 6 possible witness roots x 4 high Hasse orders.
        for chart in CHARTS:
            for witness_root in range(6):
                for order in ORDERS:
                    with self.subTest(
                        chart=chart, witness_root=witness_root, order=order
                    ):
                        encoded = hasse_witness_equation(
                            chart, witness_root, order, 19
                        )
                        direct = direct_taylor_coefficient(
                            chart, witness_root, order, 19
                        )
                        self.assertEqual(encoded, direct)

    def test_selected_systems_are_unit_ideals(self):
        samples = (
            (CHARTS[0], (0, 1, 2, 3)),
            (CHARTS[1], (1, 2, 3, 4)),
            (CHARTS[2], (2, 3, 4, 5)),
            (CHARTS[3], (0, 2, 4, 5)),
        )
        import sympy as sp
        from degree20_six_root_662222 import is_unit_ideal
        for chart, assignment in samples:
            with self.subTest(chart=chart, assignment=assignment):
                equations = equations_for_assignment(chart, assignment, 19)
                is_unit, _ = is_unit_ideal(equations, 19, "f5b")
                self.assertTrue(is_unit)


if __name__ == "__main__":
    unittest.main(verbosity=2)
