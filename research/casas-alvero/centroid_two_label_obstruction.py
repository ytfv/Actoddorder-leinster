#!/usr/bin/env python3
"""Exact regression for the centroid-plus-one-witness obstruction.

For each degree n and each assignment epsilon_j in {0,1}, this script builds
the affine coefficient system for

    f(x) = x**n + sum(c_k * x**(n-k), k=2,...,n-1),

with f(0)=f(1)=0, zero x**(n-1) coefficient (centroid 0), and
f**(j)(epsilon_j)=0 for every 1 <= j <= n-2.

All arithmetic is over Fraction.  Gauss-Jordan elimination returns a
certificate lambda for 0 = lambda*A and lambda*b != 0, proving that the
selected endpoint system is inconsistent.

The general theorem is proved by Rolle's theorem in the companion .md file.
This script checks the coefficient formulas and indexing for finite ranges.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import factorial
from typing import List, Optional, Sequence, Tuple


RationalMatrix = List[List[Fraction]]
Certificate = Tuple[Tuple[Fraction, ...], Fraction]


def falling_factorial(n: int, j: int) -> int:
    """Return n * (n-1) * ... * (n-j+1), with j=0 giving 1."""
    value = 1
    for offset in range(j):
        value *= n - offset
    return value


def build_system(n: int, mask: int) -> Tuple[RationalMatrix, List[Fraction]]:
    """Build A*c=b for the endpoint assignment encoded by mask.

    Unknowns are c_2,...,c_(n-1).  Bit j-1 equal to 1 means derivative
    order j is required to vanish at 0; bit 0 means it is required to
    vanish at 1.  The first equation is f(1)=0.
    """
    if n < 3:
        raise ValueError("degree must be at least 3")
    if not 0 <= mask < (1 << (n - 2)):
        raise ValueError("mask is outside the endpoint-assignment range")

    indices = list(range(2, n))
    matrix: RationalMatrix = []
    rhs: List[Fraction] = []

    # f(1)=0, with leading coefficient 1.
    matrix.append([Fraction(1) for _ in indices])
    rhs.append(Fraction(-1))

    for j in range(1, n - 1):
        at_zero = bool((mask >> (j - 1)) & 1)
        if at_zero:
            # At 0, only the x**j coefficient contributes to the j-th
            # derivative.  The leading x**n term contributes zero.
            row = [
                Fraction(factorial(j) if k == n - j else 0)
                for k in indices
            ]
            value = Fraction(0)
        else:
            # At 1, the j-th derivative of x**q is (q)_j.
            row = [Fraction(falling_factorial(n - k, j)) for k in indices]
            value = Fraction(-falling_factorial(n, j))

        matrix.append(row)
        rhs.append(value)

    return matrix, rhs


def inconsistency_certificate(
    matrix: Sequence[Sequence[Fraction]],
    rhs: Sequence[Fraction],
) -> Optional[Certificate]:
    """Return lambda with lambda*A=0 and lambda*b!=0, if inconsistent."""
    row_count = len(matrix)
    column_count = len(matrix[0]) if row_count else 0
    if len(rhs) != row_count:
        raise ValueError("matrix and right-hand side have different heights")

    augmented = [
        list(matrix[row]) + [Fraction(rhs[row])]
        for row in range(row_count)
    ]
    transform = [
        [Fraction(int(row == col)) for col in range(row_count)]
        for row in range(row_count)
    ]

    pivot_row = 0
    for column in range(column_count):
        pivot = next(
            (
                row
                for row in range(pivot_row, row_count)
                if augmented[row][column] != 0
            ),
            None,
        )
        if pivot is None:
            continue

        augmented[pivot_row], augmented[pivot] = (
            augmented[pivot],
            augmented[pivot_row],
        )
        transform[pivot_row], transform[pivot] = (
            transform[pivot],
            transform[pivot_row],
        )

        pivot_value = augmented[pivot_row][column]
        augmented[pivot_row] = [
            entry / pivot_value for entry in augmented[pivot_row]
        ]
        transform[pivot_row] = [
            entry / pivot_value for entry in transform[pivot_row]
        ]

        for row in range(row_count):
            if row == pivot_row:
                continue
            factor = augmented[row][column]
            if factor == 0:
                continue
            augmented[row] = [
                left - factor * right
                for left, right in zip(augmented[row], augmented[pivot_row])
            ]
            transform[row] = [
                left - factor * right
                for left, right in zip(transform[row], transform[pivot_row])
            ]

        pivot_row += 1
        if pivot_row == row_count:
            break

    for row in range(row_count):
        coefficient_part = augmented[row][:column_count]
        contradiction = augmented[row][column_count]
        if all(entry == 0 for entry in coefficient_part) and contradiction != 0:
            certificate = tuple(transform[row])

            # Independently check the returned row combination.
            for column in range(column_count):
                assert sum(
                    certificate[index] * matrix[index][column]
                    for index in range(row_count)
                ) == 0
            assert sum(
                certificate[index] * rhs[index]
                for index in range(row_count)
            ) == contradiction

            return certificate, contradiction

    return None


def certificate_for(n: int, mask: int) -> Optional[Certificate]:
    matrix, rhs = build_system(n, mask)
    return inconsistency_certificate(matrix, rhs)


def verify_degree(n: int) -> int:
    """Check every endpoint assignment in degree n; return case count."""
    cases = 1 << (n - 2)
    for mask in range(cases):
        certificate = certificate_for(n, mask)
        if certificate is None:
            raise AssertionError(
                f"endpoint system unexpectedly consistent: n={n}, mask={mask}"
            )
    return cases


def parse_certificate_spec(value: str) -> Tuple[int, int]:
    try:
        degree_text, mask_text = value.split(":", 1)
        return int(degree_text), int(mask_text)
    except (TypeError, ValueError) as exc:
        raise argparse.ArgumentTypeError(
            "certificate must have the form DEGREE:MASK"
        ) from exc


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-degree",
        type=int,
        default=12,
        help="check every assignment for degrees 3 through this value (default: 12)",
    )
    parser.add_argument(
        "--certificate",
        type=parse_certificate_spec,
        help="print one exact row-combination certificate for DEGREE:MASK",
    )
    args = parser.parse_args()

    if args.certificate is not None:
        degree, mask = args.certificate
        certificate = certificate_for(degree, mask)
        if certificate is None:
            raise SystemExit("selected system is consistent; no certificate")
        coefficients, contradiction = certificate
        print(f"degree={degree} mask={mask}")
        print("lambda =", [str(value) for value in coefficients])
        print("lambda dot rhs =", contradiction)
        raise SystemExit(0)

    if args.max_degree < 3:
        parser.error("--max-degree must be at least 3")

    total = 0
    for degree in range(3, args.max_degree + 1):
        cases = verify_degree(degree)
        total += cases
        print(f"degree {degree}: {cases} / {cases} endpoint systems inconsistent")
    print(f"PASS: {total} exact-rational systems checked")


if __name__ == "__main__":
    main()
