#!/usr/bin/env python3
"""Exact three-node interpolation rank checks for d=3,4 and m=1,...,5.

For nodes 1,z,w and an assignment s -> one of {1,z,w}, form the rows
f(1), f(z), f(w), and f^(m+s)(c_s), in the coefficient basis
z^m,...,z^(m+d). The full matrix has d+3 rows and d+1 columns.

A rank drop forces the three (d+1)-square minors consisting of all d
derivative rows plus one of the three value rows to vanish. We compute the
Groebner ideal of these three necessary minors, saturated away from node
collisions and zero nodes by adjoining u*z*w*(z-1)*(w-1)*(z-w)-1.
A unit ideal therefore certifies full column rank for all distinct nonzero
complex nodes for that assignment. This is a finite diagnostic, not a proof
for arbitrary d or m.
"""

from itertools import combinations, product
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


def check(m, d):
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
                f"rank-drop ideal not certified unit: m={m}, d={d}, "
                f"assignment={assignment}, basis={basis}"
            )
        checked += 1
    return checked


if __name__ == "__main__":
    for m in range(1, 6):
        for d in (3, 4):
            count = check(m=m, d=d)
            print(f"m={m}, d={d}: {count} assignments; saturated core-minor ideal is unit")
