#!/usr/bin/env python3
"""Exact finite audit of the Pascal minors used in pairwise_pascal_witness_obstruction.md.

Checks every degree n <= 10, maximum multiplicity M, first interior
multiplicity u, and disjoint assignments K_b,K_R for which the contradiction
hypothesis can hold for some v <= M.  Uses Bareiss integer elimination only.
This is a certificate audit, not the proof of the all-size Pascal-minor lemma.
"""
from math import comb


def det_bareiss(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                if numerator % previous:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def audit(max_degree=10):
    checked = 0
    for n in range(2, max_degree + 1):
        for maximum in range(1, n):
            delta = n - maximum
            for u in range(1, maximum + 1):
                d = maximum - u
                # Each k is assigned to b, to another interior root, or to a.
                # K_a is the complement of K_b union K_R.
                for mask_b in range(1 << delta):
                    for mask_rest in range(1 << delta):
                        if mask_b & mask_rest:
                            continue
                        k_b = [k for k in range(1, delta + 1)
                               if mask_b & (1 << (k - 1))]
                        k_rest = [k for k in range(1, delta + 1)
                                  if mask_rest & (1 << (k - 1))]
                        s = len(k_rest)
                        # Contradiction hypothesis requires v >= d+s+1,
                        # while every root multiplicity v is at most maximum.
                        if d + s + 1 > maximum:
                            continue

                        q_b = sorted(n - k for k in k_b)
                        q_all = sorted(n - k for k in k_b + k_rest)
                        rows = list(range(d + s + 1)) + q_b
                        columns = (list(range(u, maximum)) +
                                   q_all + [n])
                        if len(rows) != len(columns):
                            raise AssertionError("minor is not square")
                        if any(rows[i] > columns[i]
                               for i in range(len(rows))):
                            raise AssertionError("Pascal index condition failed")
                        matrix = [[comb(j, q) if q <= j else 0
                                   for j in columns] for q in rows]
                        determinant = det_bareiss(matrix)
                        if determinant <= 0:
                            raise AssertionError(
                                (n, maximum, u, k_b, k_rest, determinant))
                        checked += 1
    return checked


if __name__ == "__main__":
    print("positive Pascal minors checked:", audit())
