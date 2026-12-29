#!/usr/bin/env python3
"""Independent first-order audit of the degree-20 multiplicity-six sieve.

This implementation propagates only the constant and linear coefficients of
the centroid polynomial through the triangular witness recurrence. It is
algorithmically distinct from the full sparse-polynomial expansion in
degree20_m6_linear_test.py. The two results are compared in every eligible
chart, not just on random evaluations.
"""
from __future__ import annotations

from collections import Counter
from functools import lru_cache
from math import comb

from degree20_multiplicity_sieve import centroid_sets, five_adic_labels
from degree20_m6_linear_test import e_polynomial

P = 19
M = 6


def linear_part_from_recurrence(
    m: int, centroid_witnesses: tuple[int, ...]
) -> dict[int, int]:
    """Compute the linear part of f(1)/p using truncated coefficient vectors.

    Each b_i is represented by (constant, linear coefficients in the free
    witnesses). If k is a free witness x_k, only the i=k+1 summand can
    contribute to degree one: it contributes -(n-k)b_{k+1}(0)x_k.
    If k is a centroid witness, its value is 1 and the full linear vectors
    propagate through the recurrence.
    """
    K = list(range(m, 19))
    free = [k for k in K if k not in centroid_witnesses]
    position = {k: j + 1 for j, k in enumerate(free)}
    width = len(free) + 1

    # b_20 = 1 and b_19 = -1 in F_19.
    b: dict[int, list[int]] = {
        20: [1] + [0] * (width - 1),
        19: [P - 1] + [0] * (width - 1),
    }

    for k in range(18, m - 1, -1):
        out = [0] * width
        if k in centroid_witnesses:
            # The chosen witness is exactly 1.
            for i in range(k + 1, 21):
                factor = comb(20 - k, i - k)
                for j in range(width):
                    out[j] = (out[j] - factor * b[i][j]) % P
        else:
            # The chosen witness is x_k. Terms i >= k+2 contain x_k^2
            # or higher, so only i=k+1 contributes to the linear part.
            out[position[k]] = (-(20 - k) * b[k + 1][0]) % P
        b[k] = out

    # E = f(1)/19 = -1 + sum_{i=m}^{18} (binom(20,i)/19) b_i.
    E = [P - 1] + [0] * (width - 1)
    for i in range(m, 19):
        factor = (comb(20, i) // P) % P
        for j in range(width):
            E[j] = (E[j] + factor * b[i][j]) % P

    if E[0] != 0:
        raise AssertionError(
            f"centroid constant term did not vanish for J={centroid_witnesses}: {E[0]}"
        )
    return {k: E[position[k]] for k in free if E[position[k]] != 0}


def sparse_linear_part(J: tuple[int, ...]) -> dict[int, int]:
    """Extract the degree-one part from the independent full sparse expansion."""
    variables, polynomial = e_polynomial(J)
    if not polynomial:
        raise AssertionError(f"zero centroid polynomial for J={J}")
    degree = min(sum(monomial) for monomial in polynomial)
    if degree != 1:
        raise AssertionError(f"expected a linear initial form for J={J}; got {degree}")
    out: dict[int, int] = {}
    for monomial, coefficient in polynomial.items():
        if sum(monomial) == 1:
            out[variables[monomial.index(1)]] = coefficient % P
    return out


def _compatible(J: tuple[int, ...], c0: int, label: tuple[int, ...]) -> bool:
    return all(label[k - M] == c0 for k in J)


@lru_cache(maxsize=1)
def run_audit() -> dict[str, object]:
    """Recompute the m=6 first-order census and compare both implementations."""
    centroid_rows = centroid_sets(M)
    labels = five_adic_labels(M)

    kept = [
        (J, r)
        for J, r in centroid_rows
        if any(_compatible(J, c0, label) for c0, label in labels)
    ]
    frontier = [
        J for J, r in kept if r == M and J and min(J) == M
    ]

    if len(centroid_rows) != 494 or len(labels) != 137522 or len(kept) != 347:
        raise AssertionError(
            "unexpected two-prime sieve counts: "
            f"{len(centroid_rows)}, {len(labels)}, {len(kept)}"
        )
    if len(frontier) != 182:
        raise AssertionError(f"expected 182 r=min(J)=6 cases, found {len(frontier)}")

    forms: dict[tuple[int, ...], dict[int, int]] = {}
    support_counts: Counter[int] = Counter()
    for J in frontier:
        independent = linear_part_from_recurrence(M, J)
        sparse = sparse_linear_part(J)
        if independent != sparse:
            raise AssertionError(
                f"independent linear recurrence disagrees with sparse expansion "
                f"for J={J}: {independent} != {sparse}"
            )
        forms[J] = independent
        support_counts[len(independent)] += 1

    compatible_pairs = 0
    passing_pairs = 0
    passing_cases: set[tuple[int, ...]] = set()

    for J in frontier:
        form = forms[J]
        for c0, label in labels:
            if not _compatible(J, c0, label):
                continue
            compatible_pairs += 1
            plus_sum = sum(
                coefficient for k, coefficient in form.items()
                if label[k - M] == 1
            ) % P
            minus_sum = sum(
                coefficient for k, coefficient in form.items()
                if label[k - M] == -1
            ) % P
            if plus_sum == 0 and minus_sum == 0:
                passing_pairs += 1
                passing_cases.add(J)

    return {
        "centroid_sets_mod_19_squared": len(centroid_rows),
        "five_adic_labels_mod_5": len(labels),
        "sets_after_two_prime_compatibility": len(kept),
        "r6_minJ6_charts": len(frontier),
        "charts_with_linear_support_size": dict(sorted(support_counts.items())),
        "compatible_label_chart_pairs": compatible_pairs,
        "pairs_passing_linear_obstruction": passing_pairs,
        "charts_passing_linear_obstruction": len(passing_cases),
        "charts_eliminated_by_linear_obstruction": len(frontier) - len(passing_cases),
    }


def main() -> None:
    for key, value in run_audit().items():
        print(f"{key}: {value}")
    print("PASS: all 182 linear forms agree with the independent sparse expansion")


if __name__ == "__main__":
    main()
