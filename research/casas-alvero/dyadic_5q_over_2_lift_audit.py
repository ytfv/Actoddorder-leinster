#!/usr/bin/env python3
"""Exact finite regression for dyadic_5q_over_2_lift_audit.md.

This checks the binomial valuation inequalities used in the all-degree
p-adic proof.  It is a finite arithmetic audit, not a substitute for the
uniform proof in the Markdown note.
"""
from __future__ import annotations

from math import comb


def v2(value: int) -> int:
    if value == 0:
        return 10**9
    value = abs(value)
    result = 0
    while value % 2 == 0:
        value //= 2
        result += 1
    return result


def audit_one(a: int, L: int) -> int:
    assert a >= 1 and L >= 3 and L % 4 == 3
    q = 2**a
    n = L * q
    assert v2(comb(n, q)) == 0
    assert comb(n, q) % 4 == L % 4
    assert v2(comb(n, q) - 1) == 1
    assert v2(comb(n, 2 * q)) == 0
    assert comb(2 * q, q) % 2 == 0
    assert v2(comb(2 * q, q)) == 1
    assert comb(L, 2) % 2 == 1

    checks = 0

    # The lower-index correction terms in equation (8).
    for j in range(1, q):
        assert v2(comb(n, j)) + v2(1 - comb(n - j, q - j)) >= 2
        checks += 1

    # The entire q < j < 2q band.
    for s in range(1, q):
        assert comb(q + s, q) % 2 == 1
        assert v2(comb(n, q + s)) >= 2
        checks += 1

    # The remaining indices satisfy 2q < j <= delta < 5q/2.
    for s in range(1, q // 2):
        assert comb(2 * q + s, 2 * q) % 2 == 1
        assert v2(comb(n, 2 * q + s)) >= 2
        checks += 1

    # Every normalized 2q-Hasse recurrence coefficient has sufficient depth.
    for ell in range(1, 2 * q + 1):
        assert q * v2(comb(2 * q, ell)) + ell >= 2 * q
        checks += 1

    # The residue of S^[L-2] is X^2 in characteristic two.
    assert comb(L, 2) % 2 == 1
    assert (L - 1) % 2 == 0
    return checks


def main() -> None:
    cases = 0
    checks = 0
    for a in range(1, 7):
        for L in range(3, 80, 4):
            checks += audit_one(a, L)
            cases += 1

    print(f"PASS: {cases} exact dyadic parameter pairs")
    print(f"PASS: {checks} exact binomial valuation/index checks")
    print("PASS: q- and 2q-marker residue and Newton-slope prerequisites")


if __name__ == "__main__":
    main()
