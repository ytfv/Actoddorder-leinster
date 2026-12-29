import unittest

from degree20_four_root_exclusion import (
    CERTIFICATE_PRIME,
    canonical_ordered_profiles,
    certificate_rows,
)
from degree20_multiplicity_profiles import four_root_profiles


class DegreeTwentyFourRootExclusionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = certificate_rows()

    def test_all_four_root_profiles_are_covered(self):
        profiles = four_root_profiles()
        self.assertEqual(len(profiles), 5)
        self.assertEqual(len(canonical_ordered_profiles()), 22)
        self.assertTrue(
            all(
                tuple(sorted(case, reverse=True)) in profiles
                and case[2] <= case[3]
                for case in canonical_ordered_profiles()
            )
        )

    def test_modular_coprimality_certificates(self):
        rows = self.rows
        self.assertEqual(len(rows), 22)
        self.assertEqual(CERTIFICATE_PRIME, 19)
        self.assertTrue(all(row["gcd_degree_mod_19"] == 0 for row in rows))
        self.assertTrue(all(row["leading_P2_mod_19"] != 0 for row in rows))
        self.assertTrue(all(row["leading_P3_mod_19"] != 0 for row in rows))
        self.assertTrue(all(row["resultant_mod_19"] != 0 for row in rows))

    def test_degree_pairs(self):
        rows = self.rows
        pairs = {(row["degree_P2"], row["degree_P3"]) for row in rows}
        self.assertEqual(pairs, {(8, 10), (8, 12)})


if __name__ == "__main__":
    unittest.main(verbosity=2)
