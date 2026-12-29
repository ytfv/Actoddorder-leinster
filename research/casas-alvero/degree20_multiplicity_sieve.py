#!/usr/bin/env python3
"""Necessary-condition sieve for a degree-20 CA counterexample with a root of multiplicity m.

This reproduces the m=7,8,9,10 first-stage sieve in Jandhyala's December
2026 degree-twenty preprint, and extends the same exact enumeration to m=6.
It combines:
  (1) the centroid equation at 19 modulo 19^2, with witnesses 1 on J
      and 0 off J;
  (2) the complete 5-adic label conditions from the reduction
      x^10 (x-1)^5 (x+1)^5.

It is only a necessary-condition sieve. A surviving J is not a counterexample,
and an empty sieve would require auditing the hypotheses and arithmetic before
being promoted to a proof.

Usage:
    python3 degree20_multiplicity_sieve.py --m 6
    python3 degree20_multiplicity_sieve.py --m 9 --check-control
    python3 degree20_multiplicity_sieve.py --m 6 --json m6_survivors.json
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from math import comb


def coefficients_from_witnesses(
    m: int, witnesses: dict[int, int], b19: int, modulus: int | None
) -> list[int]:
    """Compute b_m,...,b_18 by the exact downward recursion."""
    b = [0] * 21
    b[19] = b19
    b[20] = 1
    for k in range(18, m - 1, -1):
        value = -sum(
            comb(20 - k, i - k) * b[i] * witnesses[k] ** (i - k)
            for i in range(k + 1, 21)
        )
        b[k] = value if modulus is None else value % modulus
    return b


def centroid_indices(m: int) -> list[int]:
    """Witness indices allowed in J; y_15 is forced to zero when m=10."""
    K = list(range(m, 19))
    if m == 10:
        K.remove(15)
    return K


def centroid_sets(m: int) -> list[tuple[tuple[int, ...], int | None]]:
    """J subsets for which f(1)/19 has constant term 0 modulo 19."""
    K = centroid_indices(m)
    all_indices = list(range(m, 19))
    out = []
    for mask in range(1 << len(K)):
        J = tuple(K[pos] for pos in range(len(K)) if (mask >> pos) & 1)
        # For m=10, index 15 is absent from J because y_15=b_15=0
        # exactly; it remains explicitly zero in the recurrence.
        witnesses = {k: int(k in J) for k in all_indices}
        b = coefficients_from_witnesses(m, witnesses, -1, None)
        if sum(comb(20, i) * b[i] for i in range(m, 21)) % (19**2):
            continue
        first_unit = next((i for i in all_indices if b[i] % 19), None)
        out.append((J, first_unit))
    return out


def five_adic_labels(m: int) -> list[tuple[int, tuple[int, ...]]]:
    """Enumerate all labels allowed by the mod-5 reduction and label equation."""
    K = list(range(m, 19))
    coeffs_div_5 = {i: comb(20, i) // 5 for i in range(m, 10)}
    labels = []
    # Values are represented by 0, 1, -1 in Z; calculations are modulo 5.
    for c0 in (0, 1):
        for label in itertools.product((0, 1, -1), repeat=len(K)):
            s = dict(zip(K, label))
            if s[10] == 0 or s[15] != 0:
                continue
            # For m=9, the valuation argument in the source forces y_9
            # to have nonzero residue. We retain all 5-adic labels in the
            # reported total and apply this restriction only to "used" labels.
            b = coefficients_from_witnesses(m, s, -c0, 5)
            if b[10] != 4 or b[15] != 0:
                continue
            equation = (
                1
                + 3 * b[16]
                + s[10] * b[17]
                + b[18]
                - 3 * c0 * s[10]
                - sum(
                    coeffs_div_5[i] * b[i] * s[10] ** (10 - i)
                    for i in range(m, 10)
                )
            ) % 5
            if equation == 0:
                labels.append((c0, tuple(label)))
    return labels


def sieve(m: int) -> dict:
    if m not in (6, 7, 8, 9, 10):
        raise ValueError("this audited implementation supports m=6,...,10")
    K = centroid_indices(m)
    all_indices = list(range(m, 19))
    sets = centroid_sets(m)
    labels = five_adic_labels(m)
    used_labels = [
        (c0, label) for c0, label in labels
        if not (m == 9 and label[0] == 0)
    ]

    # A label is compatible with J exactly when s_i = c_0 for every i in J.
    # Compress each label to a bitmask, avoiding a quadratic scan over labels x J.
    compatible_masks = set()
    for c0, label in used_labels:
        mask = 0
        for pos, k in enumerate(all_indices):
            if k in K and label[pos] == c0:
                mask |= 1 << K.index(k)
        compatible_masks.add(mask)

    kept = []
    for J, r in sets:
        jmask = sum(1 << K.index(k) for k in J)
        if any((cmask & jmask) == jmask for cmask in compatible_masks):
            kept.append((J, r))

    all_r = Counter(r for _, r in kept)
    first_r = Counter(r for J, r in kept if J and r == min(J))
    return {
        "m": m,
        "K": K,
        "sets_mod_19_squared": len(sets),
        "labels_mod_5": len(labels),
        "used_labels_mod_5": len(used_labels),
        "kept_after_5_19_compatibility": len(kept),
        "kept_first_unit_index_counts": dict(sorted(all_r.items(), key=lambda kv: (-1 if kv[0] is None else kv[0]))),
        "kept_with_first_unit_equal_min_J_counts": dict(sorted(first_r.items())),
        "kept_sets": [{"J": list(J), "first_unit_index": r} for J, r in kept],
    }


# Source-reported first-stage Check 2 counts from Jandhyala's preprint.
# For m=9 the 5,427 raw labels include 2,268? No: 3,159 are used after
# the forced s_9 != 0 restriction. For m=10 the index 15 is omitted from J.
CONTROL = {
    7: (226, 47319, 153),
    8: (119, 15471, 72),
    9: (50, 5427, 14),
    10: (12, 2268, 7),
}
CONTROL_USED_LABELS = {7: 47319, 8: 15471, 9: 3159, 10: 2268}
CONTROL_FIRST_UNIT = {
    7: {7: 74, 8: 46, 9: 13, 10: 11, 11: 4, 12: 3, 13: 1, 14: 1},
    8: {8: 42, 9: 12, 10: 11, 11: 4, 12: 2, 14: 1},
    9: {9: 5, 10: 5, 11: 3, 12: 1},
    10: {10: 6, 11: 1},
}

# New m=6 regression count from the same exact sieve. Independently
# reimplemented and checked by matching both source-reported control counts.
M6_REGRESSION = (494, 137522, 347)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--m", type=int, default=6)
    parser.add_argument("--check-control", action="store_true")
    parser.add_argument("--json", help="optional path to write the complete surviving-set list")
    args = parser.parse_args()

    result = sieve(args.m)
    triple = (
        result["sets_mod_19_squared"],
        result["labels_mod_5"],
        result["kept_after_5_19_compatibility"],
    )
    print(json.dumps({k: v for k, v in result.items() if k != "kept_sets"}, indent=2))
    if args.m in CONTROL:
        assert triple == CONTROL[args.m], (triple, CONTROL[args.m])
        if args.m in CONTROL_USED_LABELS:
            assert result["used_labels_mod_5"] == CONTROL_USED_LABELS[args.m]
            assert result["kept_first_unit_index_counts"] == CONTROL_FIRST_UNIT[args.m]
        print("source-reported control counts and first-unit distribution: PASS")
    if args.check_control:
        for m, expected in CONTROL.items():
            got = sieve(m)
            actual = (
                got["sets_mod_19_squared"],
                got["labels_mod_5"],
                got["kept_after_5_19_compatibility"],
            )
            assert actual == expected, (m, actual, expected)
        print("m=7,8,9,10 regression controls: PASS")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")
        print("wrote", args.json)


if __name__ == "__main__":
    main()
