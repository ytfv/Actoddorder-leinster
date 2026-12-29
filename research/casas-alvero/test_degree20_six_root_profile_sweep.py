import unittest

from degree20_six_root_profile15 import (
    canonical_witness_assignments,
    valid_witness_assignments,
)
from degree20_six_root_profile_sweep import (
    chart_system_counts,
    charted_profiles,
    enumeration_summary,
    six_root_partitions,
)


class Degree20SixRootProfileSweepTests(unittest.TestCase):
    def test_all_ninety_unordered_profiles_are_enumerated(self):
        profiles = six_root_partitions()
        self.assertEqual(len(profiles), 90)
        self.assertTrue(all(len(profile) == 6 for profile in profiles))
        self.assertTrue(all(sum(profile) == 20 for profile in profiles))
        self.assertTrue(all(tuple(sorted(profile)) == profile for profile in profiles))

    def test_profile_fifteen_matches_existing_three_charts(self):
        profile = (1, 1, 1, 1, 1, 15)
        rows = chart_system_counts(profile)
        self.assertEqual(
            [tuple(row["chart"]) for row in rows],
            [
                (1, 1, 1, 1, 1, 15),
                (1, 15, 1, 1, 1, 1),
                (15, 1, 1, 1, 1, 1),
            ],
        )
        self.assertEqual(
            [row["canonical_assignments"] for row in rows],
            [371, 151, 151],
        )
        self.assertEqual(
            [row["valid_assignments"] for row in rows],
            [294, 114, 114],
        )

    def test_next_profile_has_seven_distinct_charts(self):
        self.assertEqual(
            len(charted_profiles((1, 1, 1, 1, 2, 14))),
            7,
        )

    def test_profile14_chart_assignment_counts(self):
        chart_one = (1, 1, 1, 1, 2, 14)
        chart_two = (1, 2, 1, 1, 1, 14)
        chart_three = (1, 14, 1, 1, 1, 2)
        chart_four = (2, 1, 1, 1, 1, 14)
        chart_five = (2, 14, 1, 1, 1, 1)
        self.assertEqual(len(canonical_witness_assignments(chart_one)), 776)
        self.assertEqual(len(valid_witness_assignments(chart_one)), 776)
        self.assertEqual(len(canonical_witness_assignments(chart_five)), 151)
        self.assertEqual(len(valid_witness_assignments(chart_five)), 151)
        for chart in (chart_two, chart_three, chart_four):
            self.assertEqual(len(canonical_witness_assignments(chart)), 371)
            self.assertEqual(len(valid_witness_assignments(chart)), 371)

    def test_full_frontier_count_is_exact(self):
        summary = enumeration_summary()
        self.assertEqual(summary["unordered_profiles"], 90)
        self.assertEqual(summary["charted_profiles"], 1038)
        self.assertEqual(summary["canonical_witness_systems"], 745578)
        self.assertEqual(summary["valid_witness_systems"], 745427)
        self.assertEqual(summary["excluded_order15_at_multiplicity15"], 151)


if __name__ == "__main__":
    unittest.main(verbosity=2)
