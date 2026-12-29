#!/usr/bin/env python3
"""Lowest-form/type obstruction for the m=6, r=6 cases.

The p=19 Newton polygon gives the 13th roots of unity as the nonzero
scaled labels. The first homogeneous part of the centroid equation is
linear. Since Phi_13 is irreducible over F_19, a relation involving at
most six roots can only cancel by grouping equal labels whose coefficient
sum is zero. We use this to bound the number of roots in the selected
recycling set and apply the degree-20 type >= 3 theorem.
"""

from itertools import combinations
from math import comb
import json
import sys

from sieve_m6 import run_m6


def first_unit_index(J, m=6):
    B = {i: 0 for i in range(m, 21)}
    B[20] = 1
    B[19] = 18
    for k in range(18, m - 1, -1):
        if k in J:
            B[k] = (
                -sum(comb(20 - k, i - k) * B[i]
                     for i in range(k + 1, 21))
            ) % 19
    return next(i for i in range(m, 19) if B[i] % 19)


def first_linear_form(J, m=6):
    """Compute the degree-one homogeneous part of E modulo 19."""
    A = {i: (comb(20, i) // 19) % 19 for i in range(m, 19)}
    B = {20: 1, 19: 18}
    L = {20: {}, 19: {}}

    for k in range(18, m - 1, -1):
        if k in J:
            B[k] = (
                -sum(comb(20 - k, i - k) * B[i]
                     for i in range(k + 1, 21))
            ) % 19
            coeffs = {}
            for i in range(k + 1, 21):
                c = comb(20 - k, i - k) % 19
                for variable, value in L[i].items():
                    coeffs[variable] = (
                        coeffs.get(variable, 0) - c * value
                    ) % 19
            L[k] = {v: c for v, c in coeffs.items() if c}
        else:
            B[k] = 0
            coefficient = (-(20 - k) * B[k + 1]) % 19
            L[k] = {k: coefficient} if coefficient else {}

    P = {}
    for i in range(m, 19):
        for variable, value in L[i].items():
            P[variable] = (P.get(variable, 0) + A[i] * value) % 19
    return {k: c for k, c in P.items() if c}


def max_disjoint_zero_sum_groups(coefficients):
    """Maximum number of disjoint nonempty subsets summing to 0 mod 19."""
    values = list(coefficients.values())
    n = len(values)
    zero_sum_masks = []
    for mask in range(1, 1 << n):
        total = sum(values[i] for i in range(n) if (mask >> i) & 1) % 19
        if total == 0:
            zero_sum_masks.append(mask)

    memo = {0: 0}

    def search(remaining):
        if remaining in memo:
            return memo[remaining]
        best = 0
        for mask in zero_sum_masks:
            if mask & remaining == mask:
                best = max(best, 1 + search(remaining ^ mask))
        memo[remaining] = best
        return best

    return search((1 << n) - 1)


def run():
    base = run_m6()
    candidate_sets = [tuple(J) for J in base["surviving_centroid_sets_after_p17"]]
    r6_sets = [J for J in candidate_sets if first_unit_index(set(J)) == 6]

    if len(candidate_sets) != 329 or len(r6_sets) != 166:
        raise AssertionError("unexpected p=19 candidate counts")
    if any(min(J) != 6 for J in r6_sets):
        raise AssertionError("r=6 case must have 6 in J")

    # A_6 = binom(20,6)/19 = 2040 = 7 mod 19.
    A6 = (comb(20, 6) // 19) % 19
    if A6 != 7:
        raise AssertionError("unexpected A_6")

    # ord_13(19)=12, so Phi_13 is irreducible over F_19.
    order = next(n for n in range(1, 13) if pow(19, n, 13) == 1)
    if order != 12:
        raise AssertionError("Phi_13 is not irreducible as expected")

    eliminated = []
    for J in r6_sets:
        P1 = first_linear_form(set(J))
        if not P1:
            raise AssertionError(f"r=6 pattern has zero linear form: {J}")
        if len(P1) > 6:
            raise AssertionError(f"linear support exceeds six terms: {J}")

        free_indices = set(range(6, 19)) - set(J)
        support = set(P1)
        extra = sorted(free_indices - support)
        groups = max_disjoint_zero_sum_groups(P1)

        # At most groups+len(extra) distinct nonzero free witness roots.
        # Adding root 0 and the centroid gives a recycling set of size at
        # most 2+groups+len(extra). Type >= 3 requires at least four roots.
        if len(extra) + groups < 2:
            eliminated.append({
                "J": list(J),
                "P1_coefficients": {str(k): v for k, v in sorted(P1.items())},
                "free_indices_outside_P1_support": extra,
                "max_disjoint_zero_sum_groups": groups,
                "upper_bound_on_recycling_set_size": 2 + len(extra) + groups,
            })

    if len(eliminated) != 9:
        raise AssertionError(f"expected 9 type obstructions, got {len(eliminated)}")

    eliminated_sets = {tuple(row["J"]) for row in eliminated}
    survivors = [list(J) for J in candidate_sets if J not in eliminated_sets]
    distribution = {}
    for J in survivors:
        r = first_unit_index(set(J))
        distribution[r] = distribution.get(r, 0) + 1

    if len(survivors) != 320 or distribution != {
        6: 157, 7: 78, 8: 49, 9: 16, 10: 11, 11: 4, 12: 3, 13: 1, 14: 1
    }:
        raise AssertionError("unexpected post-type-filter counts")

    return {
        "p17_survivors": len(candidate_sets),
        "r6_candidates": len(r6_sets),
        "r6_eliminated_by_type": len(eliminated),
        "total_survivors_after_type": len(survivors),
        "survivor_distribution_by_first_unit_index": dict(sorted(distribution.items())),
        "cyclotomic_data": {
            "A6_mod_19": A6,
            "ord_13_of_19_mod_13": order,
            "nonzero_scaled_root_set": "13th roots of unity",
        },
        "eliminated_patterns": eliminated,
        "surviving_centroid_sets": survivors,
    }


if __name__ == "__main__":
    result = run()
    if "--write-json" in sys.argv:
        with open("m6_lowest_form_results.json", "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2, sort_keys=True)
            handle.write("\n")
    print(json.dumps({k: v for k, v in result.items()
                      if k not in ("surviving_centroid_sets",)}, indent=2, sort_keys=True))
