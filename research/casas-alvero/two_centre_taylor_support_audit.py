#!/usr/bin/env python3
"""Exact audit of the two-centre Taylor-support uncertainty lemma.

Requires SymPy 1.14.0. All matrices and nullspaces are over Q; no floats.
For each degree d <= 9, every support S containing the leading exponent d
and every set T of |S| lower Taylor coefficients are tested. The resulting
Pascal system has no null vector whose leading-support coordinate is nonzero.

This is a finite hostile audit, not the arbitrary-degree proof. The proof
is the suffix-Pascal-minor argument in
two_centre_taylor_support_uncertainty.md.
"""

from __future__ import annotations

from itertools import combinations
from math import comb

import sympy as sp


def pascal_matrix(support: tuple[int, ...], zeros: tuple[int, ...]) -> sp.Matrix:
    return sp.Matrix([
        [comb(j, k) if k <= j else 0 for j in support]
        for k in zeros
    ])


def audit_degree(d: int) -> int:
    total = 0
    for s in range(1, d + 2):
        for low_support in combinations(range(d), s - 1):
            support = low_support + (d,)
            for zeros in combinations(range(d), s):
                matrix = pascal_matrix(support, zeros)
                nullspace = matrix.nullspace()
                if any(vector[-1] != 0 for vector in nullspace):
                    raise AssertionError({
                        "degree": d,
                        "support": support,
                        "zero_indices": zeros,
                        "matrix": matrix,
                        "nullspace": nullspace,
                    })
                total += 1
    return total


def audit_pascal_minor_criterion(max_degree: int = 7) -> int:
    """Check det[C(j_l,k_i)]>0 iff k_i<=j_i for all i."""
    tested = 0
    for d in range(max_degree + 1):
        universe = range(d + 1)
        for size in range(1, d + 2):
            for rows in combinations(universe, size):
                for columns in combinations(universe, size):
                    matrix = sp.Matrix([
                        [comb(j, k) if k <= j else 0 for j in columns]
                        for k in rows
                    ])
                    determinant = matrix.det()
                    expected_positive = all(
                        k <= j for k, j in zip(rows, columns)
                    )
                    if expected_positive and determinant <= 0:
                        raise AssertionError((rows, columns, determinant))
                    if not expected_positive and determinant != 0:
                        raise AssertionError((rows, columns, determinant))
                    tested += 1
    return tested


def hostile_singular_minor() -> None:
    matrix = pascal_matrix((0, 3), (1, 2))
    assert matrix == sp.Matrix([[0, 3], [0, 3]])
    assert matrix.det() == 0
    assert matrix.rank() == 1
    assert matrix[:, :-1].rank() == 0


def sharpness_example(d: int, u: int) -> None:
    """P=X^u(X-1)^(d-u) attains s_0+s_1=d+2."""
    x = sp.Symbol("x")
    polynomial = sp.Poly(x**u * (x - 1)**(d - u), x, domain=sp.QQ)
    at_zero = sum(polynomial.nth(k) != 0 for k in range(d + 1))
    at_one_poly = sp.Poly(
        sp.expand(polynomial.as_expr().subs(x, x + 1)), x, domain=sp.QQ
    )
    at_one = sum(at_one_poly.nth(k) != 0 for k in range(d + 1))
    assert at_zero == d - u + 1
    assert at_one == u + 1
    assert at_zero + at_one == d + 2


def main() -> None:
    grand_total = 0
    for degree in range(1, 10):
        count = audit_degree(degree)
        grand_total += count
        print(f"degree={degree}: {count} exact support/zero patterns checked",
              flush=True)

    minor_count = audit_pascal_minor_criterion()
    hostile_singular_minor()
    for degree in range(1, 10):
        sharpness_example(degree, degree // 2)

    print(f"TOTAL: {grand_total} exact support/zero patterns; all passed")
    print(f"Pascal-minor criterion: {minor_count} exact minors through degree 7")
    print("Singular-minor hostile test and sharpness examples: passed")


if __name__ == "__main__":
    main()
