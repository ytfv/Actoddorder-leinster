import unittest

from degree20_six_root_2_2_4_4_4_4_grlex import (
    EXPECTED_CHARTS,
    EXPECTED_COUNTS,
    PROFILE,
    PRIME,
    canonical_witness_assignments,
    direct_hasse_identity_check,
    run_independent_audit,
    valuation_charts,
)


class Degree20SixRoot224444GrlexTests(unittest.TestCase):
    def test_profile_and_complete_chart_census(self):
        self.assertEqual(PROFILE, (2, 2, 4, 4, 4, 4))
        self.assertEqual(PRIME, 19)
        self.assertEqual(tuple(valuation_charts()), EXPECTED_CHARTS)
        self.assertEqual(
            tuple(len(canonical_witness_assignments(chart))
                  for chart in EXPECTED_CHARTS),
            EXPECTED_COUNTS,
        )

    def test_direct_hasse_taylor_identity_in_every_chart(self):
        self.assertTrue(direct_hasse_identity_check())

    def test_all_1349_ideals_are_unit_in_independent_grlex_audit(self):
        result = run_independent_audit()
        self.assertEqual(result["prime"], 19)
        self.assertEqual(result["monomial_order"], "grlex")
        self.assertEqual(result["systems_checked"], 1349)
        self.assertEqual(result["unit_ideals"], 1349)
        self.assertEqual(
            [row["unit_ideals"] for row in result["charts"]],
            list(EXPECTED_COUNTS),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
