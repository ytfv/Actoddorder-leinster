"""Tests for the independent standard-library F_19 audit of (10,2,2,2,2,2)."""

import unittest

from degree20_six_root_10_2_independent_buchberger import (
    CONFIGURATIONS,
    EXPECTED_ORBIT_COUNTS,
    _canonical_assignments,
    _check_direct_shift,
    _construct_equations,
    audit_all_configurations,
)


class IndependentTenTwoRootProfileAudit(unittest.TestCase):
    def test_orbit_counts(self):
        for (_, stabilizer), expected in zip(CONFIGURATIONS, EXPECTED_ORBIT_COUNTS):
            self.assertEqual(len(_canonical_assignments(stabilizer)), expected)

    def test_root_difference_equations_match_direct_taylor_expansion(self):
        for multiplicities, _ in CONFIGURATIONS:
            equations = _construct_equations(multiplicities)
            _check_direct_shift(multiplicities, equations)

    def test_all_673_bezout_certificates(self):
        result = audit_all_configurations()
        self.assertEqual(result["prime"], 19)
        self.assertEqual(result["total_certificates"], 673)
        self.assertEqual(
            [chart["verified_bezout_identities"] for chart in result["charts"]],
            [371, 151, 151],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
