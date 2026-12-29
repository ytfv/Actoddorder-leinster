"""Regression tests for the independent m=6 linear-form audit."""
import unittest

from degree20_m6_independent_linear_audit import run_audit


class IndependentMultiplicitySixLinearAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.result = run_audit()

    def test_two_prime_frontier_counts(self) -> None:
        self.assertEqual(self.result["centroid_sets_mod_19_squared"], 494)
        self.assertEqual(self.result["five_adic_labels_mod_5"], 137522)
        self.assertEqual(self.result["sets_after_two_prime_compatibility"], 347)
        self.assertEqual(self.result["r6_minJ6_charts"], 182)

    def test_all_182_linear_forms_match_full_sparse_expansion(self) -> None:
        self.assertEqual(
            self.result["charts_with_linear_support_size"],
            {1: 11, 2: 50, 3: 80, 4: 33, 5: 8},
        )
        self.assertEqual(self.result["compatible_label_chart_pairs"], 85656)
        self.assertEqual(self.result["pairs_passing_linear_obstruction"], 9349)
        self.assertEqual(self.result["charts_passing_linear_obstruction"], 107)
        self.assertEqual(self.result["charts_eliminated_by_linear_obstruction"], 75)


if __name__ == "__main__":
    unittest.main(verbosity=2)
