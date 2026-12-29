#!/usr/bin/env python3
"""Exact finite audit of the archimedean CA witness-diameter majorants.

The all-degree theorem is proved in all_anchor_witness_diameter.md.
This script independently checks the equivalent ordinary/reversed
coefficient recurrences and their one-step contraction inequalities.
Only the Python standard library is used.
"""

from fractions import Fraction
from math import comb, factorial


def audit(max_n: int = 120) -> tuple[int, tuple[float, int, int]]:
    checked = 0
    max_root_ratio = (0.0, 0, 0)

    for n in range(2, max_n + 1):
        # Ordinary coefficients: B_n = 1,
        # B_k = sum_{j>k} binom(j,k) B_j.
        B = [0] * (n + 1)
        B[n] = 1
        for k in range(n - 1, 0, -1):
            B[k] = sum(comb(j, k) * B[j] for j in range(k + 1, n + 1))

        # Binomially normalized reversed coefficients:
        # A_0 = 1, A_k = sum_{j<k} binom(k,j) A_j.
        A = [0] * n
        A[0] = 1
        for k in range(1, n):
            A[k] = sum(comb(k, j) * A[j] for j in range(k))

        for k in range(1, n):
            m = n - k

            # Exact change of normalization.
            assert B[m] == comb(n, k) * A[k], (n, k)

            # Exact equivalent forms of the coefficient bounds.
            assert B[k] * (2**m) <= (3 * n) ** m, (n, k)
            assert A[k] * (2**k) <= (3**k) * factorial(k), (n, k)

            # Exact one-step contraction in ordinary coefficient form.
            C = Fraction(3 * n, 2)
            contraction = sum(
                (
                    Fraction(comb(k + s, s), 1) / (C**s)
                    for s in range(1, m + 1)
                ),
                Fraction(0, 1),
            )
            assert contraction < 1, (n, k, contraction)

            # Exact one-step contraction in normalized form.
            normalized_contraction = sum(
                (
                    Fraction(2, 3) ** h / factorial(h)
                    for h in range(1, k + 1)
                ),
                Fraction(0, 1),
            )
            assert normalized_contraction < 1, (n, k)

            # Diagnostic only; all assertions above are exact.
            ratio = float(B[k]) ** (1.0 / m) / n
            if ratio > max_root_ratio[0]:
                max_root_ratio = (ratio, n, k)

            checked += 1

    return checked, max_root_ratio


if __name__ == "__main__":
    count, maximum = audit()
    ratio, n, k = maximum
    print(
        "PASS: "
        f"{count:,} exact (n,k) checks for 2 <= n <= 120; "
        "both recurrences, their equivalence, and all contractions pass."
    )
    print(
        "Diagnostic only: largest observed "
        f"B_k**(1/(n-k))/n = {ratio:.12f} at (n,k)=({n},{k})."
    )
