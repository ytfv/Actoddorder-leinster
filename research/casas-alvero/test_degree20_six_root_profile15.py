"""Regression tests for the degree-20 six-root profile exclusions."""
import unittest

from degree20_six_root_profile15 import (
    PROFILES,
    canonical_witness_assignments,
    ordered_multiplicity_tuples,
    run_audit,
)


class SixRootProfileTests(unittest.TestCase):
    def test_complete_normalization_counts(self) -> None:
        self.assertEqual(len(canonical_witness_assignments()), 260)
        self.assertEqual(
            [len(ordered_multiplicity_tuples(profile)) for profile in PROFILES],
            [3, 7, 7, 8, 7],
        )

    def test_all_nondegenerate_witness_ideals_are_unit(self) -> None:
        result = run_audit()
        self.assertEqual(result["checked_unit_ideals_over_QQ"], 8189)
        self.assertEqual(result["non_unit_ideals"], 0)
        self.assertEqual(result["degenerate_order_15_witnesses_skipped"], 131)
        self.assertEqual(
            [item["checked_unit_ideals_over_QQ"] for item in result["profiles"]],
            [649, 1820, 1820, 2080, 1820],
        )


if __name__ == "__main__":
    unittest.main()
