import unittest

from grid_reduction import (
    distinguished_centres,
    distinguished_grid_indices,
    first_change_positions,
    grid_coefficients,
    predicted_centre_count,
    restricted_growth_words,
)


class CasasAlveroGridReductionTests(unittest.TestCase):
    def test_degree_four_examples(self):
        self.assertEqual(first_change_positions(4, (1, 1, 2)), (1,))
        centres = list(distinguished_centres(4, (1, 1, 2)))
        self.assertEqual(len(centres), 1)
        self.assertEqual(centres[0][0], 2)
        self.assertEqual(centres[0][2], (3, 2))

        self.assertEqual(first_change_positions(4, (1, 2, 2)), ())
        self.assertEqual(list(distinguished_centres(4, (1, 2, 2))), [])

    def test_degree_five_disjoint_slices_and_counts(self):
        word = (1, 1, 2, 3)
        centres = list(distinguished_centres(5, word))
        self.assertEqual(first_change_positions(5, word), (1, 2))
        self.assertEqual(len(centres), 3)
        self.assertEqual(predicted_centre_count(5, word), 3)

        by_nu = {
            nu: [point for tag, _, point in centres if tag == nu]
            for nu in (2, 3)
        }
        self.assertEqual(len(by_nu[2]), 2)
        self.assertEqual(len(by_nu[3]), 1)
        self.assertEqual({point[-1] for point in by_nu[2]}, {2})
        self.assertEqual({point[-1] for point in by_nu[3]}, {1})

    def test_formula_for_every_restricted_growth_word_through_degree_eight(self):
        for n in range(4, 9):
            for word in restricted_growth_words(n):
                centres = list(distinguished_centres(n, word))
                self.assertEqual(len(centres), predicted_centre_count(n, word))
                self.assertEqual(len(centres), len({point for _, _, point in centres}))
                for _, indices, point in centres:
                    self.assertEqual(point, grid_coefficients(n, indices))
                    self.assertEqual(len(indices), n - 2)

    def test_cardinality_of_each_slice(self):
        from math import factorial

        for n in range(4, 9):
            q = n - 2
            for word in restricted_growth_words(n):
                all_centres = list(distinguished_grid_indices(n, word))
                for nu in {tag for tag, _ in all_centres}:
                    self.assertEqual(
                        sum(1 for tag, _ in all_centres if tag == nu),
                        factorial(q - nu + 1),
                    )

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            first_change_positions(5, (1, 2))
        with self.assertRaises(ValueError):
            first_change_positions(5, (2, 1, 2, 3))
        with self.assertRaises(ValueError):
            grid_coefficients(5, (0, 0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
