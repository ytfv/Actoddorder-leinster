import unittest

from degree20_multiplicity_profiles import (
    four_root_profiles,
    multiplicity_partitions,
    profile_counts,
)


class DegreeTwentyProfileTests(unittest.TestCase):
    def test_exact_profile_count(self):
        profiles = multiplicity_partitions()
        self.assertEqual(len(profiles), 282)
        self.assertTrue(all(sum(p) == 20 and max(p) <= 6 for p in profiles))
        self.assertEqual(len(set(profiles)), len(profiles))

    def test_four_root_profiles(self):
        self.assertEqual(
            four_root_profiles(),
            [
                (6, 6, 6, 2),
                (6, 6, 5, 3),
                (6, 6, 4, 4),
                (6, 5, 5, 4),
                (5, 5, 5, 5),
            ],
        )

    def test_root_count_range(self):
        counts = profile_counts()
        self.assertEqual(sum(counts.values()), 282)
        self.assertEqual(min(counts), 4)
        self.assertEqual(max(counts), 20)


if __name__ == "__main__":
    unittest.main(verbosity=2)
