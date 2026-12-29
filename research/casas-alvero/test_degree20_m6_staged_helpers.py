"""Tests for support-variable bookkeeping in the m=6 staged search."""
import unittest

from degree20_m6_r6_staged_audit import newly_supported_variables


class StagedSearchBookkeepingTests(unittest.TestCase):
    def test_fixed_zero_variables_are_not_reintroduced(self) -> None:
        support = (8, 9, 11, 14, 17)
        assignment = {8: None, 9: None, 11: 4}
        self.assertEqual(newly_supported_variables(support, assignment), (14, 17))

    def test_fixed_nonzero_root_classes_are_not_reintroduced(self) -> None:
        support = (8, 9, 11, 14)
        assignment = {8: 0, 9: 7, 14: None}
        self.assertEqual(newly_supported_variables(support, assignment), (11,))

    def test_empty_new_support_is_empty(self) -> None:
        self.assertEqual(newly_supported_variables((8, 9), {8: None, 9: 3}), ())


if __name__ == "__main__":
    unittest.main(verbosity=2)
