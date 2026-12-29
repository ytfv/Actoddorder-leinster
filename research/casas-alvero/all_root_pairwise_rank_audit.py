#!/usr/bin/env python3
"""Exact Q-rank audit for the two-label Casas-Alvero interpolation matrix.

For n <= max_degree, enumerate every maximum multiplicity M, the two
selected-root multiplicities u,v, and every assignment of k=1,...,delta
between K_a, K_b and K_R. For each case, construct a maximal-size Pascal
minor that proves the rank is min(number of rows, number of columns).
The determinant is computed with fraction-free Bareiss elimination.

This audits the exact two-node rank formula in
all_root_pairwise_witness_load.md. It is a finite regression, not the
all-degree proof of the Pascal-minor lemma.
"""
from __future__ import annotations

import argparse
from math import comb


def det_bareiss(matrix: list[list[int]]) -> int:
    """Compute an integer determinant by fraction-free elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("matrix must be square")
    if n == 0:
        return 1

    sign = 1
    previous_pivot = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next(
                (i for i in range(k + 1, n) if a[i][k] != 0), None
            )
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign

        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                if numerator % previous_pivot:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j] = numerator // previous_pivot

        for i in range(k + 1, n):
            a[i][k] = 0
        previous_pivot = pivot

    return sign * a[-1][-1]


def audit_case(n: int, maximum: int, u: int, v: int, code: int) -> int:
    """Build and check one maximal-size Pascal minor."""
    delta = n - maximum
    d = maximum - u
    q_a: list[int] = []
    q_b: list[int] = []
    q_rest: list[int] = []

    # Ternary digits assign each k to K_a, K_b, or K_R.
    remaining_code = code
    for k in range(1, delta + 1):
        digit = remaining_code % 3
        remaining_code //= 3
        derivative_order = n - k
        if digit == 0:
            q_a.append(derivative_order)
        elif digit == 1:
            q_b.append(derivative_order)
        else:
            q_rest.append(derivative_order)

    low_columns = list(range(u, maximum))
    high_columns = sorted(q_b + q_rest + [n])
    all_columns = low_columns + high_columns
    all_rows = list(range(v)) + sorted(q_b)

    column_count = len(all_columns)
    row_count = len(all_rows)
    rest_count = len(q_rest)
    q_b_count = len(q_b)

    if row_count <= column_count:
        # Exhibit a full-row-rank minor. Match as many initial rows as
        # possible to the low columns, then use disjoint low/high blocks.
        rows = all_rows
        if v <= d:
            columns = low_columns[:v]
            if q_b_count:
                columns += high_columns[-q_b_count:]
        else:
            extra_low_rows = v - d
            columns = low_columns + high_columns[:extra_low_rows]
            if q_b_count:
                columns += high_columns[-q_b_count:]
        columns = sorted(columns)
    else:
        # Exhibit a full-column-rank minor. The inequality row_count >
        # column_count ensures the consecutive rows 0,...,d+rest_count
        # are present, as well as all q_b witness rows.
        if v < d + rest_count + 1:
            raise AssertionError("insufficient consecutive derivative rows")
        rows = list(range(d + rest_count + 1)) + sorted(q_b)
        columns = all_columns

    target_rank = min(row_count, column_count)
    if len(rows) != target_rank or len(columns) != target_rank:
        raise AssertionError(
            ("wrong minor shape", n, maximum, u, v, code,
             rows, columns, row_count, column_count)
        )
    if any(rows[i] >= rows[i + 1] for i in range(target_rank - 1)):
        raise AssertionError(("non-strict row indices", rows))
    if any(columns[i] >= columns[i + 1] for i in range(target_rank - 1)):
        raise AssertionError(("non-strict column indices", columns))
    if any(rows[i] > columns[i] for i in range(target_rank)):
        raise AssertionError(
            ("Pascal index condition failed", n, maximum, u, v, code,
             rows, columns)
        )

    matrix = [
        [comb(column, row) for column in columns]
        for row in rows
    ]
    determinant = det_bareiss(matrix)
    if determinant <= 0:
        raise AssertionError(
            ("nonpositive maximal minor", n, maximum, u, v, code,
             rows, columns, determinant)
        )
    return determinant


def audit(max_degree: int = 10) -> tuple[dict[int, int], int, int]:
    """Audit every pairwise incidence pattern through max_degree."""
    if max_degree < 2:
        raise ValueError("max_degree must be at least 2")

    counts: dict[int, int] = {}
    total = 0
    minimum_determinant: int | None = None

    for n in range(2, max_degree + 1):
        checked = 0
        for maximum in range(1, n):
            delta = n - maximum
            for u in range(1, maximum + 1):
                for v in range(1, min(maximum, n - u) + 1):
                    for code in range(3 ** delta):
                        determinant = audit_case(n, maximum, u, v, code)
                        minimum_determinant = (
                            determinant if minimum_determinant is None
                            else min(minimum_determinant, determinant)
                        )
                        checked += 1
        counts[n] = checked
        total += checked
        print(f"degree {n}: {checked} maximal-rank minors checked")

    assert minimum_determinant is not None
    print(f"total: {total}")
    print(f"minimum determinant: {minimum_determinant}")
    return counts, total, minimum_determinant


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-degree", type=int, default=10)
    args = parser.parse_args()
    audit(args.max_degree)


if __name__ == "__main__":
    main()
