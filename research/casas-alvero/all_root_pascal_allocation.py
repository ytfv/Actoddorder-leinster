#!/usr/bin/env python3
"""Exact finite audit for all_root_pascal_allocation.md.

Enumerates every assignment of the high-derivative indices k=1,...,delta
to K_a, K_b, or K_R for n <= max_degree. Whenever the contradiction
hypothesis can apply (d + |K_R| + 1 <= M), it verifies the ordered
Pascal-minor hypotheses and computes the determinant exactly by Bareiss
fraction-free elimination.

This is a reproducibility audit of finitely many instances. The all-size
positivity theorem is proved in the Markdown note by the
Lindstrom-Gessel-Viennot path argument.
"""
from __future__ import annotations

import argparse
from math import comb


def bareiss_determinant(matrix: list[list[int]]) -> int:
    """Return an integer determinant using fraction-free elimination."""
    a = [row[:] for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("determinant requires a square matrix")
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


def audit_degree(n: int) -> int:
    """Count and verify all eligible witness-allocation Pascal minors."""
    if n < 2:
        raise ValueError("degree must be at least 2")

    checked = 0
    for maximum in range(1, n):
        delta = n - maximum
        for multiplicity_a in range(1, maximum + 1):
            d = maximum - multiplicity_a

            # A base-three digit records the destination of each k:
            # 0 -> K_a, 1 -> K_b, 2 -> K_R.
            for allocation in range(3**delta):
                code = allocation
                k_b: list[int] = []
                k_rest: list[int] = []
                for k in range(1, delta + 1):
                    digit = code % 3
                    code //= 3
                    if digit == 1:
                        k_b.append(k)
                    elif digit == 2:
                        k_rest.append(k)

                s = len(k_rest)
                # Otherwise v >= d+s+1 is incompatible with v <= M.
                if d + s + 1 > maximum:
                    continue

                q_b = sorted(n - k for k in k_b)
                high_columns = sorted(
                    [n - k for k in k_b + k_rest] + [n]
                )
                rows = list(range(d + s + 1)) + q_b
                columns = list(range(multiplicity_a, maximum)) + high_columns

                if len(rows) != len(columns):
                    raise AssertionError("Pascal minor is not square")
                if any(rows[i] > columns[i] for i in range(len(rows))):
                    raise AssertionError(
                        ("ordered-index condition failed", n, maximum,
                         multiplicity_a, k_b, k_rest, rows, columns)
                    )
                if any(rows[i] >= rows[i + 1]
                       for i in range(len(rows) - 1)):
                    raise AssertionError("row indices are not strict")
                if any(columns[i] >= columns[i + 1]
                       for i in range(len(columns) - 1)):
                    raise AssertionError("column indices are not strict")

                matrix = [
                    [comb(column, row) for column in columns]
                    for row in rows
                ]
                determinant = bareiss_determinant(matrix)
                if determinant <= 0:
                    raise AssertionError(
                        ("nonpositive Pascal minor", n, maximum,
                         multiplicity_a, k_b, k_rest, determinant)
                    )
                checked += 1

    return checked


def audit(max_degree: int = 12) -> tuple[dict[int, int], int]:
    if max_degree < 2:
        raise ValueError("max_degree must be at least 2")
    counts = {n: audit_degree(n) for n in range(2, max_degree + 1)}
    return counts, sum(counts.values())


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-degree", type=int, default=12)
    args = parser.parse_args()

    counts, total = audit(args.max_degree)
    for degree, count in counts.items():
        print(f"degree {degree}: {count}")
    print(f"total: {total}")


if __name__ == "__main__":
    main()
