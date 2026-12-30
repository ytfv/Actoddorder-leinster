"""Regression tests for the p=17 cubic reduction / p=5 profile intersection."""
from __future__ import annotations

import unittest

from degree20_p5_p17_Mge4_filter import analyse, has_mass_two, profile_data
from degree20_p5_multiplicity_profiles import REDUCTIONS, compatible_profiles


class P5P17IntersectionTests(unittest.TestCase):
    def test_mass_two_is_exactly_double_or_two_simple_roots(self):
        self.assertTrue(has_mass_two([2, 4, 5]))
        self.assertTrue(has_mass_two([1, 1, 4]))
        self.assertFalse(has_mass_two([1, 3, 4]))
        self.assertFalse(has_mass_two([3, 4, 5]))

    def test_multiplicity_profiles_have_expected_p17_intersection(self):
        totals = analyse()
        self.assertEqual(
            sum(row["profiles"] for row in totals.values()), 3724
        )
        self.assertEqual(
            sum(row["m_ge_4"] for row in totals.values()), 2864
        )
        self.assertEqual(
            sum(row["excluded"] for row in totals.values()), 35
        )
        self.assertEqual(
            sum(row["m_le_3"] for row in totals.values()), 860
        )

    def test_centroid_is_removed_before_the_mass_two_test(self):
        reduction = REDUCTIONS[0]
        profile = compatible_profiles(reduction)[0]
        all_roots, non_centroid, max_m = profile_data(profile)
        self.assertEqual(sum(all_roots), 20)
        self.assertEqual(sum(non_centroid), 19)
        self.assertEqual(len(all_roots), len(non_centroid) + 1)
        self.assertEqual(max_m, max(all_roots))


if __name__ == "__main__":
    unittest.main()
