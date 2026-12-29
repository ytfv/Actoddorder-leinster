"""Regression tests for the exact three-witness-root support certificate."""
from __future__ import annotations

import unittest

from support_2_3_4_5_19_three_root import (
    GAPS,
    exact_resultant_pair,
    three_root_assignments,
    verify_hasse_and_root_equations,
)


class ThreeRootAssignmentTests(unittest.TestCase):
    def test_gap_support_and_active_orders(self):
        self.assertEqual(GAPS, (2, 3, 4, 5, 19))
        self.assertEqual(tuple(20 - gap for gap in GAPS), (18, 17, 16, 15, 1))

    def test_complete_surjective_assignment_census(self):
        assignments = three_root_assignments()
        self.assertEqual(len(assignments), 50)
        self.assertTrue(all(a[0] == 0 for a in assignments))
        self.assertTrue(all(1 in a and 2 in a for a in assignments))

    def test_direct_hasse_and_root_equations(self):
        for assignment in (
            (0, 0, 0, 1, 2),
            (0, 1, 2, 0, 0),
            (0, 2, 1, 2, 1),
        ):
            with self.subTest(assignment=assignment):
                self.assertTrue(verify_hasse_and_root_equations(assignment))

    def test_representative_exact_resultant_gcds(self):
        for assignment in (
            (0, 0, 0, 1, 2),
            (0, 1, 2, 0, 0),
            (0, 2, 1, 2, 1),
        ):
            with self.subTest(assignment=assignment):
                r_y, r_z, common = exact_resultant_pair(assignment)
                self.assertFalse(r_y.is_zero)
                self.assertFalse(r_z.is_zero)
                self.assertEqual(common.degree(), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
