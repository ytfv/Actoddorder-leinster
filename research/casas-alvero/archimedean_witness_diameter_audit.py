#!/usr/bin/env python3
"""Exact finite audit for the archimedean CA witness-diameter estimate.

This is a consistency test of the all-degree induction in
archimedean_witness_diameter_20261229.md.  It is not a proof for all n.
Only the Python standard library is used.
"""

from fractions import Fraction
from math import comb


def audit(max_n: int = 120) -> tuple[int, tuple[float, int, int]]:
    checked = 0
    max_root_ratio = (0.0, 0, 0)

    for n in range(2, max_n + 1):
        # Nonnegative recurrence majorant for (2):
        # B_n = 1, B_k = sum_{j>k} binom(j,k) B_j.
        majorant = [0] * (n + 1)
        majorant[n] = 1
        for k in range(n - 1, 0, -1):
            majorant[k] = sum(
                comb(j, k) * majorant[j] for j in range(k + 1, n + 1)
            )

        A = Fraction(3 * n, 2)
        for k in range(1, n):
            m = n - k

            # Exact form of the one-step contraction in the proof:
            # sum_{s=1}^m binom(k+s,s) / (3n/2)^s < 1.
            contraction = sum(
                (
                    Fraction(comb(k + s, s), 1) / (A**s)
                    for s in range(1, m + 1)
                ),
                Fraction(0, 1),
            )
            assert contraction < 1, (n, k, contraction)

            # Equivalent integer check of B_k <= (3n/2)^(n-k).
            assert majorant[k] * (2**m) <= (3 * n) ** m, (n, k)

            # A diagnostic only; all assertions above are exact.
            ratio = float(majorant[k]) ** (1.0 / m) / n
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
        "both the contraction and coefficient-majorant inequalities hold."
    )
    print(
        "Diagnostic only: largest observed "
        f"B_k**(1/(n-k))/n = {ratio:.12f} at (n,k)=({n},{k})."
    )
