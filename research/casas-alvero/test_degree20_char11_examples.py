import unittest

from degree20_char11_examples import EXAMPLES, verify_example


class DegreeTwentyCharacteristicElevenExamples(unittest.TestCase):
    def test_all_three_are_nonmonomial_casas_alvero_polynomials(self):
        self.assertEqual(
            set(EXAMPLES),
            {"T_3_5_16_19", "T_3_13_16_19", "T_3_14_16_19"},
        )
        for label, example in EXAMPLES.items():
            with self.subTest(label=label):
                result = verify_example(example)
                self.assertTrue(result["nonmonomial"])
                self.assertTrue(result["all_19_gcds_nonconstant"])
                self.assertEqual(len(result["gcd_degrees"]), 19)
                self.assertTrue(all(d >= 1 for d in result["gcd_degrees"]))

    def test_the_lost_order_ten_derivative_is_identically_zero(self):
        for label, example in EXAMPLES.items():
            with self.subTest(label=label):
                result = verify_example(example)
                self.assertTrue(result["H10_is_zero"])

    def test_active_witnesses_are_exact(self):
        for label, example in EXAMPLES.items():
            with self.subTest(label=label):
                result = verify_example(example)
                for check in result["active_checks"]:
                    self.assertEqual(check["f_at_witness"], 0)
                    self.assertEqual(check["hasse_at_witness"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
