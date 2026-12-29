"""Tests for the exact degree-20 two-nonzero-witness-root reduction."""
from __future__ import annotations

import unittest

from support_five_to_seven_two_root_sweep import (
    SUPPORTED_SIZES,
    certify_scenario,
    check_direct_hasse_and_root_identities,
    support_sets,
    two_root_scenario_masks,
)


class ScenarioCensusTests(unittest.TestCase):
    def test_support_censuses(self):
        self.assertEqual(
            [sum(1 for _ in support_sets(size)) for size in SUPPORTED_SIZES],
            [2380, 6188, 12376],
        )

    def test_two_root_scenario_counts(self):
        self.assertEqual(
            [len(two_root_scenario_masks(size)) for size in SUPPORTED_SIZES],
            [15, 31, 63],
        )
        for size in SUPPORTED_SIZES:
            masks = two_root_scenario_masks(size)
            self.assertTrue(all(mask % 2 == 0 and mask != 0 for mask in masks))
            self.assertEqual(len(set(masks)), len(masks))


class TriangularRecurrenceTests(unittest.TestCase):
    def test_direct_hasse_identity_in_all_three_support_sizes(self):
        examples = (
            ((2, 3, 4, 5, 19), 2, 2),
            ((2, 4, 7, 12, 15, 19), 10, 3),
            ((2, 5, 8, 11, 14, 17, 19), 30, 2),
        )
        for gaps, mask, ratio in examples:
            with self.subTest(gaps=gaps, mask=mask):
                self.assertTrue(
                    check_direct_hasse_and_root_identities(gaps, mask, ratio)
                )

    def test_sample_supports_have_unit_gcd_for_every_two_root_scenario(self):
        examples = (
            (5, (2, 3, 4, 5, 19)),
            (6, (2, 4, 7, 12, 15, 19)),
            (7, (2, 5, 8, 11, 14, 17, 19)),
        )
        for support_size, gaps in examples:
            self.assertEqual(len(gaps), support_size)
            for mask in two_root_scenario_masks(support_size):
                with self.subTest(gaps=gaps, mask=mask):
                    g1, g2, gcd = certify_scenario(gaps, mask)
                    self.assertNotEqual(g1, [0])
                    self.assertNotEqual(g2, [0])
                    self.assertEqual(gcd.degree(), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
