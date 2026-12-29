#!/usr/bin/env python3
"""Exact two-value witness exclusion for the 12 reported H2-degenerate
degree-20 seven-support masks.

For each support, normalize the derivative-order-one witness to 1.
The other six support witnesses are assigned either 1 or a common x.
The all-1 assignment is excluded by the exact centroid equation.  Each
of the 63 nonempty assignments is excluded by a degree-preserving
coprime reduction of f(1), f(x) modulo a certified prime.

This is only a two-value witness-pattern theorem.  It does not exclude
general six-value assignments or the 43 H2-unit supports.
"""
from math import comb, isqrt

SUPPORTS = {
    "S1": (3, 4, 10, 12, 14, 15, 19),
    "S2": (3, 5, 6, 10, 13, 16, 19),
    "S3": (2, 8, 9, 10, 16, 17, 19),
    "A3": (3, 4, 7, 10, 15, 18, 19),
    "A4a": (2, 4, 8, 10, 17, 18, 19),
    "A4b": (4, 5, 10, 11, 17, 18, 19),
    "A4c": (4, 6, 10, 14, 17, 18, 19),
    "A4d": (4, 5, 8, 15, 17, 18, 19),
    "A5a": (2, 3, 10, 16, 17, 18, 19),
    "A5b": (6, 9, 10, 16, 17, 18, 19),
    "A5c": (4, 10, 12, 16, 17, 18, 19),
    "A6": (7, 10, 15, 16, 17, 18, 19),
}
PRIMES = (
    1009, 1013, 1019, 1021, 1031, 1033, 1039, 1049, 1051,
    1061, 1063, 1069, 1087, 1091, 1093, 1097, 1103, 1109,
    1117, 1123, 1129, 1151, 1153, 1163, 1171, 1181, 1187,
    1193, 1201,
)
EXPECTED_ALL_ONE = {
    "S1": -53019368368,
    "S2": -549906560488,
    "S3": -5159857170,
    "A3": -112750128738,
    "A4a": -10697931190,
    "A4b": -2947376938,
    "A4c": -52708183290,
    "A4d": -3052350000,
    "A5a": -239949100,
    "A5b": -608241300,
    "A5c": -2830541055,
    "A6": -142570908,
}


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for divisor in range(3, isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


assert all(is_prime(p) for p in PRIMES)


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def add_shifted(a, b, multiplier=1, shift=0):
    out = a + [0] * max(0, len(b) + shift - len(a))
    for i, value in enumerate(b):
        out[i + shift] += multiplier * value
    return trim(out)


def remainder(a, b, p):
    a = trim([x % p for x in a])
    b = trim([x % p for x in b])
    assert b
    inverse = pow(b[-1], -1, p)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        factor = a[-1] * inverse % p
        for i, value in enumerate(b):
            a[i + shift] = (a[i + shift] - factor * value) % p
        trim(a)
    return a


def polynomial_gcd(a, b, p):
    a, b = trim([x % p for x in a]), trim([x % p for x in b])
    while b:
        a, b = b, remainder(a, b, p)
    return [x * pow(a[-1], -1, p) % p for x in a] if a else []


def all_one_centroid_obstruction(support):
    c = {0: 1}
    for m in support[:-1]:
        c[m] = -sum(comb(m, j) * value for j, value in c.items())
    return -1 + sum(
        ((comb(20, m) - 20 * comb(19, m)) // 19) * c[m]
        for m in support[:-1]
    )


def assignment_polynomials(support, mask):
    c = {0: [1]}
    variable_count = len(support) - 1
    for i, m in enumerate(support):
        r_is_x = i < variable_count and bool((mask >> i) & 1)
        current = []
        for j, value in c.items():
            current = add_shifted(
                current, value, -comb(m, j), m - j if r_is_x else 0
            )
        c[m] = current

    f_at_one, f_at_x = [], []
    for m, value in c.items():
        f_at_one = add_shifted(f_at_one, value, comb(20, m))
        f_at_x = add_shifted(f_at_x, value, comb(20, m), 20 - m)
    return f_at_one, f_at_x


total = 0
for name, support in SUPPORTS.items():
    assert support[-1] == 19 and len(support) == 7
    obstruction = all_one_centroid_obstruction(support)
    assert obstruction == EXPECTED_ALL_ONE[name] and obstruction != 0

    prime_counts = {}
    for mask in range(1, 1 << 6):
        F, J = assignment_polynomials(support, mask)
        certificate_prime = None
        for p in PRIMES:
            # Both degree checks are needed for a sound Q -> F_p
            # coprimality certificate.
            if (F and J and F[-1] % p != 0 and J[-1] % p != 0
                    and polynomial_gcd(F, J, p) == [1]):
                certificate_prime = p
                break
        assert certificate_prime is not None, (name, mask)
        prime_counts[certificate_prime] = prime_counts.get(certificate_prime, 0) + 1
        total += 1

    assert sum(prime_counts.values()) == 63
    print(name, "all-1 obstruction", obstruction, "63 masks", prime_counts)

assert total == 12 * 63 == 756
print("PASS: all 12 listed H2-degenerate supports exclude every {1,x} witness assignment.")
print("Scope: no conclusion for general witness assignments or the 43 H2-unit supports.")
