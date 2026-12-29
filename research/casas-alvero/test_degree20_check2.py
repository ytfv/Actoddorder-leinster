"""Independent exact reproduction of Jandhyala's degree-20 Check 2.

This test rebuilds the 5-adic labels and 19-adic candidate sets directly
from the printed recurrences in §5.2.  It uses only the Python standard
library and integer arithmetic.  It checks the finite sieve table, not
the later local-lifting checks and not Theorem B as a whole.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
import unittest


EXPECTED = {
    10: (2268, 2268, 12, 7, 7, {10: 6, 11: 1}),
    9: (5427, 3159, 50, 14, 14, {9: 5, 10: 5, 11: 3, 12: 1}),
    8: (15471, 15471, 119, 72, 61,
        {8: 42, 9: 12, 10: 11, 11: 4, 12: 2, 14: 1}),
    7: (47319, 47319, 226, 153, 147,
        {7: 74, 8: 46, 9: 11, 10: 11, 11: 4, 12: 3, 13: 1, 14: 1}),
}


def labels_at_five(m):
    """Enumerate labels satisfying the triangular recursion and equation (8)."""
    indices = tuple(range(m, 19))
    labels = []
    for c0 in (0, 1):
        for values in product((0, 1, 4), repeat=len(indices)):
            y = dict(zip(indices, values))
            if y[10] == 0 or y[15] != 0:
                continue

            b = [0] * 21
            b[20], b[19] = 1, (-c0) % 5
            valid = True
            for k in range(18, m - 1, -1):
                total = sum(
                    comb(20 - k, j - k) * b[j] * pow(y[k], j - k, 5)
                    for j in range(k + 1, 21)
                )
                b[k] = (-total) % 5
                if (k == 10 and b[k] != 4) or (k == 15 and b[k] != 0):
                    valid = False
                    break
            if not valid:
                continue

            s = y[10]
            # In the exact equation the b_17 term carries one factor of s.
            lhs = 1 + 3 * b[16] + s * b[17] + b[18] - 3 * c0 * s
            lhs -= sum(
                (comb(20, i) // 5) * b[i] * pow(s, 10 - i, 5)
                for i in range(m, 10)
            )
            if lhs % 5 == 0:
                labels.append((c0, y))
    return labels


def sets_at_nineteen(m):
    """Enumerate J with the constant term of the centroid equation 0 mod 19."""
    indices = tuple(
        i for i in range(m, 19) if not (m == 10 and i == 15)
    )
    result = []
    for size in range(len(indices) + 1):
        for J in combinations(indices, size):
            b = [0] * 21
            b[20], b[19] = 1, -1
            for k in reversed(J):
                b[k] = -sum(
                    comb(20 - k, j - k) * b[j]
                    for j in range(k + 1, 21)
                )
            if sum(comb(20, i) * b[i] for i in range(m, 21)) % 361 == 0:
                r = next(i for i in range(m, 19) if b[i] % 19 != 0)
                result.append((J, r))
    return result


def compatible(J, labels):
    return any(all(y[i] == c0 for i in J) for c0, y in labels)


def reproduce(m):
    labels = labels_at_five(m)
    used = labels if m != 9 else [
        (c0, y) for c0, y in labels if y[9] != 0
    ]
    if m == 10:
        restricted_labels = labels
    else:
        restricted_labels = [
            (c0, y) for c0, y in labels
            if any(y[i] != 0 for i in range(m, 10))
        ]

    candidates = sets_at_nineteen(m)
    kept = [(J, r) for J, r in candidates if compatible(J, used)]
    restricted = [
        J for J, _ in candidates if compatible(J, restricted_labels)
    ]
    r_counts = dict(sorted(Counter(r for _, r in kept).items()))
    return (
        len(labels), len(used), len(candidates), len(kept),
        len(restricted), r_counts,
    )


class DegreeTwentyCheckTwoTests(unittest.TestCase):
    def test_all_published_counts_and_first_unit_indices(self):
        for m, expected in EXPECTED.items():
            with self.subTest(multiplicity=m):
                self.assertEqual(reproduce(m), expected)


if __name__ == "__main__":
    unittest.main()
