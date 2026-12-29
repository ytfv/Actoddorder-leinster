"""Tests for the witness-case-dependent fixed-prime descent."""

import unittest

from degree20_six_root_assignmentwise_prime import audit_assignmentwise_profile, verify_assignment_orbit_coverage
from degree20_six_root_profile_sweep import six_root_partitions


class AssignmentWisePrimeTests(unittest.TestCase):
    def test_10_2_profile_case_group_counts_and_coverage(self):
        result = verify_assignment_orbit_coverage((2, 2, 2, 2, 2, 10))
        self.assertEqual(result["assignment_orbits"], 203)
        self.assertEqual(result["chart_witness_systems"], 673)
        self.assertEqual(result["coverage"], "complete and disjoint")

    def test_6_6_profile_case_group_counts_and_coverage(self):
        result = verify_assignment_orbit_coverage((2, 2, 2, 2, 6, 6))
        self.assertEqual(result["assignment_orbits"], 362)
        self.assertEqual(result["chart_witness_systems"], 1349)

    def test_5_3_profile_case_group_counts_and_coverage(self):
        result = verify_assignment_orbit_coverage((3, 3, 3, 3, 3, 5))
        self.assertEqual(result["assignment_orbits"], 203)
        self.assertEqual(result["chart_witness_systems"], 673)

    def test_order15_witness_at_multiplicity15_is_removed(self):
        result = verify_assignment_orbit_coverage((1, 1, 1, 1, 1, 15))
        self.assertEqual(result["chart_witness_systems"], 522)

    def test_complete_disjoint_grouping_for_all_90_profiles(self):
        profiles = six_root_partitions()
        self.assertEqual(len(profiles), 90)
        results = [verify_assignment_orbit_coverage(profile) for profile in profiles]
        self.assertEqual(
            sum(item["chart_witness_systems"] for item in results),
            745427,
        )
        self.assertTrue(all(item["coverage"] == "complete and disjoint" for item in results))

    def test_positive_control_10_2_at_one_prime_per_case(self):
        result = audit_assignmentwise_profile((2, 2, 2, 2, 2, 10), primes=(19,))
        self.assertEqual(result["centroid_witness_cases"], 203)
        self.assertEqual(result["cases_certified"], 203)
        self.assertEqual(result["cases_unresolved"], 0)
        self.assertEqual(result["chart_witness_systems"], 673)
        self.assertEqual(result["cases_per_common_prime"], {"19": 203})

    def test_positive_control_6_6_at_one_prime_per_case(self):
        result = audit_assignmentwise_profile((2, 2, 2, 2, 6, 6), primes=(19,))
        self.assertEqual(result["centroid_witness_cases"], 362)
        self.assertEqual(result["cases_certified"], 362)
        self.assertEqual(result["cases_unresolved"], 0)
        self.assertEqual(result["chart_witness_systems"], 1349)
        self.assertEqual(result["cases_per_common_prime"], {"19": 362})


if __name__ == "__main__":
    unittest.main(verbosity=2)
