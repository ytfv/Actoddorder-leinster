import unittest

from degree20_seven_S1_C0_mask14_fourth_order_audit import (
    B,
    R_ZERO,
    rpow,
    rscale,
    verify_fourth_order_obstruction,
)


class S1C0Mask14FourthOrderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # The exact recurrence jets are expensive to rebuild. Compute the
        # two exhaustive witness cases once and share them across assertions.
        cls.zero_case, cls.shared_case = verify_fourth_order_obstruction()

    def test_fourth_order_centroid_coefficients_are_nonzero_units(self):
        self.assertEqual(self.zero_case["centroid_pi4"], rpow(B, 4))
        self.assertEqual(
            self.shared_case["centroid_pi4"], rscale(rpow(B, 4), 12)
        )
        self.assertNotEqual(self.zero_case["centroid_pi4"], R_ZERO)
        self.assertNotEqual(self.shared_case["centroid_pi4"], R_ZERO)

    def test_two_possible_f_witness_values_are_both_excluded(self):
        self.assertEqual(self.zero_case["eps_f"], 0)
        self.assertEqual(self.shared_case["eps_f"], 1)
        self.assertEqual(self.zero_case["eta2"], rscale(rpow(B, 4), 7))
        self.assertEqual(self.shared_case["eta2"], rscale(rpow(B, 4), 5))

    def test_successive_root_lifts(self):
        for case in (self.zero_case, self.shared_case):
            self.assertEqual(case["unit_root_residual"], [R_ZERO, R_ZERO])
            self.assertEqual(
                case["small_root_residual"], [R_ZERO, R_ZERO, R_ZERO]
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
