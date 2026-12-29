#!/usr/bin/env python3
"""Exact two-value exclusion for the seven-support degree-20 mask S1.

For S1=(3,4,10,12,14,15,19), normalize the derivative-1 witness to 1.
The six remaining support witnesses are assigned either 1 or a common x.
For every nonempty subset assigned x, the two necessary CA equations
f(1)=f(x)=0 are coprime over Q, certified by a degree-preserving
coprime reduction modulo a prime. The all-1 assignment is excluded by
the exact centroid equation.
"""
from math import comb, isqrt

SUPPORT = (3, 4, 10, 12, 14, 15, 19)
PRIMES = (
    1009, 1013, 1019, 1021, 1031, 1033, 1039, 1049, 1051,
    1061, 1063, 1069, 1087, 1091, 1093, 1097, 1103, 1109,
    1117, 1123, 1129, 1151, 1153, 1163, 1171, 1181, 1187,
    1193, 1201,
)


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


def all_one_centroid_obstruction():
    c = {0: 1}
    for m in SUPPORT[:-1]:
        c[m] = -sum(comb(m, j) * value for j, value in c.items())
    return -1 + sum(
        ((comb(20, m) - 20 * comb(19, m)) // 19) * c[m]
        for m in SUPPORT[:-1]
    )


def assignment_polynomials(mask):
    """Return F(x)=f(1) and J(x)=f(x) for one {1,x} witness assignment."""
    c = {0: [1]}
    variable_count = len(SUPPORT) - 1
    for i, m in enumerate(SUPPORT):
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


all_one = all_one_centroid_obstruction()
assert all_one == -53019368368 and all_one != 0

prime_counts = {}
checked = 0
for mask in range(1, 1 << (len(SUPPORT) - 1)):
    F, J = assignment_polynomials(mask)
    certificate_prime = None
    for p in PRIMES:
        # Degree preservation is essential when passing a coprime
        # modular reduction back to coprimality over Q.
        if (F and J and F[-1] % p != 0 and J[-1] % p != 0
                and polynomial_gcd(F, J, p) == [1]):
            certificate_prime = p
            break
    assert certificate_prime is not None, mask
    prime_counts[certificate_prime] = prime_counts.get(certificate_prime, 0) + 1
    checked += 1

assert checked == 63
assert prime_counts == {1009: 62, 1013: 1}, prime_counts

print("S1 all-1 witness assignment: exact centroid obstruction", all_one)
print("All 63 nonempty {1,x} assignments have degree-preserving coprime reductions.")
print("Certificates by prime:", prime_counts)
print("Therefore the six S1 support witnesses cannot take only two distinct values.")
