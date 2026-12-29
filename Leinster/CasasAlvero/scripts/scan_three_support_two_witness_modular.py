#!/usr/bin/env python3
"""Certified modular scan for the three-support/two-witness Casas–Alvero stratum.

For each support {a,b,c} and each of the three normalized assignments of
exactly two nonzero witnesses, the script builds Phi_1(lambda)=G(1) and
Phi_2(lambda)=G(lambda) directly from the triangular Hasse-derivative
recurrence.  It then seeks a prime p for which the primitive reductions
have gcd 1 and p divides neither leading coefficient.

Such a prime is an exact certificate that gcd_Q[lambda](Phi_1,Phi_2)=1:
by Gauss's lemma, any common factor over Q would have a primitive integer
representative whose degree survives reduction modulo every prime that
does not divide the leading coefficients of Phi_1 and Phi_2.

No floating-point arithmetic or third-party package is used.  This is a
finite scan, not an all-degree proof of the Casas–Alvero conjecture.
"""

from __future__ import annotations

import argparse
from collections import Counter
from functools import reduce
from itertools import combinations
from math import comb, gcd

PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131,
)
ASSIGNMENTS = ((0, 1), (1, 0), (1, 1))


def trim(poly: list[int]) -> list[int]:
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add_at(poly: list[int], degree: int, value: int) -> None:
    while len(poly) <= degree:
        poly.append(0)
    poly[degree] += value


def add_shifted(
    target: list[int], source: list[int], shift: int, scale: int
) -> None:
    for degree, coefficient in enumerate(source):
        if coefficient:
            add_at(target, degree + shift, scale * coefficient)


def primitive_part(poly: list[int]) -> list[int]:
    """Return the primitive associate with positive leading coefficient."""
    poly = trim(poly[:])
    content = reduce(gcd, (abs(value) for value in poly), 0)
    if content == 0:
        return [0]
    result = [value // content for value in poly]
    if result[-1] < 0:
        result = [-value for value in result]
    return trim(result)


def equations_from_recurrence(
    degree: int,
    support: tuple[int, int, int],
    assignment: tuple[int, int],
) -> tuple[list[int], list[int]]:
    """Return primitive coefficient lists for Phi_1 and Phi_2.

    Coefficient lists are in ascending degree order.  The assignment entries
    are 0 for witness 1 and 1 for witness lambda.  The first support index
    always has witness 1.
    """
    a, b, c = support
    witness_b, witness_c = assignment
    shift_b = 0 if witness_b == 0 else 1
    shift_c = 0 if witness_c == 0 else 1

    # a_a = -binom(d,a), since theta_a = 1.
    a_a = -comb(degree, a)

    # a_b = -binom(d,b) theta_b^b
    #       -binom(d-a,b-a) a_a theta_b^(b-a).
    a_b = [0]
    add_at(a_b, shift_b * b, -comb(degree, b))
    add_at(
        a_b,
        shift_b * (b - a),
        -comb(degree - a, b - a) * a_a,
    )
    trim(a_b)

    # a_c = -binom(d,c) theta_c^c
    #       -binom(d-a,c-a) a_a theta_c^(c-a)
    #       -binom(d-b,c-b) a_b theta_c^(c-b).
    a_c = [0]
    add_at(a_c, shift_c * c, -comb(degree, c))
    add_at(
        a_c,
        shift_c * (c - a),
        -comb(degree - a, c - a) * a_a,
    )
    add_shifted(
        a_c,
        a_b,
        shift_c * (c - b),
        -comb(degree - b, c - b),
    )
    trim(a_c)

    # G(z) = z^c + a_a z^(c-a) + a_b z^(c-b) + a_c.
    phi_1 = [0]
    add_at(phi_1, 0, 1 + a_a)
    add_shifted(phi_1, a_b, 0, 1)
    add_shifted(phi_1, a_c, 0, 1)

    phi_2 = [0]
    add_at(phi_2, c, 1)
    add_at(phi_2, c - a, a_a)
    add_shifted(phi_2, a_b, c - b, 1)
    add_shifted(phi_2, a_c, 0, 1)

    return primitive_part(phi_1), primitive_part(phi_2)


def remainder_mod(
    dividend: list[int], divisor: list[int], prime: int
) -> list[int]:
    """Polynomial remainder over F_prime, coefficients in ascending order."""
    remainder = [value % prime for value in dividend]
    divisor = [value % prime for value in divisor]
    trim(remainder)
    trim(divisor)
    inverse_leading = pow(divisor[-1], -1, prime)

    while len(remainder) >= len(divisor) and remainder != [0]:
        shift = len(remainder) - len(divisor)
        quotient_coefficient = remainder[-1] * inverse_leading % prime
        for index, coefficient in enumerate(divisor):
            position = shift + index
            remainder[position] = (
                remainder[position] - quotient_coefficient * coefficient
            ) % prime
        trim(remainder)
    return remainder


def gcd_degree_mod(
    left: list[int], right: list[int], prime: int
) -> int:
    """Degree of the polynomial gcd over F_prime."""
    left = [value % prime for value in left]
    right = [value % prime for value in right]
    trim(left)
    trim(right)
    while right != [0]:
        left, right = right, remainder_mod(left, right, prime)
    return len(trim(left)) - 1


def modular_certificate(
    phi_1: list[int], phi_2: list[int]
) -> int | None:
    """Find p with gcd(phi_1 mod p, phi_2 mod p)=1 and preserved degrees."""
    for prime in PRIMES:
        if phi_1[-1] % prime == 0 or phi_2[-1] % prime == 0:
            continue
        if gcd_degree_mod(phi_1, phi_2, prime) == 0:
            return prime
    return None


def scan(
    min_degree: int, max_degree: int, verbose: bool = False
) -> tuple[int, Counter[int], list[tuple]]:
    checked = 0
    prime_counts: Counter[int] = Counter()
    failures = []

    for degree in range(min_degree, max_degree + 1):
        degree_checked = 0
        degree_failures = 0
        for support in combinations(range(2, degree), 3):
            for assignment in ASSIGNMENTS:
                phi_1, phi_2 = equations_from_recurrence(
                    degree, support, assignment
                )
                prime = modular_certificate(phi_1, phi_2)
                checked += 1
                degree_checked += 1
                if prime is None:
                    degree_failures += 1
                    failures.append((degree, support, assignment))
                else:
                    prime_counts[prime] += 1
        if verbose:
            print(
                f"d={degree}: {degree_checked} cases, "
                f"uncertified={degree_failures}",
                flush=True,
            )

    return checked, prime_counts, failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-degree", type=int, default=5)
    parser.add_argument("--max-degree", type=int, default=50)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    if args.min_degree < 5:
        parser.error("--min-degree must be at least 5")
    if args.max_degree < args.min_degree:
        parser.error("--max-degree must be >= --min-degree")

    checked, prime_counts, failures = scan(
        args.min_degree, args.max_degree, args.verbose
    )
    print(
        f"degrees {args.min_degree}..{args.max_degree}: "
        f"{checked} support/assignment cases; "
        f"{len(failures)} uncertified"
    )
    print("certificate primes:", dict(sorted(prime_counts.items())))

    if failures:
        for degree, support, assignment in failures[:20]:
            print(
                f"NO MODULAR CERTIFICATE: d={degree}, S={support}, "
                f"assignment={assignment}"
            )
        return 1

    print("ALL CASES HAVE EXACT MODULAR COPRIMALITY CERTIFICATES")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
