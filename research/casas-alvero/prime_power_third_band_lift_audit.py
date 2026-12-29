#!/usr/bin/env python3
"""Exact regression for the odd-prime third-band coefficient-lift lemma.

Checks the binomial congruences and valuations used in
prime_power_third_band_cofactor_one_lift.md for q=p^a, N == 1 (mod p),
and every index range below 3q.  All arithmetic is integer/rational-free:
binomial coefficients are exact integers and valuations use Legendre's
formula.  This is a finite audit, not a replacement for the all-degree proof.
"""
from __future__ import annotations

from math import comb

PRIMES = (3, 5, 7, 11, 13)
EXPONENTS = (1, 2)
COFACTOR_EXPONENTS = (1, 2, 3)
UNITS = range(1, 7)


def vp_integer(value: int, p: int) -> int:
    if value == 0:
        return 10**9
    value = abs(value)
    result = 0
    while value % p == 0:
        result += 1
        value //= p
    return result


def vp_binomial(n: int, k: int, p: int) -> int:
    if not 0 <= k <= n:
        return 10**9
    # Legendre's formula: v_p(n!) - v_p(k!) - v_p((n-k)!).
    def vp_factorial(m: int) -> int:
        total = 0
        while m:
            m //= p
            total += m
        return total
    return vp_factorial(n) - vp_factorial(k) - vp_factorial(n-k)


def audit_one(p: int, a: int, e: int, u: int) -> tuple[int, int]:
    q = p**a
    N = 1 + p**e * u
    assert u % p
    n = q * N
    modulus = p**(e+1)

    c_q = comb(n, q)
    c_2q = comb(n, 2*q)
    c_qU = comb(q*(N-1), q)
    U = N - 1

    # Exact product congruences and the leading coefficient ratio.
    assert c_q % modulus == N % modulus
    assert c_qU % modulus == U % modulus
    assert comb(2*q, q) % p == 2
    assert vp_integer(c_q - 1, p) == e
    assert vp_binomial(n, 2*q, p) == e
    lhs_unit = ((c_q - 1) // p**e) % p
    rhs_unit = (c_2q // p**e) % p
    assert rhs_unit != 0
    assert lhs_unit * pow(rhs_unit, -1, p) % p == 2

    checked = 0

    # Low-index coefficients in the first sum of the exact subtraction.
    for i in range(1, q):
        tail = comb(n-i, q-i)
        assert vp_binomial(n, i, p) + vp_integer(1-tail, p) >= e+1
        checked += 1

    # First part of the high-index sum: q < i < 2q.
    for s in range(1, q):
        assert vp_binomial(n, q+s, p) >= e+1
        assert vp_binomial(q*U, s, p) >= e+1
        checked += 1

    # Third band: 2q < i < 3q.  Here N-2 is a p-adic unit.
    assert (N-2) % p != 0
    for s in range(1, q):
        assert vp_binomial(n, 2*q+s, p) >= e+1
        assert vp_binomial(q*(N-2), s, p) >= 1
        assert vp_binomial(2*q+s, 2*q, p) == 0
        checked += 1

    # The marked recurrence at the second witness leaves only j=0,q
    # modulo p, forcing the coefficient residue to 0 or 1.
    for w in (0, 1):
        forced = (-pow(w, 2*q, p) + 2*pow(w, q, p)) % p
        assert forced in (0, 1)
        assert forced != 2  # p is odd, so the lift value 2 is incompatible.
    return 1, checked


def main() -> None:
    cases = 0
    index_checks = 0
    for p in PRIMES:
        for a in EXPONENTS:
            for e in COFACTOR_EXPONENTS:
                for u in UNITS:
                    if u % p == 0:
                        continue
                    c, k = audit_one(p, a, e, u)
                    cases += c
                    index_checks += k

    # Explicitly record why the same final residue clash is not an odd-prime
    # argument in characteristic two: 2 == 0 and the forced set contains 0.
    q = 2**3
    assert comb(2*q, q) % 2 == 0
    assert 2 % 2 == 0
    assert (-pow(0, 2*q, 2) + 2*pow(0, q, 2)) % 2 == 0

    print(f"PASS: {cases} exact odd-prime parameter triples")
    print(f"PASS: {index_checks} exact binomial valuation checks")
    print("PASS: odd-prime lift value 2 is incompatible with both witness residues")
    print("PASS: the final residue clash is correctly restricted to odd p")


if __name__ == "__main__":
    main()
