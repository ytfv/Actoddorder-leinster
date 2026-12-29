import unittest

from degree20_seven_S1_root_cluster_bridge import (
    P,
    coefficient_b19_mod_19,
    hasse_value_divided_by_19,
    reconstruct_coefficients,
)


class S1RootClusterBridgeAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.coefficients = reconstruct_coefficients()

    def test_h2_linear_part_and_zero_constant(self):
        self.assertEqual(
            hasse_value_divided_by_19(self.coefficients, 2),
            (0, 10, 0, 17, 9, 18, 0),
        )

    def test_h3_constant_is_a_unit(self):
        h3 = hasse_value_divided_by_19(self.coefficients, 3)
        self.assertEqual(h3[0], 1)

    def test_order_one_coefficient_reduces_to_minus_one(self):
        b19 = coefficient_b19_mod_19(self.coefficients)
        self.assertEqual(b19, (P - 1, 0, 0, 0, 0, 0, 0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
