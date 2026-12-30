#!/usr/bin/env python3
"""Exact modular certificates for degree-20 support size four, two witnesses.

Only the Python standard library is used. For every four-element support and
all seven onto assignments to two nonzero witness roots (after normalizing
the first witness to 1), the Hasse-derivative recurrence determines the
supported coefficients as integer polynomials in lambda. The script builds
the necessary root equations G(1)=G(lambda)=0 and searches for a prime where
their reductions are coprime with both polynomial degrees preserved.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path

PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131,
)


def trim(poly: list[int]) -> list[int]:
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add_scaled_shifted(
    target: list[int], source: list[int], shift: int, scale: int
) -> None:
    if scale == 0:
        return
    while len(target) < len(source) + shift:
        target.append(0)
    for index, coefficient in enumerate(source):
        target[index + shift] += scale * coefficient
    trim(target)


def primitive_part(poly: list[int]) -> list[int]:
    poly = trim(poly[:])
    content = 0
    for coefficient in poly:
        content = gcd(content, abs(coefficient))
    if content == 0:
        return [0]
    result = [coefficient // content for coefficient in poly]
    if result[-1] < 0:
        result = [-coefficient for coefficient in result]
    return trim(result)


def equations_from_recurrence(
    degree: int,
    support: tuple[int, int, int, int],
    assignment: tuple[int, int, int],
) -> tuple[list[int], list[int]]:
    """Return primitive coefficient arrays for Phi_1 and Phi_lambda.

    A bit 0 assigns witness 1; a bit 1 assigns witness lambda. The first
    support index is assigned 1. At least one remaining bit is 1.
    Arrays are in ascending coefficient order.
    """
    witnesses = {support[0]: 0}
    witnesses.update({m: assignment[i] for i, m in enumerate(support[1:])})
    coefficients: dict[int, list[int]] = {0: [1]}

    for m in support:
        current = [0]
        for j, previous in coefficients.items():
            if j >= m:
                continue
            exponent = (m - j) if witnesses[m] else 0
            add_scaled_shifted(
                current,
                previous,
                exponent,
                -comb(degree - j, m - j),
            )
        coefficients[m] = trim(current)

    last = support[-1]
    phi_1 = [1]
    for m in support:
        add_scaled_shifted(phi_1, coefficients[m], 0, 1)

    phi_lambda = [0] * last + [1]
    for m in support:
        add_scaled_shifted(phi_lambda, coefficients[m], last - m, 1)

    return primitive_part(phi_1), primitive_part(phi_lambda)


def remainder_mod(
    dividend: list[int], divisor: list[int], prime: int
) -> list[int]:
    remainder = [coefficient % prime for coefficient in dividend]
    divisor = [coefficient % prime for coefficient in divisor]
    trim(remainder)
    trim(divisor)
    if divisor == [0]:
        raise ZeroDivisionError("polynomial division by zero")
    inverse_leading = pow(divisor[-1], -1, prime)

    while remainder != [0] and len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        quotient_coefficient = remainder[-1] * inverse_leading % prime
        for index, coefficient in enumerate(divisor):
            position = shift + index
            remainder[position] = (
                remainder[position] - quotient_coefficient * coefficient
            ) % prime
        trim(remainder)
    return remainder


def gcd_degree_mod(left: list[int], right: list[int], prime: int) -> int:
    left = [coefficient % prime for coefficient in left]
    right = [coefficient % prime for coefficient in right]
    trim(left)
    trim(right)
    while right != [0]:
        left, right = right, remainder_mod(left, right, prime)
    return len(trim(left)) - 1


def modular_certificate(
    phi_1: list[int], phi_lambda: list[int]
) -> tuple[int, int, int] | None:
    """Return (p, leading coefficients mod p) certifying gcd_Q=1."""
    if phi_1 == [0] or phi_lambda == [0]:
        return None
    for prime in PRIMES:
        lc_1 = phi_1[-1] % prime
        lc_2 = phi_lambda[-1] % prime
        if lc_1 == 0 or lc_2 == 0:
            continue
        if gcd_degree_mod(phi_1, phi_lambda, prime) == 0:
            return prime, lc_1, lc_2
    return None


def scan_degree20_support4(
    csv_path: Path | None = None,
) -> tuple[int, Counter[int], list[tuple]]:
    degree = 20
    checked = 0
    prime_counts: Counter[int] = Counter()
    failures: list[tuple] = []
    rows: list[dict[str, int | str]] = []

    for support in combinations(range(2, degree), 4):
        for tail in product((0, 1), repeat=3):
            if 1 not in tail:
                continue  # exactly two distinct nonzero witnesses
            phi_1, phi_lambda = equations_from_recurrence(
                degree, support, tail
            )
            certificate = modular_certificate(phi_1, phi_lambda)
            checked += 1
            if certificate is None:
                failures.append((support, tail, phi_1, phi_lambda))
                continue
            prime, lc_1, lc_2 = certificate
            prime_counts[prime] += 1
            rows.append({
                "degree": degree,
                "support": ",".join(map(str, support)),
                "witness_pattern": "1," + ",".join(map(str, tail)),
                "prime": prime,
                "phi1_degree": len(phi_1) - 1,
                "philambda_degree": len(phi_lambda) - 1,
                "phi1_lc_mod_prime": lc_1,
                "philambda_lc_mod_prime": lc_2,
                "phi1_coefficients_ascending": ";".join(map(str, phi_1)),
                "philambda_coefficients_ascending": ";".join(
                    map(str, phi_lambda)
                ),
            })

    if csv_path is not None:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        fieldnames = list(rows[0]) if rows else []
        with csv_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

    return checked, prime_counts, failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--csv", type=Path, help="optional file for all per-case certificates"
    )
    args = parser.parse_args()

    checked, counts, failures = scan_degree20_support4(args.csv)
    print("degree 20, support size 4, exactly two distinct nonzero witnesses")
    print(f"support/assignment cases: {checked}")
    print(f"certified: {sum(counts.values())}")
    print(f"uncertified: {len(failures)}")
    print("prime counts: " + ", ".join(
        f"{prime}: {counts[prime]}" for prime in sorted(counts)
    ))
    if counts:
        print(f"largest certificate prime: {max(counts)}")
    if args.csv is not None:
        print(f"wrote certificate table: {args.csv}")

    if failures:
        print("first unresolved cases:")
        for support, pattern, _, _ in failures[:20]:
            print(f"  S={support}, witness pattern=(1,{pattern})")
        return 1

    print("ALL 21,420 CASES HAVE EXACT MODULAR COPRIMALITY CERTIFICATES")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
