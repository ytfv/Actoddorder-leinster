#!/usr/bin/env python3
"""Exact two-value witness exclusion for the 43 degree-20 seven-support H2-unit masks.

For each support, normalize the order-one witness to 1.  The six remaining
support witnesses are assigned either 1 or a common indeterminate x.  The
all-1 assignment is excluded by the exact centroid equation; each of the
63 nonempty subsets assigned x is excluded by a degree-preserving coprime
reduction of f(1), f(x) modulo a certified prime.

This establishes the support-specific witness-type premise needed by
size7_h2_unit_independent.js: at least two distinct non-1 witness values
must occur.  Combined with the common-root Hensel lemma and the first
homogeneous Taylor sieve, this is a support-local obstruction, not a proof
of the full degree-20 or Casas-Alvero conjecture.
"""

from math import comb, isqrt

P = 19
SUPPORTS = (
    (2, 3, 4, 6, 10, 12, 19),
    (2, 3, 4, 7, 9, 10, 19),
    (2, 3, 4, 8, 10, 13, 19),
    (2, 3, 4, 9, 10, 14, 19),
    (2, 3, 4, 10, 16, 17, 19),
    (2, 3, 5, 14, 15, 16, 19),
    (2, 3, 8, 10, 14, 16, 19),
    (2, 4, 5, 11, 15, 17, 19),
    (2, 4, 10, 13, 16, 17, 19),
    (2, 9, 10, 14, 16, 17, 19),
    (2, 10, 12, 13, 16, 17, 19),
    (3, 4, 5, 8, 10, 17, 19),
    (3, 4, 5, 10, 11, 12, 19),
    (3, 4, 5, 10, 11, 14, 19),
    (3, 4, 6, 7, 10, 13, 19),
    (3, 4, 6, 9, 10, 12, 19),
    (3, 4, 8, 9, 10, 13, 19),
    (3, 4, 8, 9, 10, 17, 19),
    (3, 4, 10, 11, 16, 17, 19),
    (3, 6, 7, 9, 10, 16, 19),
    (3, 7, 9, 10, 15, 16, 19),
    (3, 9, 10, 12, 16, 17, 19),
    (3, 10, 11, 12, 15, 16, 19),
    (3, 10, 11, 15, 16, 17, 19),
    (3, 10, 13, 14, 15, 16, 19),
    (4, 5, 7, 10, 13, 17, 19),
    (4, 5, 8, 10, 12, 17, 19),
    (4, 5, 10, 13, 16, 17, 19),
    (4, 7, 10, 11, 14, 17, 19),
    (4, 7, 10, 12, 13, 17, 19),
    (4, 8, 9, 10, 14, 17, 19),
    (4, 8, 10, 12, 15, 17, 19),
    (4, 8, 10, 12, 16, 17, 19),
    (4, 10, 11, 15, 16, 17, 19),
    (4, 10, 13, 14, 15, 17, 19),
    (5, 7, 10, 11, 16, 17, 19),
    (5, 9, 10, 15, 16, 17, 19),
    (6, 7, 10, 12, 16, 17, 19),
    (6, 10, 14, 15, 16, 17, 19),
    (7, 8, 10, 11, 16, 17, 19),
    (7, 10, 11, 13, 16, 17, 19),
    (7, 10, 12, 15, 16, 17, 19),
    (10, 11, 12, 13, 16, 17, 19),
)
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
    for d in range(3, isqrt(n) + 1, 2):
        if n % d == 0:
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
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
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
    if not a:
        return []
    inverse = pow(a[-1], -1, p)
    return [x * inverse % p for x in a]


def all_one_centroid_obstruction(support):
    coefficients = {0: 1}
    for m in support[:-1]:
        coefficients[m] = -sum(
            comb(m, j) * value for j, value in coefficients.items()
        )
    return -1 + sum(
        ((comb(20, m) - 20 * comb(19, m)) // 19) * coefficients[m]
        for m in support[:-1]
    )


def h2_unit_value(support):
    coefficients = {0: 1}
    for m in support[:-1]:
        coefficients[m] = (
            -sum(comb(m, j) * value
                 for j, value in coefficients.items())
        ) % P
    return (
        10 * sum(comb(18, j) * value
                 for j, value in coefficients.items())
    ) % P


def assignment_polynomials(support, mask):
    coefficients = {0: [1]}
    free_count = len(support) - 1
    for i, m in enumerate(support):
        witness_is_x = (
            i < free_count and bool((mask >> i) & 1)
        )
        current = []
        for j, value in coefficients.items():
            current = add_shifted(
                current, value, -comb(m, j),
                m - j if witness_is_x else 0,
            )
        coefficients[m] = current

    f_at_one, f_at_x = [], []
    for m, value in coefficients.items():
        f_at_one = add_shifted(f_at_one, value, comb(20, m))
        f_at_x = add_shifted(f_at_x, value, comb(20, m), 20 - m)
    return f_at_one, f_at_x


def main():
    assert len(SUPPORTS) == 43
    total_assignments = 0
    certificate_counts = {}
    for support in SUPPORTS:
        assert support[-1] == 19 and len(support) == 7
        assert h2_unit_value(support) != 0
        obstruction = all_one_centroid_obstruction(support)
        assert obstruction != 0, (support, "all-one assignment")

        for mask in range(1, 1 << 6):
            f_at_one, f_at_x = assignment_polynomials(support, mask)
            certificate_prime = None
            for p in PRIMES:
                # Degree preservation is essential when lifting coprimality
                # from F_p[x] to Q[x].
                if (f_at_one and f_at_x
                        and f_at_one[-1] % p != 0
                        and f_at_x[-1] % p != 0
                        and polynomial_gcd(f_at_one, f_at_x, p) == [1]):
                    certificate_prime = p
                    break
            assert certificate_prime is not None, (support, mask)
            certificate_counts[certificate_prime] = (
                certificate_counts.get(certificate_prime, 0) + 1
            )
            total_assignments += 1

    assert total_assignments == 43 * 63 == 2709
    assert certificate_counts == {1009: 2685, 1013: 24}
    print("PASS: 43 degree-20 H2-unit seven-support masks.")
    print("PASS: all 43 all-one assignments have nonzero exact centroid.")
    print("PASS: all 2,709 nonempty {1,x} assignments have degree-preserving coprime certificates.")
    print("Certificate primes:", certificate_counts)
    print("Consequence: each of these supports requires at least two distinct non-1 witness values.")


if __name__ == "__main__":
    main()
