#!/usr/bin/env python3
"""Exact three-node interpolation rank check for m=2, d=5.

For nodes 1,z,w and each assignment of the five derivative orders to one of
these nodes, form the three (d+1)-square minors consisting of all derivative
rows plus one root-value row. A rank drop forces all three minors to vanish.
The Groebner ideal is saturated away from zero/colliding nodes. A unit ideal
certifies full column rank for every distinct nonzero complex node triple.

This is a finite exact diagnostic only; it is not a proof for arbitrary d.
"""

from itertools import product
import sympy as sp

z, w, u = sp.symbols("z w u")
COLLISION = z * w * (z - 1) * (w - 1) * (z - w)


def core_minors(m, d, assignment):
    n = m + d
    exponents = list(range(m, n + 1))
    nodes = (sp.Integer(1), z, w)

    derivative_rows = []
    for s, node_index in enumerate(assignment):
        q = m + s
        node = nodes[node_index]
        derivative_rows.append([
            sp.factorial(j) // sp.factorial(j - q) * node ** (j - q)
            if j >= q else sp.Integer(0)
            for j in exponents
        ])

    minors = []
    for node in nodes:
        value_row = [node**j for j in exponents]
        minors.append(sp.factor(sp.Matrix(derivative_rows + [value_row]).det()))
    return minors


def main():
    m, d = 2, 5
    checked = 0
    for assignment in product(range(3), repeat=d):
        minors = core_minors(m, d, assignment)
        basis = sp.groebner(
            minors + [u * COLLISION - 1],
            u, z, w,
            order="lex",
        )
        if not (len(basis.polys) == 1 and basis.polys[0].as_expr() == 1):
            raise AssertionError(
                f"rank-drop ideal not certified unit: assignment={assignment}, "
                f"basis={basis}"
            )
        checked += 1
    print(f"m=2, d=5: {checked} assignments; all saturated core-minor ideals are unit")


if __name__ == "__main__":
    main()
