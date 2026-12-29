"""Independent Python implementation of the degree-20 six-support sieve.

This certifies a finite necessary-condition census only. It does not prove
that any surviving support occurs, nor does it settle the Casas-Alvero
conjecture. Hensel uniqueness at the simple residue root 0 forces every
support-index witness to reduce to 1, so the p=19 stage uses the all-unit
recurrence independently checked in size5_first_order_audit.py.
"""
from itertools import combinations
from math import comb


def trim(poly, p):
    while poly and poly[-1] % p == 0:
        poly.pop()
    return [x % p for x in poly]


def poly_rem(f, g, p):
    f, g = trim(f[:], p), trim(g[:], p)
    inv = pow(g[-1], -1, p)
    while len(f) >= len(g):
        shift = len(f) - len(g)
        lead = f[-1] * inv % p
        for i, coeff in enumerate(g):
            f[i + shift] = (f[i + shift] - lead * coeff) % p
        f = trim(f, p)
    return f


def poly_gcd(f, g, p):
    f, g = trim(f[:], p), trim(g[:], p)
    while g:
        f, g = g, poly_rem(f, g, p)
    return f


def pair_gcd(n, a, b, p):
    A = -comb(n, a) % p
    c = comb(n, b) % p
    e = comb(n - a, b - a) % p

    P = [1 + A]
    for coeff, exponent in ((-c, b), (-A * e, b - a)):
        if coeff:
            P.extend([0] * max(0, exponent + 1 - len(P)))
            P[exponent] = (P[exponent] + coeff) % p

    Q = []
    for coeff, exponent in ((1 - c, a), (A * (1 - e), 0)):
        if coeff:
            Q.extend([0] * max(0, exponent + 1 - len(Q)))
            Q[exponent] = (Q[exponent] + coeff) % p
    return len(poly_gcd(P, Q, p)) > 1


def prime_support_condition(support, p):
    q, n = 1, 20
    while n % p == 0:
        n //= p
        q *= p
    possible = [
        m // q for m in support
        if m % q == 0 and comb(n, m // q) % p != 0
    ]
    return (
        len(possible) >= 3
        or any(comb(n, m) % p == 1 for m in possible)
        or (
            len(possible) == 2
            and pair_gcd(n, possible[0], possible[1], p)
        )
    )


def p19_all_unit_condition(support):
    if 19 not in support:
        return False
    indices = [m for m in support if m != 19]
    c = {0: 1}
    for m in indices:
        c[m] = -sum(
            comb(m, j) * value for j, value in c.items() if j < m
        ) % 19
    obstruction = -1 + sum(
        ((comb(20, m) - 20 * comb(19, m)) // 19) * c[m]
        for m in indices
    )
    return obstruction % 19 == 0


supports = list(combinations(range(2, 20), 6))
primes = (2, 3, 5, 11, 13, 17, 19)
first_stage = [
    support for support in supports
    if all(prime_support_condition(support, p) for p in primes)
]
second_stage = [
    support for support in first_stage
    if p19_all_unit_condition(support)
]

expected = [
    (2, 3, 4, 10, 12, 19),
    (2, 4, 10, 12, 18, 19),
    (2, 4, 10, 17, 18, 19),
    (3, 4, 5, 10, 13, 19),
    (3, 4, 9, 10, 12, 19),
    (3, 4, 10, 12, 15, 19),
    (3, 4, 10, 13, 18, 19),
    (3, 6, 10, 16, 17, 19),
    (3, 7, 9, 10, 16, 19),
    (4, 10, 16, 17, 18, 19),
    (6, 10, 15, 16, 17, 19),
    (7, 8, 10, 16, 17, 19),
    (9, 10, 15, 16, 17, 19),
    (10, 12, 13, 16, 17, 19),
]

assert len(supports) == 18564
assert len(first_stage) == 348
assert second_stage == expected
print("Verified independently: 18,564 total, 348 first-stage, 14 Hensel-justified all-unit survivors.")
