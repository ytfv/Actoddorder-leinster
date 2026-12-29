#!/usr/bin/env python3
"""Exact finite-field sieve for a hypothetical degree-20 CA polynomial.

This independently reconstructs the p=5 label sieve and p=19 centroid
sieve used in the December 2026 multiplicity argument, then extends them
to a root of exact multiplicity six. It also applies the p=17 companion
centroid equation to the surviving sets containing both 17 and 18.

Only Python's standard library is required. This is a necessary-condition
sieve, not a proof that multiplicity six is impossible.
"""

from itertools import product
from math import comb
import json
import sys


def binomial_tables():
    return (
        {(k, i): comb(20 - k, i - k) % 5
         for k in range(20) for i in range(k + 1, 21)},
        {(k, i): comb(20 - k, i - k) % 19
         for k in range(20) for i in range(k + 1, 21)},
    )


def p5_p19_sieve(m):
    """Return the p=5 labels and p=19 centroid-compatible sets."""
    if not 6 <= m <= 10:
        raise ValueError("this script handles multiplicities 6 through 10")

    label_indices = [k for k in range(m, 19) if k != 15]
    j_indices = list(range(m, 19)) if m < 10 else label_indices[:]
    other_indices = [k for k in label_indices if k != 10]
    bin5, bin19 = binomial_tables()

    masks_used = set()
    masks_low = set()
    labels_total = 0
    labels_used_count = 0
    labels_low_count = 0

    # At p=5, the centroid has residue c0 in {0,1};
    # all other witnesses have residues in {0,1,-1}.
    for c0 in (0, 1):
        for values in product((0, 1, 4), repeat=len(other_indices)):
            s = dict(zip(other_indices, values))
            for s10 in (1, 4):
                s[10] = s10

                b = [0] * 21
                b[20] = 1
                b[19] = (-c0) % 5

                for k in range(18, m - 1, -1):
                    if k == 15:
                        b[k] = 0
                        continue
                    y = s[k]
                    if y == 0:
                        b[k] = 0
                    elif y == 1:
                        b[k] = (
                            -sum(bin5[k, i] * b[i]
                                 for i in range(k + 1, 21))
                        ) % 5
                    else:  # y = -1 mod 5
                        b[k] = (
                            -sum(
                                bin5[k, i] * b[i]
                                * (-1 if (i - k) % 2 else 1)
                                for i in range(k + 1, 21)
                            )
                        ) % 5

                # The mod-5 factorisation forces b_10 = -1.
                if b[10] != 4:
                    continue

                # The label equation at the witness of order 10.
                label_eq = (
                    1 + 3 * b[16] + s10 * b[17] + b[18]
                    - 3 * c0 * s10
                ) % 5
                for i in range(m, 10):
                    label_eq -= (
                        (comb(20, i) // 5) * b[i]
                        * pow(s10, 10 - i, 5)
                    )
                if label_eq % 5:
                    continue

                labels_total += 1
                compatible_mask = 0
                for j, k in enumerate(j_indices):
                    residue = 0 if k == 15 else s[k]
                    if residue == c0:
                        compatible_mask |= 1 << j

                # For m=9 the paper's used-label convention requires s_9 != 0.
                used = (m != 9 or s[9] != 0)
                if used:
                    labels_used_count += 1
                    masks_used.add(compatible_mask)

                # The Newton-polygon argument requires s_m,...,s_9
                # not all zero when m<10.
                low = (m == 10 or any(s[k] != 0 for k in range(m, 10)))
                if low:
                    labels_low_count += 1
                    masks_low.add(compatible_mask)

    # At p=19, set y_k=1 for k in J and y_k=0 for free witnesses.
    # The centroid is y_19=1, so b_19=-1.
    centroid_sets = []
    kept_used = []
    kept_low = []
    dist_used = {}
    dist_low = {}

    for mask in range(1 << len(j_indices)):
        J = {
            j_indices[j] for j in range(len(j_indices))
            if (mask >> j) & 1
        }
        b = [0] * 21
        b[20] = 1
        b[19] = 18

        for k in range(18, m - 1, -1):
            y = 1 if k in J else 0
            if y == 0:
                b[k] = 0
            else:
                b[k] = (
                    -sum(bin19[k, i] * b[i]
                         for i in range(k + 1, 21))
                ) % 19

        E0 = (
            -1 + sum((comb(20, i) // 19) * b[i]
                     for i in range(m, 19))
        ) % 19
        if E0:
            continue

        J_sorted = sorted(J)
        centroid_sets.append(J_sorted)
        r = next((i for i in range(m, 19) if b[i] != 0), None)
        if r is None:
            raise AssertionError("the first unit index r must exist")

        if any((label_mask & mask) == mask for label_mask in masks_used):
            kept_used.append((J_sorted, r))
            dist_used[r] = dist_used.get(r, 0) + 1

        if any((label_mask & mask) == mask for label_mask in masks_low):
            kept_low.append((J_sorted, r))
            dist_low[r] = dist_low.get(r, 0) + 1

    return {
        "multiplicity": m,
        "p5_labels": labels_total,
        "p5_labels_used": labels_used_count,
        "p5_labels_low_nonzero": labels_low_count,
        "p19_centroid_sets": len(centroid_sets),
        "compatible_before_low_restriction": len(kept_used),
        "compatible_after_low_restriction": len(kept_low),
        "distribution_before": dict(sorted(dist_used.items())),
        "distribution_after": dict(sorted(dist_low.items())),
        "centroid_sets": centroid_sets,
        "compatible_sets_before": [J for J, _ in kept_used],
        "compatible_sets_after": [J for J, _ in kept_low],
    }


def p17_companion_filter_m6(candidate_sets):
    """Filter J containing 17,18 using (f(1)-N_17(1))/17 = 0."""
    m = 6
    J_indices = list(range(m, 19))
    free_indices = [k for k in J_indices if k not in (17, 18)]
    bin17 = {
        (k, i): comb(20 - k, i - k) % 17
        for k in range(20) for i in range(k + 1, 21)
    }

    # C_i = (binom(20,i)-binom(3,i-17))/17.
    C = {}
    for i in range(m, 21):
        second = comb(3, i - 17) if 17 <= i <= 20 else 0
        numerator = comb(20, i) - second
        if numerator % 17:
            raise AssertionError(f"nonintegral companion coefficient at i={i}")
        C[i] = numerator // 17

    # When 17,18 are in J, the p=17 reductions give
    # b_19=-1, b_18=1, b_17=-1 and f_bar = X^17(X-1)^3.
    # Thus every witness reduces to 0 or 1, with s_17=s_18=1.
    allowed_masks = set()
    assignments_passing = 0

    for values in product((0, 1), repeat=len(free_indices)):
        s = dict(zip(free_indices, values))
        s[17] = 1
        s[18] = 1

        b = [0] * 21
        b[20] = 1
        b[19] = 16
        for k in range(18, m - 1, -1):
            y = s[k]
            if y == 0:
                b[k] = 0
            else:
                b[k] = (
                    -sum(bin17[k, i] * b[i]
                         for i in range(k + 1, 21))
                ) % 17

        E17 = sum(C[i] * b[i] for i in range(m, 21)) % 17
        if E17:
            continue

        assignments_passing += 1
        mask = 0
        for j, k in enumerate(J_indices):
            if s[k] == 1:
                mask |= 1 << j
        allowed_masks.add(mask)

    tested = []
    eliminated = []
    survivors = []
    for J in candidate_sets:
        if 17 not in J or 18 not in J:
            survivors.append(J)
            continue
        mask = sum(1 << J_indices.index(k) for k in J)
        if any((allowed & mask) == mask for allowed in allowed_masks):
            tested.append(J)
            survivors.append(J)
        else:
            eliminated.append(J)

    return {
        "p17_binary_assignments_satisfying_companion": assignments_passing,
        "p17_distinct_compatibility_masks": len(allowed_masks),
        "p17_allowed_masks": sorted(allowed_masks),
        "candidate_sets_with_17_and_18": len(tested) + len(eliminated),
        "eliminated_by_p17_companion": eliminated,
        "survivors_after_p17": survivors,
    }


def run_m6():
    sieve = p5_p19_sieve(6)
    p17 = p17_companion_filter_m6(sieve["compatible_sets_after_low_restriction"])
    result = {
        "degree": 20,
        "root_multiplicity": 6,
        "p5_p19": {
            key: value for key, value in sieve.items()
            if key not in ("centroid_sets", "compatible_sets_before",
                           "compatible_sets_after")
        },
        "p17": {
            key: value for key, value in p17.items()
            if key != "survivors_after_p17"
        },
        "surviving_centroid_sets_after_p17": p17["survivors_after_p17"],
    }
    result["p17"]["survivors_count"] = len(p17["survivors_after_p17"])
    result["p17"]["survivors_by_first_unit_index"] = {}
    for J in p17["survivors_after_p17"]:
        # The first-unit index is recomputed from the p=19 coefficient recursion.
        b = [0] * 21
        b[20] = 1
        b[19] = 18
        for k in range(18, 5, -1):
            y = 1 if k in J else 0
            b[k] = 0 if y == 0 else (
                -sum((comb(20-k, i-k) % 19) * b[i]
                     for i in range(k+1, 21))
            ) % 19
        r = next(i for i in range(6, 19) if b[i] != 0)
        dist = result["p17"]["survivors_by_first_unit_index"]
        dist[r] = dist.get(r, 0) + 1
    result["p17"]["survivors_by_first_unit_index"] = dict(
        sorted(result["p17"]["survivors_by_first_unit_index"].items())
    )

    # Regression checks for the new m=6 computation.
    assert result["p5_p19"]["p5_labels"] == 137522
    assert result["p5_p19"]["p5_labels_low_nonzero"] == 135254
    assert result["p5_p19"]["p19_centroid_sets"] == 494
    assert result["p5_p19"]["compatible_before_low_restriction"] == 347
    assert result["p5_p19"]["compatible_after_low_restriction"] == 340
    assert result["p17"]["p17_binary_assignments_satisfying_companion"] == 129
    assert result["p17"]["candidate_sets_with_17_and_18"] == 82
    assert len(result["p17"]["eliminated_by_p17_companion"]) == 11
    assert result["p17"]["survivors_count"] == 329
    return result


def validate_published_sieves():
    expected = {
        10: (2268, 2268, 12, 7, {10: 6, 11: 1}),
        9:  (5427, 3159, 50, 14, {9: 5, 10: 5, 11: 3, 12: 1}),
        8:  (15471, 15471, 119, 72,
             {8: 42, 9: 12, 10: 11, 11: 4, 12: 2, 14: 1}),
        7:  (47319, 47319, 226, 153,
             {7: 74, 8: 46, 9: 13, 10: 11, 11: 4, 12: 3, 13: 1, 14: 1}),
    }
    for m, target in expected.items():
        got = p5_p19_sieve(m)
        actual = (
            got["p5_labels"],
            got["p5_labels_used"],
            got["p19_centroid_sets"],
            got["compatible_before_low_restriction"],
            got["distribution_before"],
        )
        if actual != target:
            raise AssertionError(f"published m={m} cross-check failed: {actual} != {target}")
    print("PASS: reproduced the published multiplicity-7, 8, 9, 10 sieve tables")


if __name__ == "__main__":
    if "--validate-published" in sys.argv:
        validate_published_sieves()
    output = run_m6()
    if "--write-json" in sys.argv:
        with open("m6_sieve_results.json", "w", encoding="utf-8") as handle:
            json.dump(output, handle, indent=2, sort_keys=True)
            handle.write("\n")
    print(json.dumps(output, indent=2, sort_keys=True))
