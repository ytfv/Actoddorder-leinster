import unittest

from degree20_six_root_4_4_3_3_3_3_grlex import (
    PROFILE,
    canonical_witness_assignments,
    direct_hasse_identity_check,
    run_independent_audit,
    valuation_charts,
)


class Degree20SixRoot443333GrlexAuditTests(unittest.TestCase):
    def test_chart_and_orbit_counts(self):
        charts = valuation_charts()
        self.assertEqual(len(charts), 4)
        self.assertEqual(
            [len(canonical_witness_assignments(chart)) for chart in charts],
            [456, 371, 371, 151],
        )
        self.assertEqual(sorted(PROFILE), [3, 3, 3, 3, 4, 4])

    def test_direct_taylor_hasse_identity(self):
        self.assertTrue(direct_hasse_identity_check())

    def test_independent_grlex_audit_of_all_1349_systems(self):
        result = run_independent_audit()
        self.assertEqual(result["prime"], 19)
        self.assertEqual(result["monomial_order"], "grlex")
        self.assertEqual(result["systems_checked"], 1349)
        self.assertEqual(result["unit_ideals"], 1349)
        self.assertEqual(
            [row["unit_ideals"] for row in result["charts"]],
            [456, 371, 371, 151],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
