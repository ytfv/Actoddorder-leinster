"""Tests for support-variable bookkeeping and the exceptional m=6 quadratics."""
import unittest

from degree20_m6_r6_staged_audit import (
    J5,
    J6,
    newly_supported_variables,
    special_high_support,
    zero_sum_coefficient_subsets,
)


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


class ExceptionalQuadraticClassificationTests(unittest.TestCase):
    def test_exact_zero_sum_coefficient_subsets(self) -> None:
        self.assertEqual(
            zero_sum_coefficient_subsets((3, 8, 15, 11, 10)),
            [(1, 3)],
        )
        self.assertEqual(
            zero_sum_coefficient_subsets((3, 8, 15, 13, 3, 14)),
            [(0, 3, 4), (0, 1, 3, 5), (1, 3, 4, 5)],
        )

    def test_support_five_returns_the_two_actual_quadratic_families(self) -> None:
        label = {k: 0 for k in range(6, 19)}
        self.assertEqual(
            special_high_support(J5, label),
            [
                {8: None, 11: None, 14: None, 17: None},
                {9: None, 11: None, 17: None, 8: 0, 14: 0},
            ],
        )

    def test_support_six_returns_only_the_two_actual_families(self) -> None:
        label = {k: 0 for k in range(6, 19)}
        self.assertEqual(
            special_high_support(J6, label),
            [
                {8: None, 11: None, 14: None, 17: None},
                {9: None, 11: None, 8: 0, 14: 0, 17: 0, 18: 0},
            ],
        )

    def test_spurious_support_six_patterns_are_rejected(self) -> None:
        label = {k: 0 for k in range(6, 19)}
        label.update({8: 1, 9: 1, 11: 0, 14: 0, 17: 1, 18: 1})
        self.assertEqual(special_high_support(J6, label), [])

        label = {k: 0 for k in range(6, 19)}
        label.update({8: 1, 9: 1, 11: 0, 14: 1, 17: 1, 18: -1})
        self.assertEqual(special_high_support(J6, label), [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
