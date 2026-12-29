#!/usr/bin/env python3
"""Exact regression for the boundary-maximum one-node Pascal obstruction.

For deficiency delta, multiplicity v at an interior label, and a witness
index set K subset {1,...,delta}, the theorem says v + |K| <= delta.
Whenever this inequality fails, a square Pascal minor is positive.

This script checks the determinant construction over Q.  The theorem itself
uses the general Lindstrom-Gessel-Viennot positivity proof in the accompanying
markdown, not this finite regression.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
import argparse


def determinant(matrix):
    """Exact determinant by rational Gaussian elimination."""
    a = [[Fraction(x) for x in row] for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("matrix must be square")
    out = Fraction(1)
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            out = -out
        p = a[col][col]
        out *= p
        for row in range(col + 1, n):
            if not a[row][col]:
                continue
            q = a[row][col] / p
            for j in range(col + 1, n):
                a[row][j] -= q * a[col][j]
            a[row][col] = 0
    return out


def audit(max_delta):
    cases = 0
    for delta in range(1, max_delta + 1):
        # Choose M=delta+1, a harmless representative of M >= v.
        M = delta + 1
        n = M + delta
        columns = list(range(M, n + 1))
        for v in range(1, delta + 1):
            for k_count in range(delta + 1):
                if v + k_count < delta + 1:
                    continue
                take = delta + 1 - v
                for offsets in combinations(range(delta), k_count):
                    q_set = [M + x for x in offsets]
                    # The proof uses the first take (smallest) Q-rows.
                    rows = list(range(v)) + q_set[:take]
                    assert len(rows) == delta + 1
                    assert rows == sorted(rows)
                    assert all(rows[i] <= columns[i]
                               for i in range(delta + 1))
                    matrix = [
                        [comb(c, r) if r <= c else 0 for c in columns]
                        for r in rows
                    ]
                    det = determinant(matrix)
                    if det <= 0:
                        raise AssertionError(
                            (delta, v, offsets, rows, columns, det)
                        )
                    cases += 1
    return cases


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-delta", type=int, default=8)
    args = parser.parse_args()
    if args.max_delta < 1:
        parser.error("--max-delta must be positive")
    cases = audit(args.max_delta)
    print(f"PASS: {cases} exact positive Pascal minors "
          f"for delta <= {args.max_delta}")


if __name__ == "__main__":
    main()
