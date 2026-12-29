import unittest

from grid_reduction import (
    distinguished_centres,
    predicted_centre_count,
    restricted_growth_words,
)
from local_grid_fibres import coefficient_grid
from reduced_grid_fibres import run_reduced_degree


class ReducedGridFibreTests(unittest.TestCase):
    def test_every_reduced_centre_is_in_the_full_grid(self):
        full_grid = set(coefficient_grid(5))
        for word in restricted_growth_words(5):
            centres = list(distinguished_centres(5, word))
            self.assertEqual(len(centres), predicted_centre_count(5, word))
            points = [coefficients for _, _, coefficients in centres]
            self.assertEqual(len(points), len(set(points)))
            self.assertTrue(set(points).issubset(full_grid))

    def test_degree_five_reduced_scan_is_exhaustive_for_the_reduced_grid(self):
        result = run_reduced_degree(5)
        self.assertEqual(result["symmetry_representatives"], 15)
        self.assertEqual(result["premise_c1_zero_dimensional"], 15)
        self.assertEqual(result["premise_c1_total"], 15)
        self.assertEqual(result["reduced_grid_zero_dimensional"], 27)
        self.assertEqual(result["reduced_grid_total"], 27)
        self.assertEqual(result["reduced_grid_inconclusive"], [])

    def test_reduction_reduces_the_number_of_specialisations(self):
        words = list(restricted_growth_words(5))
        full_total = len(words) * len(coefficient_grid(5))
        reduced_total = sum(
            predicted_centre_count(5, word) for word in words
        )
        self.assertEqual(full_total, 90)
        self.assertEqual(reduced_total, 27)
        self.assertEqual(full_total - reduced_total, 63)


if __name__ == "__main__":
    unittest.main(verbosity=2)
