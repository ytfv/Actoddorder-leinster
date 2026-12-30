#!/usr/bin/env python3
"""Small independent verifier for support-three Bezout certificates.

This file uses only the Python standard library. It reconstructs each
two-variable witness system independently, then checks the supplied identity
q_1*F_1 + q_2*F_2 + q_3*F_3 = 1 coefficient-by-coefficient modulo p.

It does not invoke SymPy, Gröbner bases, resultants, or the certificate
generator. The CSV and JSONL files together cover all 816 supports and six
witness assignments per support.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
from pathlib import Path
from typing import TypeAlias

Monomial: TypeAlias = tuple[int, int]
Poly: TypeAlias = dict[Monomial, int]

DEGREE = 20
ASSIGNMENTS = tuple(itertools.permutations((1, 2, 3)))


def normalise(poly: Poly, prime: int) -> Poly:
    return {m: c % prime for m, c in poly.items() if c % prime}


def add(a: Poly, b: Poly, prime: int) -> Poly:
    result = dict(a)
    for monomial, coefficient in b.items():
        result[monomial] = result.get(monomial, 0) + coefficient
    return normalise(result, prime)


def scalar_multiply(poly: Poly, scalar: int, prime: int) -> Poly:
    return normalise({m: scalar * c for m, c in poly.items()}, prime)


def multiply(a: Poly, b: Poly, prime: int) -> Poly:
    result: Poly = {}
    for (i, j), first in a.items():
        for (k, ell), second in b.items():
            monomial = (i + k, j + ell)
            result[monomial] = result.get(monomial, 0) + first * second
    return normalise(result, prime)


def power(poly: Poly, exponent: int, prime: int) -> Poly:
    result: Poly = {(0, 0): 1}
    base = dict(poly)
    n = exponent
    while n:
        if n & 1:
            result = multiply(result, base, prime)
        n >>= 1
        if n:
            base = multiply(base, base, prime)
    return result


def witness_polynomials(
    support: tuple[int, int, int],
    assignment: tuple[int, int, int],
    prime: int,
) -> tuple[Poly, Poly, Poly]:
    """Rebuild root equations using generic sparse-polynomial arithmetic."""
    one: Poly = {(0, 0): 1}
    u: Poly = {(1, 0): 1}
    v: Poly = {(0, 1): 1}
    roots = {1: one, 2: u, 3: v}
    coeffs: dict[int, Poly] = {0: one}

    for deficiency, label in zip(support, assignment):
        root = roots[label]
        derivative_value: Poly = {}
        for earlier_deficiency, earlier_coefficient in coeffs.items():
            binomial = math.comb(
                DEGREE - earlier_deficiency,
                deficiency - earlier_deficiency,
            )
            term = multiply(
                earlier_coefficient,
                power(root, deficiency - earlier_deficiency, prime),
                prime,
            )
            derivative_value = add(
                derivative_value,
                scalar_multiply(term, binomial, prime),
                prime,
            )
        coeffs[deficiency] = scalar_multiply(
            derivative_value, -1, prime
        )

    values: list[Poly] = []
    for label in (1, 2, 3):
        root_value: Poly = {}
        for deficiency, coefficient in coeffs.items():
            term = multiply(
                coefficient,
                power(roots[label], DEGREE - deficiency, prime),
                prime,
            )
            root_value = add(root_value, term, prime)
        values.append(root_value)

    return tuple(values)  # type: ignore[return-value]


def decode_polynomial(raw: list[list[int]], prime: int) -> Poly:
    result: Poly = {}
    for term in raw:
        if len(term) != 3:
            raise ValueError("each certificate term must be [u_exp,v_exp,coeff]")
        u_exp, v_exp, coefficient = (int(value) for value in term)
        if u_exp < 0 or v_exp < 0:
            raise ValueError("negative monomial exponent")
        if not 0 <= coefficient < prime:
            raise ValueError("certificate coefficient is not canonical modulo p")
        monomial = (u_exp, v_exp)
        result[monomial] = (result.get(monomial, 0) + coefficient) % prime
    return normalise(result, prime)


def check_identity(
    support: tuple[int, int, int],
    prime: int,
    assignment: tuple[int, int, int],
    raw_multipliers: list[list[list[int]]],
) -> bool:
    if len(raw_multipliers) != 3:
        return False
    equations = witness_polynomials(support, assignment, prime)
    multipliers = [
        decode_polynomial(raw, prime) for raw in raw_multipliers
    ]
    total: Poly = {}
    for multiplier, equation in zip(multipliers, equations):
        total = add(total, multiply(multiplier, equation, prime), prime)
    return total == {(0, 0): 1}


def is_prime(value: int) -> bool:
    """Check primality using trial division; the verifier needs a field modulus."""
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def read_table(path: Path) -> dict[tuple[int, int, int], int]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    supports = list(itertools.combinations(range(2, DEGREE), 3))
    actual = [
        (int(row["m1"]), int(row["m2"]), int(row["m3"])) for row in rows
    ]
    if actual != supports:
        raise ValueError("prime table must contain every support once in order")
    table = {
        (int(row["m1"]), int(row["m2"]), int(row["m3"])): int(row["prime"])
        for row in rows
    }
    for support, prime in table.items():
        if not is_prime(prime):
            raise ValueError(
                f"modulus {prime} for support {support} is not prime; "
                "the certificate must be checked over a finite field"
            )
    return table


def verify_all(table_path: Path, certificate_path: Path) -> int:
    prime_by_support = read_table(table_path)
    expected = {
        (support, prime, assignment)
        for support, prime in prime_by_support.items()
        for assignment in ASSIGNMENTS
    }
    seen: set[tuple[tuple[int, int, int], int, tuple[int, int, int]]] = set()

    with certificate_path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            record = json.loads(line)
            support = tuple(int(x) for x in record["support"])
            assignment = tuple(int(x) for x in record["assignment"])
            prime = int(record["prime"])
            if len(support) != 3 or len(assignment) != 3:
                raise ValueError(f"bad support/assignment on line {line_number}")
            key = (support, prime, assignment)
            if key not in expected:
                raise ValueError(f"unexpected system on certificate line {line_number}")
            if key in seen:
                raise ValueError(f"duplicate system on certificate line {line_number}")
            if not check_identity(
                support, prime, assignment, record["q"]
            ):
                raise ValueError(
                    f"invalid Bezout identity on line {line_number}: "
                    f"support={support}, p={prime}, assignment={assignment}"
                )
            seen.add(key)
            if len(seen) % 500 == 0:
                print(f"independently checked {len(seen)}/4896 identities")

    if seen != expected:
        missing = expected - seen
        raise ValueError(
            f"certificate coverage incomplete: {len(missing)} systems missing; "
            f"first missing={next(iter(missing), None)}"
        )

    print(
        "PASS: independently verified all 4896 Bezout identities "
        "over the recorded finite fields."
    )
    return len(seen)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, required=True)
    parser.add_argument("--certificates", type=Path, required=True)
    args = parser.parse_args()
    verify_all(args.table, args.certificates)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
