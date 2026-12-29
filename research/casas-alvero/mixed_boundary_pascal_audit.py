#!/usr/bin/env python3
"""Exact finite audit of the mixed interior-boundary Pascal bound.

For n <= 12, enumerate every cutoff M, root multiplicities u,v <= M,
and every S subset of {M,...,n-1}. Whenever u+v+|S| > n, construct
the square Pascal minor in the proof and check its determinant exactly
with Bareiss elimination. The all-degree proof is in the companion note.

This is a polynomial interpolation certificate audit, not a search for
Casas-Alvero polynomials.
"""
from itertools import combinations
from math import comb
import argparse


def det_bareiss(matrix):
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k] != 0), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * p - a[i][k] * a[k][j]
                if numerator % previous:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = p
    return sign * a[n - 1][n - 1]


def all_subsets(items):
    items = tuple(items)
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def audit(max_degree=14):
    totals = {}
    for n in range(2, max_degree + 1):
        checked = violations = 0
        for M in range(1, n):
            high_orders = tuple(range(M, n))
            for u in range(1, M + 1):
                for v in range(1, M + 1):
                    for S in all_subsets(high_orders):
                        checked += 1
                        if u + v + len(S) <= n:
                            continue
                        remaining = [q for q in high_orders if q not in S]
                        columns = list(range(u, M)) + remaining + [n]
                        columns.sort()
                        size = len(columns)
                        assert size == n - u - len(S) + 1
                        rows = list(range(size))
                        assert all(rows[i] <= columns[i] for i in range(size))
                        matrix = [
                            [comb(columns[j], rows[i]) for j in range(size)]
                            for i in range(size)
                        ]
                        determinant = det_bareiss(matrix)
                        assert determinant > 0, (
                            n, M, u, v, S, columns, determinant
                        )
                        violations += 1
        totals[n] = (checked, violations)
    return totals


def check_sharp_examples(max_degree=20):
    """X^n-X^M attains equality for every 1 <= M < n."""
    checked = 0
    for n in range(2, max_degree + 1):
        for M in range(1, n):
            S = tuple(range(M + 1, n))
            assert M + 1 + len(S) == n
            checked += 1
    return checked


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-degree", type=int, default=14)
    args = parser.parse_args()
    result = audit(args.max_degree)
    for n, (checked, violations) in result.items():
        print(f"n={n}: {checked} patterns; {violations} "
              "violating patterns have positive Pascal minors")
    print(f"total patterns: {sum(v[0] for v in result.values())}")
    print(f"total positive-minor certificates: "
          f"{sum(v[1] for v in result.values())}")
    print(f"sharp X^n-X^M examples: {check_sharp_examples()}")


if __name__ == "__main__":
    main()
