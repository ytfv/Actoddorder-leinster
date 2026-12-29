import unittest

from degree20_six_root_common_prime import (
    audit_partition_at_prime,
    validate_prime,
    validate_profile,
)
from degree20_six_root_profile_sweep import charted_profiles
from degree20_six_root_profile15 import valid_witness_assignments


class Degree20SixRootCommonPrimeTests(unittest.TestCase):
    def test_prime_bound_matches_the_automatic_multiplicity_bound(self):
        validate_prime(17)
        validate_prime(19)
        with self.assertRaises(ValueError):
            validate_prime(13)
        with self.assertRaises(ValueError):
            validate_prime(20)

    def test_profile_validation_is_exact(self):
        validate_profile((1, 1, 1, 1, 2, 14))
        with self.assertRaises(ValueError):
            validate_profile((1, 1, 1, 1, 3, 13, 1))
        with self.assertRaises(ValueError):
            validate_profile((1, 1, 1, 1, 3, 14))

    def test_known_10_2_profile_has_three_complete_charts(self):
        profile = (2, 2, 2, 2, 2, 10)
        charts = charted_profiles(profile)
        self.assertEqual(len(charts), 3)
        self.assertEqual(
            sum(len(valid_witness_assignments(chart)) for chart in charts),
            673,
        )

    def test_fixed_prime_19_reproduces_the_10_2_profile_exclusion(self):
        # Positive control: PR #98 records the same 673 systems over F_19.
        # This test verifies the new profile-wide runner tests every chart
        # at p=19, rather than choosing p separately for each assignment.
        result = audit_partition_at_prime((2, 2, 2, 2, 2, 10), 19)
        self.assertTrue(result["common_prime_certificate"], result)
        self.assertEqual(result["systems_total"], 673)
        self.assertEqual(result["systems_checked"], 673)
        self.assertEqual(result["unit_ideals"], 673)

    def test_fixed_prime_19_reproduces_the_5_3_profile_exclusion(self):
        # Independent positive control: PR #111 excludes (5,3,3,3,3,3)
        # with the same 19-adic valuation fixed across all three charts.
        # Recheck it through the generic profile-wide runner so that this
        # code path is tested beyond the (10,2,2,2,2,2) example.
        profile = (3, 3, 3, 3, 3, 5)
        charts = charted_profiles(profile)
        self.assertEqual(len(charts), 3)
        result = audit_partition_at_prime(profile, 19)
        self.assertTrue(result["common_prime_certificate"], result)
        self.assertEqual(result["systems_total"], 673)
        self.assertEqual(result["systems_checked"], 673)
        self.assertEqual(result["unit_ideals"], 673)


if __name__ == "__main__":
    unittest.main(verbosity=2)
