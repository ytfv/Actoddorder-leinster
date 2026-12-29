"""Regression tests for the degree-20 six-root profile (15,1,1,1,1,1)."""
import unittest

from degree20_six_root_profile15 import (
    canonical_witness_assignments,
    ordered_multiplicity_tuples,
    run_audit,
)


class SixRootProfile15Tests(unittest.TestCase):
    def test_complete_normalization_counts(self) -> None:
        self.assertEqual(
            ordered_multiplicity_tuples(),
            [
                (1, 1, 1, 1, 1, 15),
                (1, 15, 1, 1, 1, 1),
                (15, 1, 1, 1, 1, 1),
            ],
        )
        self.assertEqual(len(canonical_witness_assignments()), 260)

    def test_all_nondegenerate_witness_ideals_are_unit(self) -> None:
        result = run_audit()
        self.assertEqual(result["checked_unit_ideals_over_QQ"], 649)
        self.assertEqual(result["non_unit_ideals"], 0)
        self.assertEqual(result["degenerate_order_15_witnesses_skipped"], 131)
        self.assertEqual(result["checked_by_tuple"], [217, 216, 216])


if __name__ == "__main__":
    unittest.main()
