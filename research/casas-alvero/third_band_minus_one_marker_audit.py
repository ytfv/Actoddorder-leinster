#!/usr/bin/env python3
"""Exact Lucas-residue regression for the minus-one third-band lemma.

This is a finite regression of the all-degree argument in
third_band_minus_one_marker.md. It uses exact integer digit arithmetic and
is not the proof for arbitrary primes or cofactors.
"""
from __future__ import annotations

from math import comb

PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
EXPONENTS = (1, 2)
COFACTORS = range(1, 4)


def lucas_binomial(n: int, k: int, p: int) -> int:
    """Return binomial(n,k) modulo p by the exact Lucas digit product."""
    result = 1
    while n or k:
        nd, kd = n % p, k % p
        if kd > nd:
            return 0
        result = result * comb(nd, kd) % p
        n //= p
        k //= p
    return result


def audit_case(p: int, exponent: int, cofactor: int, delta_offset: int) -> int:
    q = p**exponent
    N = cofactor*p - 1
    assert N >= 4 and N % p == p - 1

    n = q*N
    delta = 2*q + delta_offset
    assert 0 <= delta_offset < q
    assert 2*q <= delta < 3*q and delta < n

    # Exact Lucas residues in the coefficient equation.
    assert lucas_binomial(n, q, p) == N % p
    assert lucas_binomial(n, 2*q, p) == lucas_binomial(N, 2, p) == 1
    assert all(lucas_binomial(n, i, p) == 0 for i in range(1, q))
    assert all(
        lucas_binomial(n, i, p) == 0
        for i in range(q + 1, delta + 1)
        if i != 2*q
    )
    assert (N - 1) * pow(comb(N, 2), -1, p) % p == (-2) % p

    # Exact Lucas support for the second-witness recurrence.
    assert lucas_binomial(2*q, q, p) == 2 % p
    assert all(
        lucas_binomial(2*q, j, p) == 0
        for j in range(1, 2*q)
        if j != q
    )

    # The possible q-th powers of the second witness are 0, 1, N-1.
    allowed_z = {0, 1 % p, (N - 1) % p}
    recurrence_values = {(z * (2-z)) % p for z in allowed_z}
    forced = (-2) % p
    assert forced not in recurrence_values, (
        p, exponent, cofactor, delta_offset, forced, recurrence_values
    )
    return 1


def main() -> None:
    cases = 0
    index_checks = 0
    for p in PRIMES:
        for exponent in EXPONENTS:
            q = p**exponent
            for cofactor in COFACTORS:
                for offset in (0, q//2, q-1):
                    cases += audit_case(p, exponent, cofactor, offset)
                    index_checks += q + (q-1) + (q-1)

    # Boundary check: in characteristic 3, -2, 1, and -8 coincide.
    p = 3
    assert (-2) % p == 1
    assert (-8) % p == 1
    allowed = {0, 1, (-2) % p}
    values = {(z * (2-z)) % p for z in allowed}
    assert (-2) % p in values

    print(f"PASS: {cases} exact odd-prime parameter tuples")
    print(f"PASS: {index_checks} Lucas-index checks")
    print("PASS: all second-witness residues excluded for p >= 5")
    print("PASS: the p=3 boundary is correctly not excluded")


if __name__ == "__main__":
    main()
