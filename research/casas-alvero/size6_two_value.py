"""Exact modular certificates excluding <=2 nonzero witness values for size-six supports.

For each of the 14 supports surviving size6_filter.py, the derivative
witness r_19 is normalized to 1. Each of the other five witnesses is either
1 or a common indeterminate x. The all-1 assignment is checked exactly;
for each of the 31 nonempty subsets assigned x, we form F(x)=f(1) and
J(x)=f(x). A prime with both degrees preserved and gcd(F,J)=1 certifies
that this assignment is impossible over characteristic zero.
"""
from math import comb, isqrt

SUPPORTS = [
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
PRIMES = (1009, 1013, 1019, 1021, 1031, 1033, 1039, 1049, 1051,
          1061, 1063, 1069, 1087, 1091, 1093, 1097, 1103, 1109,
          1117, 1123, 1129, 1151, 1153, 1163, 1171, 1181, 1187,
          1193, 1201)

def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for divisor in range(3, isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


# The modular gcd certificates are valid over fields only.
assert all(is_prime(prime) for prime in PRIMES)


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


def all_one_obstruction(support):
    indices = support[:-1]
    c = {0: 1}
    for m in indices:
        c[m] = -sum(comb(m, j) * value for j, value in c.items()) 
    return -1 + sum(
        ((comb(20, m) - 20 * comb(19, m)) // 19) * c[m]
        for m in indices
    )


def assignment_polynomials(support, mask):
    indices = support[:-1]
    c = {0: [1]}
    for i, m in enumerate(support):
        r_is_x = i < len(indices) and ((mask >> i) & 1)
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


prime_counts = {p: 0 for p in PRIMES}
checked = 0
all_one_values = []
for support in SUPPORTS:
    obstruction = all_one_obstruction(support)
    assert obstruction != 0
    all_one_values.append(obstruction)
    for mask in range(1, 1 << 5):
        F, J = assignment_polynomials(support, mask)
        certificate_prime = None
        for p in PRIMES:
            if (F and F[-1] % p and J and J[-1] % p
                    and polynomial_gcd(F, J, p) == [1]):
                certificate_prime = p
                break
        assert certificate_prime is not None, (support, mask)
        prime_counts[certificate_prime] += 1
        checked += 1

assert checked == 14 * 31 == 434
assert prime_counts[1009] == 433 and prime_counts[1013] == 1
print("All 14 supports: all-1 obstruction nonzero; all 434 nonempty {1,x} assignments excluded.")
print("Modular certificates by prime:", {p: n for p, n in prime_counts.items() if n})
print("Exact all-1 obstruction values:", all_one_values)
