import unittest

from degree20_seven_S1_nonzero_residue_global_audit import (
    check_centroid_gcd,
    check_parameter_factor,
    check_quadratic_gcd,
    check_q2_centre_choices,
    verify,
)


class S1NonzeroResidueGlobalAuditTests(unittest.TestCase):
    def test_universal_centroid_fibre(self):
        self.assertEqual(check_centroid_gcd(), (15, 289))

    def test_parameter_factor_and_exceptional_value(self):
        self.assertEqual(check_parameter_factor(), 17)

    def test_second_order_resultant_gcd(self):
        self.assertEqual(check_quadratic_gcd(), (17, 34))

    def test_exact_centre_cases_in_exceptional_q_two_branch(self):
        self.assertEqual(check_q2_centre_choices(), 2)

    def test_complete_audit(self):
        self.assertEqual(
            verify(),
            {
                "centroid_gcd_degrees": (15, 289),
                "parameter_factor_degree": 17,
                "q2_centre_gcds": 2,
                "quadratic_gcd_degrees": (17, 34),
                "all_gcds_are_one": True,
            },
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
