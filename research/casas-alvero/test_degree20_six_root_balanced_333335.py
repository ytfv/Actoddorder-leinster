import unittest

from degree20_six_root_balanced_333335 import (
    audit_profile,
    canonical_witness_assignments,
    charted_profiles,
    direct_hasse_identity_check,
)


class Degree20SixRootBalanced333335Tests(unittest.TestCase):
    def test_complete_chart_census(self):
        charts = charted_profiles()
        self.assertEqual(
            charts,
            [
                (3, 3, 3, 3, 3, 5),
                (3, 5, 3, 3, 3, 3),
                (5, 3, 3, 3, 3, 3),
            ],
        )
        self.assertEqual(
            [len(canonical_witness_assignments(chart)) for chart in charts],
            [371, 151, 151],
        )

    def test_direct_hasse_identity(self):
        self.assertTrue(direct_hasse_identity_check())

    def test_all_673_systems_are_unit_ideals_at_one_prime(self):
        result = audit_profile()
        self.assertEqual(result["prime"], 19)
        self.assertEqual(result["systems_checked"], 673)
        self.assertEqual(result["unit_ideals"], 673)
        self.assertEqual(
            [row["unit_ideals"] for row in result["charts"]],
            [371, 151, 151],
        )
        self.assertEqual(result["monomial_order"], "grlex")


if __name__ == "__main__":
    unittest.main(verbosity=2)
