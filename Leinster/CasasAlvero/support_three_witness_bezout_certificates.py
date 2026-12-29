#!/usr/bin/env python3
"""Generate explicit finite-field Bezout certificates for the degree-20 support-three sweep.

The input CSV records a prime p for each support S={m1,m2,m3}. For each of
the six bijections sigma from the three active Hasse orders to the witnesses
1,u,v, this script constructs F1,F2,F3 in F_p[u,v] and finds explicit
multipliers A1,A2,A3 such that

    A1*F1 + A2*F2 + A3*F3 = 1  in F_p[u,v].

The Groebner/Buchberger implementation below is intentionally small and
uses only the Python standard library. Every returned identity is checked
again by direct polynomial multiplication before it is written.

This is a certificate generator, not a proof assistant. The separate
verify_support_three_witness_bezout_certificates.py script checks the
resulting JSONL file without running Buchberger.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
from collections import Counter
from math import comb
from pathlib import Path

DEGREE = 20
PRIMES = (5, 2, 3, 11, 13)
EXPECTED_PRIME_COUNTS = {5: 665, 2: 118, 3: 2, 11: 25, 13: 6}
PERMUTATIONS = tuple(itertools.permutations((1, 2, 3)))
ZERO = (0, 0)
Polynomial = dict[tuple[int, int], int]


def clean(poly: Polynomial, prime: int) -> Polynomial:
    return {m: c % prime for m, c in poly.items() if c % prime}


def add(left: Polynomial, right: Polynomial, prime: int) -> Polynomial:
    result = left.copy()
    for monomial, coefficient in right.items():
        value = (result.get(monomial, 0) + coefficient) % prime
        if value:
            result[monomial] = value
        else:
            result.pop(monomial, None)
    return result


def monomial_multiple(
    poly: Polynomial,
    shift: tuple[int, int],
    scalar: int,
    prime: int,
) -> Polynomial:
    scalar %= prime
    if not scalar:
        return {}
    return {
        (m[0] + shift[0], m[1] + shift[1]): (c * scalar) % prime
        for m, c in poly.items()
        if (c * scalar) % prime
    }


def multiply(left: Polynomial, right: Polynomial, prime: int) -> Polynomial:
    result: Polynomial = {}
    for a, ca in left.items():
        for b, cb in right.items():
            monomial = (a[0] + b[0], a[1] + b[1])
            result[monomial] = (result.get(monomial, 0) + ca * cb) % prime
    return clean(result, prime)


def subtract_multiple(
    left: Polynomial,
    right: Polynomial,
    shift: tuple[int, int],
    scalar: int,
    prime: int,
) -> Polynomial:
    return add(left, monomial_multiple(right, shift, -scalar, prime), prime)


def leading_monomial(poly: Polynomial) -> tuple[int, int]:
    """Graded reverse lexicographic order u > v, in two variables."""
    if not poly:
        raise ValueError("zero polynomial has no leading monomial")
    return max(poly, key=lambda m: (m[0] + m[1], -m[1], -m[0]))


def monomial_divides(divisor: tuple[int, int], dividend: tuple[int, int]) -> bool:
    return divisor[0] <= dividend[0] and divisor[1] <= dividend[1]


def monomial_quotient(
    dividend: tuple[int, int], divisor: tuple[int, int]
) -> tuple[int, int]:
    return (dividend[0] - divisor[0], dividend[1] - divisor[1])


def monomial_lcm(
    left: tuple[int, int], right: tuple[int, int]
) -> tuple[int, int]:
    return (max(left[0], right[0]), max(left[1], right[1]))


def vector_add(
    left: list[Polynomial], right: list[Polynomial], prime: int
) -> list[Polynomial]:
    return [add(a, b, prime) for a, b in zip(left, right)]


def vector_subtract_multiple(
    left: list[Polynomial],
    right: list[Polynomial],
    shift: tuple[int, int],
    scalar: int,
    prime: int,
) -> list[Polynomial]:
    return [
        subtract_multiple(a, b, shift, scalar, prime)
        for a, b in zip(left, right)
    ]


def vector_monomial_multiple(
    vector: list[Polynomial],
    shift: tuple[int, int],
    scalar: int,
    prime: int,
) -> list[Polynomial]:
    return [monomial_multiple(poly, shift, scalar, prime) for poly in vector]


def root_exponent(label: int, power: int) -> tuple[int, int]:
    """Exponent vector of 1^power, u^power, or v^power."""
    if label == 1:
        return ZERO
    if label == 2:
        return (power, 0)
    if label == 3:
        return (0, power)
    raise ValueError(f"unknown witness label {label}")


def scenario_generators(
    support: tuple[int, int, int],
    assignment: tuple[int, int, int],
    prime: int,
) -> list[Polynomial]:
    """Construct f(1), f(u), f(v) from the triangular Hasse recurrence."""
    coefficients: dict[int, Polynomial] = {0: {ZERO: 1}}

    for m_k, witness_label in zip(support, assignment):
        current: Polynomial = {}
        for m_i, coefficient in coefficients.items():
            binomial = _binomial_mod(DEGREE - m_i, m_k - m_i, prime)
            current = add(
                current,
                monomial_multiple(
                    coefficient,
                    root_exponent(witness_label, m_k - m_i),
                    -binomial,
                    prime,
                ),
                prime,
            )
        coefficients[m_k] = current

    equations: list[Polynomial] = []
    for root_label in (1, 2, 3):
        value: Polynomial = {}
        for m_i, coefficient in coefficients.items():
            value = add(
                value,
                monomial_multiple(
                    coefficient,
                    root_exponent(root_label, DEGREE - m_i),
                    1,
                    prime,
                ),
                prime,
            )
        equations.append(value)
    return equations


def _binomial_mod(n: int, k: int, prime: int) -> int:
    return comb(n, k) % prime


def reduce_with_representation(
    polynomial: Polynomial,
    representation: list[Polynomial],
    basis: list[tuple[Polynomial, list[Polynomial]]],
    prime: int,
) -> tuple[Polynomial, list[Polynomial]]:
    """Multivariate division, tracking the expression in original generators."""
    work = polynomial.copy()
    expression = [part.copy() for part in representation]
    remainder: Polynomial = {}

    while work:
        monomial = leading_monomial(work)
        coefficient = work[monomial]
        reducer = None
        for basis_poly, basis_expression in basis:
            basis_lm = leading_monomial(basis_poly)
            if monomial_divides(basis_lm, monomial):
                reducer = (basis_poly, basis_expression, basis_lm)
                break

        if reducer is None:
            remainder[monomial] = coefficient
            del work[monomial]
            continue

        basis_poly, basis_expression, basis_lm = reducer
        shift = monomial_quotient(monomial, basis_lm)
        scalar = coefficient * pow(basis_poly[basis_lm], -1, prime) % prime
        work = subtract_multiple(work, basis_poly, shift, scalar, prime)
        expression = vector_subtract_multiple(
            expression, basis_expression, shift, scalar, prime
        )

    return remainder, expression


def bezout_certificate(
    generators: list[Polynomial],
    prime: int,
    pair_limit: int = 50000,
) -> list[Polynomial] | None:
    """Buchberger's algorithm with representations; return A_i with sum A_i F_i=1."""
    number_of_generators = len(generators)
    basis: list[tuple[Polynomial, list[Polynomial]]] = []

    for index, original in enumerate(generators):
        polynomial = clean(original, prime)
        if not polynomial:
            continue
        lm = leading_monomial(polynomial)
        scale = pow(polynomial[lm], -1, prime)
        polynomial = monomial_multiple(polynomial, ZERO, scale, prime)
        representation = [{} for _ in range(number_of_generators)]
        representation[index] = {ZERO: scale}
        if set(polynomial) == {ZERO}:
            return representation
        basis.append((polynomial, representation))

    if not basis:
        return None

    pairs = [(i, j) for j in range(len(basis)) for i in range(j)]
    pair_index = 0

    while pair_index < len(pairs):
        if pair_index >= pair_limit:
            raise RuntimeError(
                f"Buchberger pair limit {pair_limit} exceeded"
            )

        i, j = pairs[pair_index]
        pair_index += 1
        left, left_rep = basis[i]
        right, right_rep = basis[j]
        left_lm = leading_monomial(left)
        right_lm = leading_monomial(right)
        common = monomial_lcm(left_lm, right_lm)
        left_shift = monomial_quotient(common, left_lm)
        right_shift = monomial_quotient(common, right_lm)
        left_scale = pow(left[left_lm], -1, prime)
        right_scale = pow(right[right_lm], -1, prime)

        s_polynomial = add(
            monomial_multiple(left, left_shift, left_scale, prime),
            monomial_multiple(right, right_shift, -right_scale, prime),
            prime,
        )
        s_representation = vector_add(
            vector_monomial_multiple(
                left_rep, left_shift, left_scale, prime
            ),
            vector_monomial_multiple(
                right_rep, right_shift, -right_scale, prime
            ),
            prime,
        )

        remainder, remainder_rep = reduce_with_representation(
            s_polynomial, s_representation, basis, prime
        )
        if not remainder:
            continue

        remainder_lm = leading_monomial(remainder)
        normalize = pow(remainder[remainder_lm], -1, prime)
        remainder = monomial_multiple(remainder, ZERO, normalize, prime)
        remainder_rep = [
            monomial_multiple(part, ZERO, normalize, prime)
            for part in remainder_rep
        ]

        new_index = len(basis)
        basis.append((remainder, remainder_rep))
        pairs.extend((old_index, new_index) for old_index in range(new_index))

        if set(remainder) == {ZERO}:
            return remainder_rep

    return None


