import unittest

from degree20_m6_r7_exceptional_quadratic import analyse


class DegreeTwentyM6R7ExceptionalQuadraticTests(unittest.TestCase):
    def test_unique_quadratic_case_and_label_filter(self):
        result = analyse()
        self.assertEqual(result["r7_patterns_in_two_prime_sieve"], 80)
        self.assertEqual(result["p5_label_patterns_before_cluster_filter"], 8)
        self.assertEqual(result["p5_label_patterns_after_cluster_filter"], 4)
        self.assertEqual(result["p5_label_patterns_excluded"], 4)
        self.assertEqual(
            result["surviving_witness_labels_15_to_18"],
            [[0, -1, 0, 0], [0, 0, 0, 0], [0, 0, 1, 1], [0, 1, 0, -1]],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
