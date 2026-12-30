import unittest

from degree20_p17_p5_profile_sieve import (
    EXPECTED_P17_ALLOWED_MASSES,
    EXPECTED_SURVIVORS,
    LABEL_PARTITIONS,
    P17_ALLOWED_MASSES,
    census,
    missing_hasse_orders,
)


class Degree20P17P5ProfileSieveTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = census()

    def test_all_203_label_partitions_are_distinct(self):
        self.assertEqual(len(LABEL_PARTITIONS), 203)
        self.assertEqual(len(set(LABEL_PARTITIONS)), 203)

    def test_lucas_allowed_block_masses_are_exact(self):
        self.assertEqual(P17_ALLOWED_MASSES, EXPECTED_P17_ALLOWED_MASSES)

    def test_profile_census_counts(self):
        self.assertEqual(len(self.result["profiles"]), 19)
        self.assertEqual(len(self.result["p5_profiles"]), 13)
        self.assertEqual(len(self.result["model_rows"]), 15)

    def test_only_the_three_forced_p17_models_occur(self):
        profiles = self.result["model_profiles"]
        self.assertEqual(len(profiles["two_block_3_17"]), 9)
        self.assertEqual(len(profiles["three_block_1_2_17"]), 1)
        self.assertEqual(len(profiles["three_block_1_1_18"]), 5)

    def test_hasse_ca_model_audits(self):
        self.assertEqual(missing_hasse_orders("two_block_3_17"), ())
        self.assertEqual(missing_hasse_orders("three_block_1_2_17"), ())
        self.assertEqual(missing_hasse_orders("three_block_1_1_18"), (18,))

    def test_exact_seven_profile_output(self):
        self.assertEqual(self.result["survivors"], EXPECTED_SURVIVORS)


if __name__ == "__main__":
    unittest.main(verbosity=2)
