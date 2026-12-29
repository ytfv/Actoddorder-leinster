"""Independent Python implementation of the degree-20 five-support residue sieve.

This certifies a finite necessary-condition census only. It does not prove
that any surviving support occurs, nor does it settle the Casas-Alvero
conjecture. The p=19 stage enumerates all 16 residue patterns for the four
witnesses r_m with m<19; the derivative-order-one witness r_19 is forced
to reduce to 1 after normalizing the unique nonzero root of X^20-X.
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


def p19_residue_pattern_possible(support):
    if 19 not in support:
        return False
    other_indices = [m for m in support if m != 19]
    for mask in range(1 << len(other_indices)):
        b = []
        for i, m in enumerate(other_indices):
            if not ((mask >> i) & 1):
                # r_m reduces to 0, hence a_m/19 reduces to 0.
                b.append((m, 0))
                continue
            value = comb(20, m) // 19
            for j, b_j in b:
                value += comb(20 - j, m - j) * b_j
            b.append((m, -value % 19))
        if sum(m * b_m for m, b_m in b) % 19 == 1:
            return True
    return False


supports = list(combinations(range(2, 20), 5))
primes = (2, 3, 5, 11, 13, 17, 19)
first_stage = [
    support for support in supports
    if all(prime_support_condition(support, p) for p in primes)
]
second_stage = [
    support for support in first_stage
    if p19_residue_pattern_possible(support)
]

expected = [
    (2, 4, 10, 17, 19),
    (3, 4, 10, 11, 19),
    (3, 4, 10, 12, 19),
    (3, 4, 10, 14, 19),
    (3, 4, 10, 15, 19),
    (3, 4, 10, 17, 19),
    (3, 4, 10, 18, 19),
    (3, 5, 10, 16, 19),
    (3, 10, 11, 16, 19),
    (3, 10, 12, 16, 19),
    (3, 10, 14, 16, 19),
    (3, 10, 16, 17, 19),
    (4, 5, 10, 17, 19),
    (4, 6, 10, 17, 19),
    (4, 7, 10, 17, 19),
    (4, 8, 10, 17, 19),
    (4, 9, 10, 17, 19),
    (4, 10, 11, 17, 19),
    (4, 10, 12, 17, 19),
    (4, 10, 13, 17, 19),
    (4, 10, 14, 17, 19),
    (4, 10, 15, 17, 19),
    (4, 10, 16, 17, 19),
    (4, 10, 17, 18, 19),
    (5, 10, 16, 17, 19),
    (8, 10, 16, 17, 19),
    (10, 11, 16, 17, 19),
    (10, 12, 16, 17, 19),
]

assert len(supports) == 8568
assert len(first_stage) == 54
assert second_stage == expected
print("Verified independently: 8568 total, 54 first-stage, 28 residue-pattern survivors.")
