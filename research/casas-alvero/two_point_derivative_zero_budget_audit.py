#!/usr/bin/env python3
"""Exact finite audit for the two-point derivative-zero budget.

This script uses only the Python standard library. It checks:
  1. every square minor of the Pascal matrix [binom(k,j)] through a
     configurable degree, against the planar-path positivity criterion;
  2. every row/column submatrix for which |rows| > |old columns|, verifying
     that appending the degree-d column raises exact rational rank by one;
  3. all monic polynomials of degrees up to the limit with lower coefficients
     in {-1,0,1}, verifying the two-point zero budget at 0 and 1.

The all-degree theorem is proved in two_point_derivative_zero_budget.md.
These finite checks are indexing/regression tests, not an extrapolated proof.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial


def determinant_bareiss(matrix: list[list[int]]) -> int:
    """Return an exact integer determinant by fraction-free elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    if any(len(row) != n for row in a):
        raise ValueError("determinant requires a square matrix")

    sign = 1
    previous_pivot = 1
    for pivot_index in range(n - 1):
        pivot_row = next(
            (r for r in range(pivot_index, n) if a[r][pivot_index] != 0),
            None,
        )
        if pivot_row is None:
            return 0
        if pivot_row != pivot_index:
            a[pivot_index], a[pivot_row] = a[pivot_row], a[pivot_index]
            sign = -sign

        pivot = a[pivot_index][pivot_index]
        for r in range(pivot_index + 1, n):
            for c in range(pivot_index + 1, n):
                numerator = (
                    a[r][c] * pivot
                    - a[r][pivot_index] * a[pivot_index][c]
                )
                if numerator % previous_pivot:
                    raise ArithmeticError("Bareiss division was not exact")
                a[r][c] = numerator // previous_pivot
        for r in range(pivot_index + 1, n):
            a[r][pivot_index] = 0
        previous_pivot = pivot

    return sign * a[n - 1][n - 1]


def exact_rank(matrix: list[list[int]]) -> int:
    """Return matrix rank over Q by exact Gauss-Jordan elimination."""
    if not matrix:
        return 0
    if not matrix[0]:
        return 0

    a = [[Fraction(value) for value in row] for row in matrix]
    row_count = len(a)
    column_count = len(a[0])
    if any(len(row) != column_count for row in a):
        raise ValueError("matrix rows have inconsistent lengths")

    rank = 0
    column = 0
    while rank < row_count and column < column_count:
        pivot_row = next(
            (r for r in range(rank, row_count) if a[r][column] != 0),
            None,
        )
        if pivot_row is None:
            column += 1
            continue

        a[rank], a[pivot_row] = a[pivot_row], a[rank]
        pivot = a[rank][column]
        a[rank] = [entry / pivot for entry in a[rank]]

        for r in range(row_count):
            if r == rank:
                continue
            factor = a[r][column]
            if factor:
                a[r] = [
                    left - factor * right
                    for left, right in zip(a[r], a[rank])
                ]

        rank += 1
        column += 1

    return rank


def pascal_entry(column: int, row: int) -> int:
    """The coefficient of X**column in (d/dX)**row / row! at X=1."""
    return comb(column, row) if row <= column else 0


def audit_all_minors(max_degree: int) -> list[tuple[int, int]]:
    """Check every square Pascal minor for positivity iff r_i <= c_i."""
    records: list[tuple[int, int]] = []
    for degree in range(1, max_degree + 1):
        checked = 0
        for size in range(1, degree + 1):
            for rows in combinations(range(degree), size):
                for columns in combinations(range(degree + 1), size):
                    matrix = [
                        [pascal_entry(column, row) for column in columns]
                        for row in rows
                    ]
                    determinant = determinant_bareiss(matrix)
                    predicted_positive = all(
                        row <= column for row, column in zip(rows, columns)
                    )
                    if (determinant > 0) != predicted_positive:
                        raise AssertionError(
                            {
                                "degree": degree,
                                "rows": rows,
                                "columns": columns,
                                "determinant": determinant,
                                "predicted_positive": predicted_positive,
                            }
                        )
                    if determinant < 0:
                        raise AssertionError(
                            ("negative Pascal minor", degree, rows, columns)
                        )
                    checked += 1
        records.append((degree, checked))
    return records


