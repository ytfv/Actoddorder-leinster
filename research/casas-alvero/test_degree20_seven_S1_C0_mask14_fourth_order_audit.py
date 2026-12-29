import unittest

from degree20_seven_S1_C0_mask14_fourth_order_audit import (
    B,
    R_ZERO,
    rpow,
    rscale,
    verify_fourth_order_obstruction,
)


class S1C0Mask14FourthOrderTests(unittest.TestCase):
    def test_fourth_order_centroid_coefficients_are_nonzero_units(self):
        zero_case, shared_case = verify_fourth_order_obstruction()
        self.assertEqual(zero_case["centroid_pi4"], rpow(B, 4))
        self.assertEqual(shared_case["centroid_pi4"], rscale(rpow(B, 4), 12))
        self.assertNotEqual(zero_case["centroid_pi4"], R_ZERO)
        self.assertNotEqual(shared_case["centroid_pi4"], R_ZERO)

    def test_two_possible_f_witness_values_are_both_excluded(self):
        zero_case, shared_case = verify_fourth_order_obstruction()
        self.assertEqual(zero_case["eps_f"], 0)
        self.assertEqual(shared_case["eps_f"], 1)
        self.assertEqual(zero_case["eta2"], rscale(rpow(B, 4), 7))
        self.assertEqual(shared_case["eta2"], rscale(rpow(B, 4), 5))

    def test_successive_root_lifts(self):
        zero_case, shared_case = verify_fourth_order_obstruction()
        for case in (zero_case, shared_case):
            self.assertEqual(case["unit_root_residual"], [R_ZERO, R_ZERO])
            self.assertEqual(case["small_root_residual"], [R_ZERO, R_ZERO, R_ZERO])


if __name__ == "__main__":
    unittest.main(verbosity=2)