def verify_identity(
    generators: list[Polynomial],
    multipliers: list[Polynomial],
    prime: int,
) -> bool:
    total: Polynomial = {}
    for multiplier, generator in zip(multipliers, generators):
        total = add(total, multiply(multiplier, generator, prime), prime)
    return total == {ZERO: 1}


def serialize_polynomial(poly: Polynomial) -> list[list[int]]:
    return [
        [monomial[0], monomial[1], coefficient]
        for monomial, coefficient in sorted(poly.items())
    ]


def read_prime_table(path: Path) -> dict[tuple[int, int, int], int]:
    table: dict[tuple[int, int, int], int] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            support = (int(row["m1"]), int(row["m2"]), int(row["m3"]))
            prime = int(row["prime"])
            if not (2 <= support[0] < support[1] < support[2] <= 19):
                raise ValueError(f"invalid support row {support}")
            if prime not in PRIMES:
                raise ValueError(f"unexpected prime {prime} for {support}")
            if support in table:
                raise ValueError(f"duplicate support {support}")
            table[support] = prime

    expected = set(itertools.combinations(range(2, 20), 3))
    if set(table) != expected:
        missing = sorted(expected - set(table))
        extra = sorted(set(table) - expected)
        raise ValueError(
            f"prime table has wrong support set: missing={missing[:5]}, "
            f"extra={extra[:5]}"
        )
    counts = dict(Counter(table.values()))
    if counts != EXPECTED_PRIME_COUNTS:
        raise ValueError(
            f"unexpected prime counts {counts}; expected {EXPECTED_PRIME_COUNTS}"
        )
    return table


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--prime-table",
        type=Path,
        default=Path("support_three_witness_prime_table.csv"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("support_three_witness_bezout_certificates.jsonl"),
    )
    parser.add_argument(
        "--limit-supports",
        type=int,
        default=0,
        help="optional test limit; zero means all 816 supports",
    )
    parser.add_argument("--pair-limit", type=int, default=50000)
    args = parser.parse_args()

    table = read_prime_table(args.prime_table)
    supports = sorted(table)
    if args.limit_supports:
        if args.limit_supports < 1:
            raise ValueError("--limit-supports must be positive")
        supports = supports[: args.limit_supports]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    print(
        f"generating {len(supports) * len(PERMUTATIONS)} systems "
        f"for {len(supports)} supports",
        flush=True,
    )
    certificate_count = 0
    with args.output.open("w", encoding="utf-8", newline="") as handle:
        for support_index, support in enumerate(supports, start=1):
            prime = table[support]
            for assignment in PERMUTATIONS:
                generators = scenario_generators(support, assignment, prime)
                multipliers = bezout_certificate(
                    generators, prime, pair_limit=args.pair_limit
                )
                if multipliers is None:
                    raise ArithmeticError(
                        f"no unit-ideal certificate for {support}, "
                        f"p={prime}, assignment={assignment}"
                    )
                if not verify_identity(generators, multipliers, prime):
                    raise ArithmeticError(
                        f"internal Bezout verification failed for {support}, "
                        f"p={prime}, assignment={assignment}"
                    )

                record = {
                    "support": list(support),
                    "prime": prime,
                    "assignment": list(assignment),
                    "multipliers": [
                        serialize_polynomial(poly) for poly in multipliers
                    ],
                }
                handle.write(json.dumps(record, separators=(",", ":")) + "\n")
                certificate_count += 1

            if support_index % 100 == 0 or support_index == len(supports):
                print(
                    f"processed support {support_index} / {len(supports)}",
                    flush=True,
                )

    expected_count = len(supports) * len(PERMUTATIONS)
    if certificate_count != expected_count:
        raise AssertionError(
            f"wrote {certificate_count} certificates, expected {expected_count}"
        )
    print(
        f"PASS: wrote and internally checked {certificate_count} explicit "
        f"Bezout certificates for {len(supports)} supports to {args.output}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