def audit_column_augmentation(max_degree: int) -> list[tuple[int, int]]:
    """Check rank(P[B,C plus {d}]) = rank(P[B,C]) + 1 when |B|>|C|."""
    records: list[tuple[int, int]] = []
    for degree in range(1, max_degree + 1):
        checked = 0
        for row_mask in range(1 << degree):
            rows = [j for j in range(degree) if (row_mask >> j) & 1]
            for column_mask in range(1 << degree):
                old_columns = [
                    k for k in range(degree) if (column_mask >> k) & 1
                ]
                if len(rows) <= len(old_columns):
                    continue

                old_matrix = [
                    [pascal_entry(k, j) for k in old_columns]
                    for j in rows
                ]
                new_matrix = [
                    [pascal_entry(k, j) for k in old_columns + [degree]]
                    for j in rows
                ]
                old_rank = exact_rank(old_matrix)
                new_rank = exact_rank(new_matrix)
                if new_rank != old_rank + 1:
                    raise AssertionError(
                        {
                            "degree": degree,
                            "rows": rows,
                            "old_columns": old_columns,
                            "old_rank": old_rank,
                            "new_rank": new_rank,
                        }
                    )
                checked += 1
        records.append((degree, checked))
    return records


def count_derivative_zeros_at_one(coefficients: tuple[int, ...]) -> int:
    """Count j < d with F**(j)(1)=0 for low-to-high coefficients."""
    degree = len(coefficients) - 1
    count = 0
    for derivative_order in range(degree):
        value = sum(
            comb(power, derivative_order) * coefficients[power]
            for power in range(derivative_order, degree + 1)
        )
        if value == 0:
            count += 1
    return count


def audit_small_polynomials(
    max_degree: int,
) -> list[tuple[int, int, int, int]]:
    """Enumerate monic polynomials with lower coefficients in {-1,0,1}."""
    records: list[tuple[int, int, int, int]] = []
    for degree in range(1, max_degree + 1):
        total = 0
        largest_sum = 0
        equality_cases = 0
        for lower_coefficients in product((-1, 0, 1), repeat=degree):
            coefficients = lower_coefficients + (1,)
            zeros_at_zero = sum(
                1
                for derivative_order in range(degree)
                if coefficients[derivative_order] == 0
            )
            zeros_at_one = count_derivative_zeros_at_one(coefficients)
            total_zeros = zeros_at_zero + zeros_at_one
            if total_zeros > degree:
                raise AssertionError(
                    {
                        "degree": degree,
                        "coefficients": coefficients,
                        "zeros_at_zero": zeros_at_zero,
                        "zeros_at_one": zeros_at_one,
                    }
                )
            largest_sum = max(largest_sum, total_zeros)
            equality_cases += total_zeros == degree
            total += 1
        records.append((degree, total, largest_sum, equality_cases))
    return records


def audit_failed_uniform_cover_guess() -> None:
    """Verify an exact counterexample to a stronger, false cover bound.

    F=(X-1)^2 (X-4)^3 (X+2)^3 has degree 8, three distinct roots,
    and maximum multiplicity 3. Exactly orders 3, 5, and 7 among
    orders 3,...,7 vanish at a root; orders 4 and 6 vanish nowhere
    on the root set. Thus the tempting bound r-2 is false.
    """
    coefficients = [-512, 640, 352, -488, -92, 106, 1, -8, 1]
    roots = (1, 4, -2)
    expected = {
        3: (0, 11664, -11664),
        4: (5832, 54432, 54432),
        5: (0, 123120, -123120),
        6: (-19440, 162000, 162000),
        7: (0, 120960, -120960),
    }

    for derivative_order, expected_values in expected.items():
        values = tuple(
            sum(
                comb(power, derivative_order)
                * factorial(derivative_order)
                * coefficients[power]
                * root ** (power - derivative_order)
                for power in range(derivative_order, len(coefficients))
            )
            for root in roots
        )
        if values != expected_values:
            raise AssertionError(
                (derivative_order, values, expected_values)
            )

    covered_orders = {
        q
        for q, values in expected.items()
        if any(value == 0 for value in values)
    }
    if covered_orders != {3, 5, 7}:
        raise AssertionError(("unexpected common-root orders", covered_orders))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-degree",
        type=int,
        default=8,
        help="maximum degree for exact regression checks (default: 8)",
    )
    args = parser.parse_args()
    if args.max_degree < 1:
        parser.error("--max-degree must be at least 1")

    print("Exact Pascal-minor audit:")
    for degree, count in audit_all_minors(args.max_degree):
        print(f"  degree {degree}: {count} square minors checked")

    print("Exact degree-column rank-augmentation audit:")
    for degree, count in audit_column_augmentation(args.max_degree):
        print(f"  degree {degree}: {count} row/column submatrices checked")

    print("Exact monic coefficient sweep over {-1,0,1}:")
    for degree, total, maximum, equalities in audit_small_polynomials(
        args.max_degree
    ):
        print(
            f"  degree {degree}: {total} polynomials; "
            f"maximum zero count {maximum}; {equalities} attain the bound"
        )

    audit_failed_uniform_cover_guess()
    print("Exact hostile-test audit: the r-2 cover shortcut is false")

    print("PASS: all exact-rational/integer regression checks succeeded")


if __name__ == "__main__":
    main()
