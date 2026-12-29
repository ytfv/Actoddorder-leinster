#!/usr/bin/env python3
"""Exact modular audit of the A != 0, N == -1 third-band marker exclusion.

This is a finite regression of the all-degree argument in
third_band_minus_one_marker.md. It uses only Python integer arithmetic.
It is not the proof for arbitrary primes/cofactors.
"""
from __future__ import annotations
from math import comb

PRIMES = (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
EXPONENTS = (1, 2, 3)
COFACTORS = range(1, 6)


def audit_case(p: int, a: int, c: int, delta_offset: int) -> int:
    q = p**a
    N = c*p - 1
    assert N >= 4 and N % p == p-1
    n = q*N
    delta = 2*q + delta_offset
    assert 0 <= delta_offset < q
    assert delta < 3*q and delta < n

    # Lucas support in the coefficient equation.
    assert comb(n, q) % p == N % p
    assert comb(n, 2*q) % p == comb(N, 2) % p == 1
    assert all(comb(n, i) % p == 0 for i in range(1, q))
    assert all(
        comb(n, i) % p == 0
        for i in range(q + 1, delta + 1)
        if i != 2*q
    )
    assert (N - 1) * pow(comb(N, 2), -1, p) % p == (-2) % p

    # The possible q-th powers of the second witness are 0, 1, N-1.
    allowed_z = {0, 1 % p, (N - 1) % p}
    recurrence_values = {(z * (2 - z)) % p for z in allowed_z}
    forced = (-2) % p
    assert forced not in recurrence_values, (
        p, a, c, delta_offset, forced, recurrence_values
    )
    return 1


def main() -> None:
    cases = 0
    for p in PRIMES:
        for a in EXPONENTS:
            q = p**a
            for c in COFACTORS:
                for delta_offset in (0, 1, q//2, q-1):
                    cases += audit_case(p, a, c, delta_offset)

    # Boundary check: in characteristic 3, -2, 1, and -8 coincide.
    p = 3
    assert (-2) % p == 1
    assert (-8) % p == 1
    allowed = {0, 1, (-2) % p}
    recurrence_values = {(z * (2-z)) % p for z in allowed}
    assert (-2) % p in recurrence_values

    print(f"PASS: {cases} exact odd-prime parameter tuples")
    print("PASS: all second-witness residues excluded for p >= 5")
    print("PASS: the p=3 boundary is correctly not excluded")


if __name__ == "__main__":
    main()
