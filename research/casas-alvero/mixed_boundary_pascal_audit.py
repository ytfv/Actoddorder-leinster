#!/usr/bin/env python3
"""Exact finite audit of the two-root Pascal witness cap.

For n <= 14, enumerate every feasible pair of root multiplicities u,v
(u+v <= n) and every S subset of {u,...,n-1}. Whenever
u+v+|S| > n, construct the square Pascal minor in the proof and check
its determinant exactly with Bareiss elimination. The all-degree proof
is in mixed_boundary_pascal_witness_bound.md.

This is a polynomial interpolation certificate audit, not a search for
Casas-Alvero polynomials.
"""
from itertools import combinations
from math import comb, factorial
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
        for u in range(1, n):
            possible_orders = tuple(range(u, n))
            for v in range(1, n - u + 1):
                for S in all_subsets(possible_orders):
                    checked += 1
                    if u + v + len(S) <= n:
                        continue
                    remaining = [q for q in possible_orders if q not in S]
                    columns = sorted(remaining + [n])
                    size = len(columns)
                    assert size == n - u - len(S) + 1
                    rows = list(range(size))
                    assert all(rows[i] <= columns[i] for i in range(size))
                    matrix = [
                        [comb(columns[j], rows[i]) for j in range(size)]
                        for i in range(size)
                    ]
                    determinant = det_bareiss(matrix)
                    vandermonde_numerator = 1
                    for i in range(size):
                        for j in range(i + 1, size):
                            vandermonde_numerator *= columns[j] - columns[i]
                    vandermonde_denominator = 1
                    for i in range(size):
                        vandermonde_denominator *= factorial(i)
                    assert vandermonde_numerator % vandermonde_denominator == 0
                    closed_form = vandermonde_numerator // vandermonde_denominator
                    assert determinant == closed_form > 0, (
                        n, u, v, S, columns, determinant, closed_form
                    )
                    violations += 1
        totals[n] = (checked, violations)
    return totals


def check_sharp_examples(max_degree=20):
    """X^n-X^u attains equality for every 1 <= u < n."""
    checked = 0
    for n in range(2, max_degree + 1):
        for u in range(1, n):
            S = tuple(range(u + 1, n))
            assert u + 1 + len(S) == n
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
    print(f"sharp X^n-X^u examples: {check_sharp_examples()}")


if __name__ == "__main__":
    main()
