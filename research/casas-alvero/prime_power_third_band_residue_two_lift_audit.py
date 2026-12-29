#!/usr/bin/env python3
"""Exact regression for the N == 2 (mod p) third-band lift identities.

This checks integer binomial congruences and coefficient valuations used in
prime_power_third_band_residue_two_lift.md. It is not a search for CA
polynomials and is not a substitute for the all-degree proof.
"""
from __future__ import annotations

from math import comb


def vp(x: int, p: int) -> int:
    if x == 0:
        return 10**9
    x = abs(x)
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def check_case(p: int, a: int, e: int, u: int) -> int:
    assert p in (3, 5, 7, 11, 13)
    assert a >= 1 and e >= 1 and u % p != 0
    q = p**a
    U = p**e * u
    N = 2 + U
    n = q * N
    mod = p**(e + 1)

    c_2q = comb(n, 2*q)
    c_q = comb(n, q)
    c_nq_q = comb(n-q, q)
    assert (c_2q - 1 - U*(3+U)//2) % mod == 0
    assert (c_nq_q - (1+U)) % mod == 0
    assert c_q % p == 2 % p

    checked = 0
    for i in range(1, 2*q):
        if i == q:
            continue
        coeff = comb(n, i) * (1 - comb(n-i, 2*q-i))
        assert vp(coeff, p) >= e+1, (p, a, e, u, i, vp(coeff, p))
        checked += 1
    for s in range(1, q):
        assert vp(comb(n, 2*q+s), p) >= e+1
        checked += 1

    lhs_unit = ((c_2q - 1) // (p**e)) % p
    assert lhs_unit == ((u * (3+U) * pow(2, -1, p)) % p)
    rhs_zero = 0
    rhs_light = (2*u) % p
    if p >= 5:
        assert lhs_unit != rhs_zero
        assert lhs_unit != rhs_light
    elif p == 3:
        assert rhs_light != 0
        # The b_q=0 branch remains inconclusive modulo 3^(e+1).

    return checked


def main() -> None:
    cases = 0
    coefficient_checks = 0
    for p in (3, 5, 7, 11, 13):
        for a in (1, 2):
            for e in (1, 2, 3):
                for u in range(1, 5):
                    if u % p == 0:
                        continue
                    coefficient_checks += check_case(p, a, e, u)
                    cases += 1
    print(f"PASS: {cases} exact parameter cases")
    print(f"PASS: {coefficient_checks} non-special coefficient valuation checks")
    print("PASS: all odd p>=5 residue alternatives contradict")
    print("PASS: p=3 nonzero-linear branch contradicts; split branch left open")


if __name__ == "__main__":
    main()
