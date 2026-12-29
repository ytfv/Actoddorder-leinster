import unittest

from degree20_m6_r7_exceptional_quadratic import analyse


class DegreeTwentyM6R7ExceptionalQuadraticTests(unittest.TestCase):
    def test_unique_quadratic_case_without_false_higher_scale_inference(self):
        result = analyse()
        self.assertEqual(result["r7_patterns_in_two_prime_sieve"], 80)
        self.assertEqual(result["p5_label_patterns"], 8)
        self.assertEqual(result["p5_label_patterns_excluded"], 0)
        self.assertEqual(
            result["first_scale_conclusion"],
            "the order-17 witness has zero first-scale residue",
        )
        self.assertIn("not higher-scale implications", result["warning"])
        self.assertEqual(
            result["p5_witness_labels_15_to_18"],
            [
                [0, -1, 0, 0],
                [0, -1, 1, 1],
                [0, 0, 0, 0],
                [0, 0, 1, 1],
                [0, 1, -1, -1],
                [0, 1, -1, 0],
                [0, 1, -1, 1],
                [0, 1, 0, -1],
            ],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
