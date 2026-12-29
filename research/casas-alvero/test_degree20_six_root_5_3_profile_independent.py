"""Regression test for the independent degree-20 six-root Taylor audit."""
import unittest

from degree20_six_root_5_3_profile_independent import run_audit


class Degree20SixRoot533333IndependentTests(unittest.TestCase):
    def test_all_673_direct_taylor_witness_ideals_are_unit(self):
        results = run_audit()
        self.assertEqual(
            [result["orbit_representatives"] for result in results],
            [371, 151, 151],
        )
        self.assertEqual(
            [result["unit_ideals"] for result in results],
            [371, 151, 151],
        )
        self.assertTrue(all(result["survivors"] == () for result in results))


if __name__ == "__main__":
    unittest.main(verbosity=2)
