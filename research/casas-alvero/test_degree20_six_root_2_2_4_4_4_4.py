import unittest

from degree20_six_root_2_2_4_4_4_4 import (
    EXPECTED_CHARTS,
    PROFILE,
    PRIME,
    run_audit,
)


class Degree20SixRoot224444Tests(unittest.TestCase):
    def test_profile_data(self):
        self.assertEqual(PROFILE, (2, 2, 4, 4, 4, 4))
        self.assertEqual(PRIME, 19)

    def test_complete_chart_census(self):
        result = run_audit()
        rows = tuple(
            (tuple(row["chart"]), row["systems"])
            for row in result["chart_counts"]
        )
        self.assertEqual(rows, EXPECTED_CHARTS)
        self.assertEqual(len(rows), 4)
        self.assertEqual(sum(count for _, count in rows), 1349)

    def test_fixed_prime_excludes_every_witness_assignment(self):
        result = run_audit()
        self.assertTrue(result["common_prime_certificate"])
        self.assertEqual(result["prime"], 19)
        self.assertEqual(result["systems_total"], 1349)
        self.assertEqual(result["systems_checked"], 1349)
        self.assertEqual(result["unit_ideals"], 1349)


if __name__ == "__main__":
    unittest.main(verbosity=2)
