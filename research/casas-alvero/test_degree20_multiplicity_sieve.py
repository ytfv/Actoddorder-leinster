import unittest

from degree20_multiplicity_sieve import M6_REGRESSION, sieve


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

    def test_published_control_cases(self):
        for m, expected in {7: (226, 47319, 153), 8: (119, 15471, 72)}.items():
            result = sieve(m)
            actual = (
                result["sets_mod_19_squared"],
                result["labels_mod_5"],
                result["kept_after_5_19_compatibility"],
            )
            self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
