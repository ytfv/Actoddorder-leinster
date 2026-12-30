"""Regression tests for the degree-20 p=5 labelled witness-profile expansion."""
from __future__ import annotations

import unittest

from degree20_p5_labelled_witness_profiles import analyse, profile_witness_counts
from degree20_p5_multiplicity_profiles import REDUCTIONS, compatible_profiles


class LabelledWitnessProfileTests(unittest.TestCase):
    def test_total_profiles_and_ordered_witness_assignments(self):
        totals = analyse()
        self.assertEqual(sum(x["profiles"] for x in totals.values()), 3724)
        self.assertEqual(sum(x["assignments"] for x in totals.values()), 690438)

    def test_order_five_and_fifteen_can_coincide_but_order_ten_is_distinct(self):
        for reduction in REDUCTIONS:
            profile = compatible_profiles(reduction)[0]
            result = profile_witness_counts(profile, reduction)
            self.assertEqual(
                result["distinct_2"] + result["distinct_3"],
                result["assignments"],
            )
            self.assertEqual(
                result["w5_eq_w15"],
                result["distinct_2"],
            )

    def test_centroid_witness_positions_are_correct(self):
        totals = analyse()
        self.assertEqual(totals["U1"]["centroid_witness_order_5"], 0)
        self.assertEqual(totals["U1"]["centroid_witness_order_10"], 35035)
        self.assertEqual(totals["U1"]["centroid_witness_order_15"], 0)
        self.assertEqual(totals["U2"]["centroid_witness_order_10"], 35035)
        self.assertEqual(totals["U3"]["centroid_witness_order_5"], 40880)
        self.assertEqual(totals["U3"]["centroid_witness_order_10"], 0)
        self.assertEqual(totals["U3"]["centroid_witness_order_15"], 40880)


if __name__ == "__main__":
    unittest.main()
