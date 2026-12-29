import unittest

from degree20_multiplicity_sieve import (
    CONTROL_FIRST_UNIT,
    CONTROL_USED_LABELS,
    M6_REGRESSION,
    sieve,
)


class DegreeTwentyMultiplicitySieveTests(unittest.TestCase):
    def test_multiplicity_six_extension(self):
        result = sieve(6)
        actual = (
            result["sets_mod_19_squared"],
            result["labels_mod_5"],
            result["kept_after_5_19_compatibility"],
        )
        self.assertEqual(actual, M6_REGRESSION)
        self.assertEqual(actual, (494, 137522, 347))

    def test_published_first_stage_counts_for_multiplicities_seven_to_ten(self):
        expected = {
            7: (226, 47319, 153),
            8: (119, 15471, 72),
            9: (50, 5427, 14),
            10: (12, 2268, 7),
        }
        for m, expected_counts in expected.items():
            with self.subTest(m=m):
                result = sieve(m)
                actual = (
                    result["sets_mod_19_squared"],
                    result["labels_mod_5"],
                    result["kept_after_5_19_compatibility"],
                )
                self.assertEqual(actual, expected_counts)
                self.assertEqual(
                    result["used_labels_mod_5"], CONTROL_USED_LABELS[m]
                )
                self.assertEqual(
                    result["kept_first_unit_index_counts"],
                    CONTROL_FIRST_UNIT[m],
                )

    def test_multiplicity_nine_uses_only_nonzero_order_nine_labels(self):
        result = sieve(9)
        self.assertEqual(result["labels_mod_5"], 5427)
        self.assertEqual(result["used_labels_mod_5"], 3159)
        self.assertEqual(result["kept_after_5_19_compatibility"], 14)

    def test_multiplicity_ten_omits_forced_zero_order_fifteen_from_centroid_sets(self):
        result = sieve(10)
        self.assertNotIn(15, result["K"])
        self.assertEqual(result["sets_mod_19_squared"], 12)
        self.assertEqual(result["kept_after_5_19_compatibility"], 7)


if __name__ == "__main__":
    unittest.main(verbosity=2)
