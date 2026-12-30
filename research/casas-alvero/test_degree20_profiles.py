import unittest

from degree20_profiles import (
    count_5_10_5_residue_partitions,
    has_5_10_5_residue_partition,
    multiplicity_profiles,
    p5_profile_counts_by_maximum,
    p5_residue_compatible_profiles,
    p5_residue_partition_counts,
    profile_counts_by_maximum,
)


class DegreeTwentyMultiplicityProfileTests(unittest.TestCase):
    def test_every_weak_profile_has_degree_twenty_and_four_roots(self):
        profiles = list(multiplicity_profiles())
        self.assertTrue(profiles)
        for profile in profiles:
            self.assertEqual(sum(profile), 20)
            self.assertGreaterEqual(len(profile), 4)
            self.assertLessEqual(max(profile), 6)
            self.assertGreaterEqual(max(profile), 2)
            self.assertEqual(tuple(sorted(profile, reverse=True)), profile)

    def test_exact_count_from_the_multiplicity_bound_alone(self):
        self.assertEqual(len(list(multiplicity_profiles())), 281)
        self.assertEqual(
            profile_counts_by_maximum(),
            {2: 10, 3: 33, 4: 64, 5: 84, 6: 90},
        )

    def test_five_root_theorem_gives_the_actual_necessary_profile_count(self):
        self.assertEqual(
            len(list(multiplicity_profiles(min_roots=5))),
            276,
        )
        self.assertEqual(
            profile_counts_by_maximum(min_roots=5),
            {2: 10, 3: 33, 4: 64, 5: 83, 6: 86},
        )

    def test_p5_residue_cluster_partition_reduces_276_to_236(self):
        profiles = p5_residue_compatible_profiles()
        self.assertEqual(len(profiles), 236)
        self.assertEqual(
            p5_profile_counts_by_maximum(),
            {2: 9, 3: 31, 4: 55, 5: 81, 6: 60},
        )
        self.assertEqual(len(set(profiles)), 236)
        for profile in profiles:
            self.assertEqual(sum(profile), 20)
            self.assertGreaterEqual(len(profile), 5)
            self.assertLessEqual(max(profile), 6)
            self.assertTrue(has_5_10_5_residue_partition(profile))

    def test_cluster_partition_is_a_disjoint_subset_sum_condition(self):
        self.assertTrue(has_5_10_5_residue_partition((6, 5, 5, 3, 1)))
        self.assertEqual(count_5_10_5_residue_partitions((6, 5, 5, 3, 1)), 1)
        self.assertFalse(has_5_10_5_residue_partition((6, 6, 6, 1, 1)))
        self.assertTrue(has_5_10_5_residue_partition((5, 5, 5, 5)))
        self.assertNotIn((5, 5, 5, 5), p5_residue_compatible_profiles())
        self.assertFalse(has_5_10_5_residue_partition((6, 5, 5, 3)))

    def test_unmarked_cluster_partition_count_and_unique_profiles(self):
        counts = p5_residue_partition_counts()
        self.assertEqual(len(counts), 236)
        self.assertEqual(sum(counts.values()), 19_050_219)
        self.assertEqual(sum(count == 1 for count in counts.values()), 10)
        self.assertEqual(
            {profile for profile, count in counts.items() if count == 1},
            {
                (6, 5, 5, 3, 1),
                (6, 5, 5, 2, 2),
                (6, 5, 5, 2, 1, 1),
                (6, 5, 5, 1, 1, 1, 1),
                (6, 5, 4, 3, 2),
                (5, 5, 4, 4, 2),
                (5, 5, 4, 3, 3),
                (5, 5, 4, 2, 2, 2),
                (5, 5, 3, 3, 3, 1),
                (5, 5, 2, 2, 2, 2, 2),
            },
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
