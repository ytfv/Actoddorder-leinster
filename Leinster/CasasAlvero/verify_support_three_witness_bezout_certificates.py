#!/usr/bin/env python3
"""Independent checker for support-three finite-field Bezout certificates.

This verifier uses only the Python standard library. It does not run
Buchberger or trust a reported Groebner basis. For every record it rebuilds
the three integer-polynomial root equations from the degree-20 triangular
recurrence, reduces them modulo the recorded prime, and checks directly that
the supplied multipliers give 1.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
from collections import Counter
from pathlib import Path

DEGREE = 20
PRIMES = (5, 2, 3, 11, 13)
EXPECTED_PRIME_COUNTS = {5: 665, 2: 118, 3: 2, 11: 25, 13: 6}
ASSIGNMENTS = tuple(itertools.permutations((1, 2, 3)))
ZERO = (0, 0)
Polynomial = dict[tuple[int, int], int]


def add_polynomials(a: Polynomial, b: Polynomial, p: int) -> Polynomial:
    result = dict(a)
    for monomial, coefficient in b.items():
        value = (result.get(monomial, 0) + coefficient) % p
        if value:
            result[monomial] = value
        else:
            result.pop(monomial, None)
    return result


def multiply_polynomials(a: Polynomial, b: Polynomial, p: int) -> Polynomial:
    result: Polynomial = {}
    for (ax, ay), ac in a.items():
        for (bx, by), bc in b.items():
            monomial = (ax + bx, ay + by)
            result[monomial] = (result.get(monomial, 0) + ac * bc) % p
    return {m: c for m, c in result.items() if c % p}


def multiply_by_root_power(
    poly: Polynomial, label: int, power: int, scalar: int, p: int
) -> Polynomial:
    scalar %= p
    if not scalar or not poly:
        return {}
    if label == 1:
        shift = ZERO
    elif label == 2:
        shift = (power, 0)
    elif label == 3:
        shift = (0, power)
    else:
        raise ValueError(f"unknown witness label {label}")
    return {
        (m[0] + shift[0], m[1] + shift[1]): c * scalar % p
        for m, c in poly.items()
        if c * scalar % p
    }


def build_equations(
    support: tuple[int, int, int],
    assignment: tuple[int, int, int],
    p: int,
) -> list[Polynomial]:
    """Rebuild f(1), f(u), f(v) directly over F_p."""
    from math import comb

    coefficients: dict[int, Polynomial] = {0: {ZERO: 1}}
    for m_k, witness_label in zip(support, assignment):
        new_coefficient: Polynomial = {}
        for m_i, old_coefficient in coefficients.items():
            factor = (-comb(DEGREE - m_i, m_k - m_i)) % p
            term = multiply_by_root_power(
                old_coefficient, witness_label, m_k - m_i, factor, p
            )
            new_coefficient = add_polynomials(new_coefficient, term, p)
        coefficients[m_k] = new_coefficient

    equations: list[Polynomial] = []
    for root_label in (1, 2, 3):
        value: Polynomial = {}
        for m_i, coefficient in coefficients.items():
            term = multiply_by_root_power(
                coefficient, root_label, DEGREE - m_i, 1, p
            )
            value = add_polynomials(value, term, p)
        equations.append(value)
    return equations


def parse_polynomial(terms: object, p: int) -> Polynomial:
    if not isinstance(terms, list):
        raise ValueError("a multiplier must be a list of [u_exp,v_exp,coefficient]")
    result: Polynomial = {}
    for term in terms:
        if not isinstance(term, list) or len(term) != 3:
            raise ValueError(f"malformed polynomial term {term!r}")
        u_exp, v_exp, coefficient = term
        if not all(isinstance(x, int) for x in term):
            raise ValueError(f"non-integer polynomial term {term!r}")
        if u_exp < 0 or v_exp < 0 or not 0 < coefficient < p:
            raise ValueError(f"out-of-range polynomial term {term!r} for F_{p}")
        monomial = (u_exp, v_exp)
        if monomial in result:
            raise ValueError(f"duplicate monomial {monomial}")
        result[monomial] = coefficient
    return result


def verify_identity(
    equations: list[Polynomial],
    multipliers: list[Polynomial],
    p: int,
) -> bool:
    if len(equations) != 3 or len(multipliers) != 3:
        return False
    total: Polynomial = {}
    for multiplier, equation in zip(multipliers, equations):
        total = add_polynomials(
            total, multiply_polynomials(multiplier, equation, p), p
        )
    return total == {ZERO: 1}


def read_prime_table(path: Path) -> dict[tuple[int, int, int], int]:
    table: dict[tuple[int, int, int], int] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            support = (int(row["m1"]), int(row["m2"]), int(row["m3"]))
            prime = int(row["prime"])
            if not (2 <= support[0] < support[1] < support[2] <= 19):
                raise ValueError(f"invalid support {support}")
            if prime not in PRIMES or support in table:
                raise ValueError(f"invalid prime or duplicate support {support}")
            table[support] = prime
    expected = set(itertools.combinations(range(2, 20), 3))
    if set(table) != expected:
        raise ValueError("prime table does not contain exactly all 816 supports")
    counts = dict(Counter(table.values()))
    if counts != EXPECTED_PRIME_COUNTS:
        raise ValueError(f"prime-table counts {counts} do not match expected counts")
    return table


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--prime-table",
        type=Path,
        default=Path("support_three_witness_prime_table.csv"),
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("support_three_witness_bezout_certificates.jsonl"),
    )
    args = parser.parse_args()

    prime_table = read_prime_table(args.prime_table)
    expected = {
        (support, prime, assignment)
        for support, prime in prime_table.items()
        for assignment in ASSIGNMENTS
    }
    seen: set[tuple[tuple[int, int, int], int, tuple[int, int, int]]] = set()
    checked = 0

    with args.input.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            record = json.loads(line)
            support = tuple(record["support"])
            prime = int(record["prime"])
            assignment = tuple(record["assignment"])
            key = (support, prime, assignment)
            if key not in expected:
                raise ValueError(f"unexpected record at line {line_number}: {key}")
            if key in seen:
                raise ValueError(f"duplicate record at line {line_number}: {key}")

            equations = build_equations(support, assignment, prime)
            multipliers = [
                parse_polynomial(poly_terms, prime)
                for poly_terms in record["multipliers"]
            ]
            if not verify_identity(equations, multipliers, prime):
                raise ArithmeticError(
                    f"Bezout identity failed at line {line_number}: {key}"
                )
            seen.add(key)
            checked += 1

    missing = expected - seen
    if missing:
        raise ValueError(
            f"certificate file is incomplete: {len(missing)} missing systems; "
            f"first missing={next(iter(missing))}"
        )
    if checked != 816 * 6:
        raise AssertionError(f"checked {checked} records, expected 4896")

    print(
        f"PASS: independently verified {checked} Bezout identities "
        "over the stated finite fields",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
