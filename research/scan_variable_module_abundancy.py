#!/usr/bin/env python3
"""Exact abundancy obstruction scan for the variable-prime module family.

Requires SymPy. All comparisons are integer cross-products; no floating
point is used. The scan is finite and is not an infinitude proof.
"""
from math import gcd
from sympy import divisor_sigma, primerange

LIMIT = 1_000_000
tested = 0
excluded = []
two_adic_shape_checks = 0

for p in primerange(7, LIMIT):
    if p % 3 != 1 or p in (13, 19):
        continue

    A = 1482 * p * p
    B = 1301 * p * p + 280 * p + 280
    g = gcd(A, B)
    d = B // g
    tested += 1

    # sigma(d)/d > A/B is incompatible with d | n and sigma(n)/n=A/B.
    sd = int(divisor_sigma(d))
    if sd * B > A * d:
        excluded.append(p)

    # The reduced numerator always has exactly one factor of 2.
    assert (A // g) % 4 == 2
    two_adic_shape_checks += 1

print(f"tested={tested}")
print(f"abundancy_exclusions={len(excluded)}")
print(f"first_exclusions={excluded[:10]}")
print(f"2-adic_reduced-numerator_checks={two_adic_shape_checks}")
