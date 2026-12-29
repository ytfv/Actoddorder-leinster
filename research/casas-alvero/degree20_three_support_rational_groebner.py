#!/usr/bin/env python3
"""Exact-rational Groebner certificates for the six p=1013 hard triples.

For a centered degree-20 CA polynomial with exactly three nonleading
coefficient indices 2 <= a < b < c < 20, the normalized witness equations
from sparse_three_support.md give three necessary equations in x,y:
    D0*x^a - R = 0,
    F_y = 0,
    Q(x,y) = 0.
For the six triples that require p=1013 in the existing finite-field
three-support checker, this script computes the Groebner basis over QQ.
Every basis is exactly {1}, so each normalized system has no complex point.

This is an independent exact-rational supplement to the finite-field
certificate. It is not a replacement for the full 816-triple modular run.
Requires SymPy.
"""
import sympy as sp

X, x, y = sp.symbols("X x y")

HARD_TRIPLES = (
    (2, 4, 16),
    (3, 6, 19),
    (3, 14, 15),
    (4, 16, 18),
    (5, 6, 17),
    (6, 10, 14),
)


def normalized_system(n, a, b, c):
    A, B, C = sp.binomial(n, a), sp.binomial(n, b), sp.binomial(n, c)
    K, L, M = sp.binomial(b, a), sp.binomial(c, a), sp.binomial(c, b)
    D, E = C * L - A, B - C * M

    D0 = D + E * K * y ** (b - a)
    R = C - 1 + E * y ** b
    L0 = (1 - B) * y ** c + B * y ** b - 1
    L1 = (B * K - A) * y ** (c - a) - B * K * y ** (b - a) + A
    F_y = sp.expand(L0 * D0 + L1 * R)

    V0 = -y ** b * D0 + K * y ** (b - a) * R
    first = sp.expand(D0 * x ** a - R)
    second = F_y
    third = sp.expand(
        D0 * ((1 - A) * x ** c + A * x ** a - 1)
        + B * V0 * (x ** (c - b) - 1)
    )
    return first, second, third


def main():
    for triple in HARD_TRIPLES:
        equations = normalized_system(20, *triple)
        basis = sp.groebner(
            equations, x, y, order="lex", domain=sp.QQ, method="f5b"
        )
        basis_exprs = [sp.expand(poly.as_expr()) for poly in basis.polys]
        assert basis_exprs == [sp.Integer(1)], (triple, basis_exprs)
        print(f"{triple}: Groebner basis {{1}} over QQ")

    print("All six p=1013 hard triples have exact-rational unit certificates.")


if __name__ == "__main__":
    main()
