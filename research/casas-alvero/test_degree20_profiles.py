import unittest

from degree20_profiles import (
    multiplicity_profiles,
    profile_counts_by_maximum,
)


class DegreeTwentyMultiplicityProfileTests(unittest.TestCase):
    def test_every_profile_has_degree_twenty_and_four_roots(self):
        profiles = list(multiplicity_profiles())
        self.assertTrue(profiles)
        for profile in profiles:
            self.assertEqual(sum(profile), 20)
            self.assertGreaterEqual(len(profile), 4)
            self.assertLessEqual(max(profile), 6)
            self.assertGreaterEqual(max(profile), 2)
            self.assertEqual(tuple(sorted(profile, reverse=True)), profile)

    def test_exact_count_from_the_multiplicity_bound(self):
        # Theorem B gives max multiplicity <= 6; order one forces a repeated root.
        # Degree 20 then forces at least ceil(20/6) = 4 distinct roots.
        self.assertEqual(len(list(multiplicity_profiles())), 281)
        self.assertEqual(
            profile_counts_by_maximum(),
            {2: 10, 3: 33, 4: 64, 5: 84, 6: 90},
        )

    def test_five_roots_is_a_stricter_and_unjustified_cut(self):
        # 276 is the count after imposing at least five distinct roots;
        # the multiplicity bound alone only forces four.
        self.assertEqual(
            len(list(multiplicity_profiles(min_roots=5))),
            276,
        )
        self.assertEqual(
            profile_counts_by_maximum(min_roots=5),
            {2: 10, 3: 33, 4: 64, 5: 83, 6: 86},
        )

    def test_invalid_parameters_are_rejected(self):
        with self.assertRaises(ValueError):
            list(multiplicity_profiles(degree=0))
        with self.assertRaises(ValueError):
            list(multiplicity_profiles(max_multiplicity=0))
        with self.assertRaises(ValueError):
            list(multiplicity_profiles(min_roots=0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
