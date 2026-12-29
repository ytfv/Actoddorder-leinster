import unittest

from degree20_seven_S1_discriminant import (
    verify_discriminant_criterion,
    verify_lambda_normalization,
    verify_residue_degree_obstruction,
    verify_scaled_residual_factorization,
)


class S1ResidualDiscriminantTests(unittest.TestCase):
    def test_first_order_data_force_lambda_one(self):
        self.assertEqual(verify_lambda_normalization(), 1)

    def test_exact_repeated_root_locus_and_double_multiplicity(self):
        result = verify_discriminant_criterion()
        self.assertEqual(result["z_to_16"], 10)
        self.assertEqual(result["C_to_16"], 15)
        self.assertEqual(result["z_as_multiple_of_C"], 12)
        self.assertEqual(result["second_derivative_factor"], 6)

    def test_scaled_residual_factorization(self):
        result = verify_scaled_residual_factorization()
        self.assertEqual(result["quadratic_factor_degree"], 2)
        self.assertEqual(result["quintic_factor_degree"], 5)
        self.assertEqual(result["residual_splitting_degree_multiple"], 10)

    def test_exceptional_residue_degree_is_divisible_by_forty(self):
        result = verify_residue_degree_obstruction()
        self.assertEqual(result["root_multiplicative_order"], 288)
        self.assertEqual(result["order_of_19_mod_288"], 8)
        self.assertEqual(result["nonsquare_euler_power"], 18)
        self.assertEqual(result["exceptional_residue_degree_multiple"], 40)


if __name__ == "__main__":
    unittest.main(verbosity=2)
