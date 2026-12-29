"""Regression tests and a second independent Check 2 implementation.

The reference functions below are adapted from
jvvk/mathematics/casas-alvero-degree-twenty/verify/checks/claude-check-ref/labels_all.py
(tag casas-alvero-degree-twenty-v1). They use a different expression for the
5-adic label equation and combinations() for the 19^2 subset search.

Copyright (c) 2026 Vamshi Jandhyala (adapted reference implementation).
MIT License; see THIRD_PARTY_NOTICES.md.
"""
from itertools import combinations, product
from math import comb
import unittest

from degree20_multiplicity_sieve import (
    CONTROL_FIRST_UNIT,
    CONTROL_USED_LABELS,
    M6_REGRESSION,
    centroid_sets,
    five_adic_labels,
    sieve,
)


def archived_second_impl_labels(m):
    """Independent equation (8) implementation from the archived source."""
    n = 20
    m10 = comb(20, 10)
    multiplier = {
        i: ((comb(i, 10) - m10) * comb(20, i) // 5) % 5
        for i in range(7, 21)
        if i != 15
    }
    indices = list(range(m, 19))
    labels = []
    for c0 in (0, 1):
        for values in product((0, 1, 4), repeat=len(indices)):
            s = dict(zip(indices, values))
            if s[10] == 0 or s[15] != 0:
                continue
            b = {20: 1, 19: (-c0) % 5}
            valid = True
            for k in range(18, m - 1, -1):
                value = (
                    -sum(
                        comb(n - k, i - k) * b[i] * pow(s[k], i - k, 5)
                        for i in range(k + 1, n + 1)
                    )
                ) % 5
                if (k == 10 and value != 4) or (k == 15 and value != 0):
                    valid = False
                    break
                b[k] = value
            if not valid:
                continue
            s10 = s[10]
            inverse = pow(s10, 3, 5)
            equation = sum(
                multiplier[i] * b[i] * pow(s10, i - 10, 5)
                for i in range(10, 21)
                if i != 15
            )
            equation += sum(
                multiplier[i] * b[i] * pow(inverse, 10 - i, 5)
                for i in range(m, 10)
            )
            if equation % 5 == 0:
                labels.append((c0, tuple(values)))
    return set(labels)


def archived_second_impl_centroid_sets(m):
    """Independent combinations()-based exact 19^2 subset enumeration."""
    indices = [
        k for k in range(m, 19)
        if not (m == 10 and k == 15)
    ]
    result = []
    for size in range(len(indices) + 1):
        for subset in combinations(indices, size):
            b = {i: 0 for i in range(m, 21)}
            b[20] = 1
            b[19] = -1
            for j in sorted(subset, reverse=True):
                b[j] = -sum(
                    comb(20 - j, i - j) * b[i]
                    for i in range(j + 1, 21)
                )
            value = sum(comb(20, i) * b[i] for i in range(m, 21))
            if value % 361 == 0:
                first_unit = next(
                    (i for i in range(m, 19) if b[i] % 19), None
                )
                result.append((tuple(subset), first_unit))
    return set(result)


def archived_second_impl_kept(m, labels, centroid_subsets):
    """Apply the published label/J compatibility relation."""
    used = labels
    if m == 9:
        used = {
            (c0, values) for c0, values in labels
            if values[0] != 0
        }
    all_indices = list(range(m, 19))
    label_dicts = [
        (c0, dict(zip(all_indices, values))) for c0, values in used
    ]
    return {
        subset for subset, _first_unit in centroid_subsets
        if any(
            all(values[i] == c0 for i in subset)
            for c0, values in label_dicts
        )
    }


class DegreeTwentyMultiplicitySieveTests(unittest.TestCase):
    def test_multiplicity_six_extension(self):
        result = sieve(6)
        actual = (
            result["sets_mod_19_squared"],
            result["labels_mod_5"],
            result["kept_after_5_19_compatibility"],
        )
        self.assertEqual(actual, M6_REGRESSION)
        self.assertEqual(actual, (494, 137522, 347))

    def test_published_first_stage_counts_for_multiplicities_seven_to_ten(self):
        expected = {
            7: (226, 47319, 153),
            8: (119, 15471, 72),
            9: (50, 5427, 14),
            10: (12, 2268, 7),
        }
        for m, expected_counts in expected.items():
            with self.subTest(m=m):
                result = sieve(m)
                actual = (
                    result["sets_mod_19_squared"],
                    result["labels_mod_5"],
                    result["kept_after_5_19_compatibility"],
                )
                self.assertEqual(actual, expected_counts)
                self.assertEqual(
                    result["used_labels_mod_5"], CONTROL_USED_LABELS[m]
                )
                self.assertEqual(
                    result["kept_first_unit_index_counts"],
                    CONTROL_FIRST_UNIT[m],
                )

    def test_full_independent_reference_sets_for_multiplicities_nine_and_ten(self):
        for m in (9, 10):
            with self.subTest(m=m):
                result = sieve(m)
                ours_labels = {
                    (c0, tuple(value % 5 for value in label))
                    for c0, label in five_adic_labels(m)
                }
                reference_labels = archived_second_impl_labels(m)
                self.assertEqual(ours_labels, reference_labels)

                ours_centroid = {
                    (tuple(row["J"]), row["first_unit_index"])
                    for row in result["kept_sets"]
                }
                reference_centroid = archived_second_impl_centroid_sets(m)
                self.assertEqual(
                    {(tuple(J), r) for J, r in centroid_sets(m)},
                    reference_centroid,
                )
                reference_kept = archived_second_impl_kept(
                    m, reference_labels, reference_centroid
                )
                self.assertEqual(
                    {tuple(row["J"]) for row in result["kept_sets"]},
                    reference_kept,
                )

    def test_multiplicity_nine_uses_only_nonzero_order_nine_labels(self):
        result = sieve(9)
        self.assertEqual(result["labels_mod_5"], 5427)
        self.assertEqual(result["used_labels_mod_5"], 3159)
        self.assertEqual(result["kept_after_5_19_compatibility"], 14)

    def test_multiplicity_ten_omits_forced_zero_order_fifteen_from_centroid_sets(self):
        result = sieve(10)
        self.assertNotIn(15, result["K"])
        self.assertEqual(result["sets_mod_19_squared"], 12)
        self.assertEqual(result["kept_after_5_19_compatibility"], 7)


if __name__ == "__main__":
    unittest.main(verbosity=2)
