#!/usr/bin/env python3
"""Exact degree-20 scan: support size four, exactly two nonzero witnesses.

For each support {a,b,c,d} in {2,...,19}, normalize theta_a = 1.
The other three witnesses are chosen from {1, lambda}, with at least one
equal to lambda. The Hasse-derivative equations determine all four
coefficients triangularly. The two witness values must also be roots of f,
giving two polynomials in lambda.

The script verifies that these two polynomials have gcd 1 over QQ and
records a small-prime coprimality certificate for every case. No numerical
root finding is used.

Requires SymPy 1.14.0.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path

import sympy as sp

DEGREE = 20
SUPPORT_INDICES = range(2, DEGREE)
CERTIFICATE_PRIMES = (1009, 1013)
LAMBDA = sp.Symbol("lambda")


def trim(poly: list[int]) -> list[int]:
    """Remove trailing zero coefficients; coefficients are low-to-high."""
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add_poly(left: list[int], right: list[int]) -> list[int]:
    out = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    return trim(out)


def scale_poly(poly: list[int], scalar: int) -> list[int]:
    return trim([scalar * coefficient for coefficient in poly])


def shift_poly(poly: list[int], amount: int) -> list[int]:
    return trim([0] * amount + list(poly))


def build_coefficients(
    support: tuple[int, int, int, int],
    assignment_mask: int,
) -> dict[int, list[int]]:
    """Return the supported coefficients as polynomials in lambda.

    The first witness is 1. For each later support index, the corresponding
    bit of assignment_mask is 0 for witness 1 and 1 for witness lambda.
    The mask is nonzero, so exactly two distinct witness values occur.
    """
    if len(support) != 4:
        raise ValueError("support must contain exactly four indices")
    if not 1 <= assignment_mask < (1 << 3):
        raise ValueError("assignment_mask must be in {1,...,7}")

    coefficients: dict[int, list[int]] = {0: [1]}
    for position, m in enumerate(support):
        use_lambda = position > 0 and bool(
            assignment_mask & (1 << (position - 1))
        )
        recurrence_sum = [0]
        for j, a_j in coefficients.items():
            if j >= m:
                continue
            term = scale_poly(a_j, comb(DEGREE - j, m - j))
            if use_lambda:
                term = shift_poly(term, m - j)
            recurrence_sum = add_poly(recurrence_sum, term)
        coefficients[m] = scale_poly(recurrence_sum, -1)

    return coefficients


def root_equations(
    support: tuple[int, int, int, int],
    coefficients: dict[int, list[int]],
) -> tuple[list[int], list[int]]:
    """Return G(1) and G(lambda), where f(z)=z^(20-d)G(z)."""
    d = support[-1]
    at_one = [1]
    at_lambda = shift_poly([1], d)
    for m in support:
        at_one = add_poly(at_one, coefficients[m])
        at_lambda = add_poly(
            at_lambda, shift_poly(coefficients[m], d - m)
        )
    return at_one, at_lambda


def as_rational_poly(coefficients: list[int]) -> sp.Poly:
    return sp.Poly.from_list(
        list(reversed(coefficients)), gens=LAMBDA, domain=sp.QQ
    )


def find_modular_certificate(
    phi_one: list[int],
    phi_lambda: list[int],
) -> int | None:
    """Find p with degree-preserving reductions and gcd 1 in F_p[lambda]."""
    for prime in CERTIFICATE_PRIMES:
        # These checks ensure neither polynomial loses degree modulo p.
        if phi_one[-1] % prime == 0 or phi_lambda[-1] % prime == 0:
            continue
        first_mod = sp.Poly.from_list(
            list(reversed(phi_one)), gens=LAMBDA, modulus=prime
        )
        second_mod = sp.Poly.from_list(
            list(reversed(phi_lambda)), gens=LAMBDA, modulus=prime
        )
        common_mod = sp.gcd(first_mod, second_mod)
        if not common_mod.is_zero and common_mod.degree() == 0:
            return prime
    return None


def scan(csv_path: Path | None = None) -> tuple[int, Counter[int]]:
    rows: list[dict[str, int | str]] = []
    prime_counts: Counter[int] = Counter()
    support_count = 0
    case_count = 0

    for support in combinations(SUPPORT_INDICES, 4):
        support_count += 1
        support_tuple = tuple(support)
        for mask in range(1, 1 << 3):
            coefficients = build_coefficients(support_tuple, mask)
            phi_one, phi_lambda = root_equations(
                support_tuple, coefficients
            )

            # The polynomials are integral. A common complex root would
            # force a nonconstant gcd over QQ.
            first_q = as_rational_poly(phi_one)
            second_q = as_rational_poly(phi_lambda)
            if first_q.is_zero and second_q.is_zero:
                raise AssertionError(
                    f"both root equations vanish identically: {support_tuple}, {mask}"
                )
            common_q = sp.gcd(first_q, second_q)
            if common_q.is_zero or common_q.degree() > 0:
                raise AssertionError(
                    "unexpected positive-degree QQ gcd: "
                    f"support={support_tuple}, mask={mask}, gcd={common_q.as_expr()}"
                )

            prime = find_modular_certificate(phi_one, phi_lambda)
            if prime is None:
                raise AssertionError(
                    "no degree-preserving modular certificate: "
                    f"support={support_tuple}, mask={mask}"
                )

            prime_counts[prime] += 1
            case_count += 1
            rows.append(
                {
                    "support": ",".join(map(str, support_tuple)),
                    "assignment_mask": mask,
                    "witnesses": ",".join(
                        "lambda" if mask & (1 << i) else "1"
                        for i in range(3)
                    ) + ", with theta_a=1",
                    "degree_phi_one": first_q.degree(),
                    "degree_phi_lambda": second_q.degree(),
                    "degree_gcd_over_Q": common_q.degree(),
                    "certificate_prime": prime,
                    "degree_gcd_mod_prime": 0,
                }
            )

    expected_supports = 3060  # binomial(18,4)
    expected_cases = expected_supports * 7
    if support_count != expected_supports:
        raise AssertionError(
            f"enumerated {support_count} supports, expected {expected_supports}"
        )
    if case_count != expected_cases:
        raise AssertionError(
            f"enumerated {case_count} assignments, expected {expected_cases}"
        )
    if dict(prime_counts) != {1009: 21354, 1013: 66}:
        raise AssertionError(f"unexpected certificate distribution: {prime_counts}")

    if csv_path is not None:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    return case_count, prime_counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--csv",
        type=Path,
        help="optional path for the 21,420-row exact certificate table",
    )
    args = parser.parse_args()

    case_count, prime_counts = scan(args.csv)
    print("degree 20, support size 4, exactly two distinct nonzero witnesses")
    print("support quadruples: 3060")
    print(f"witness assignments checked: {case_count}")
    print("positive-degree gcds over QQ: 0")
    print(
        "modular certificates: "
        + ", ".join(
            f"p={prime}: {count}" for prime, count in sorted(prime_counts.items())
        )
    )
    if args.csv is not None:
        print(f"wrote certificate table: {args.csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
