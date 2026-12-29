#!/usr/bin/env python3
"""Exact two-node interpolation rank checks for m=2, d=9 and d=10.

For two distinct nonzero nodes, normalize them to 1 and t. For each of the
2^d assignments of derivative order m+s to one of these nodes, form the two
(d+1)-square core minors consisting of all d derivative rows and one of the
two root-value rows. A rank drop of the full (d+2)-by-(d+1) matrix forces
both core minors to vanish. A constant gcd in Q[t] excludes every common
complex ratio t.

All arithmetic is exact over Q. This is a finite diagnostic, not a proof for
arbitrary d or m.
"""

from itertools import product
import sympy as sp
from sympy.polys.matrices import DomainMatrix

t = sp.symbols("t")
R = sp.QQ.poly_ring(t)


def core_minors(m, d, assignment):
    n = m + d
    exponents = list(range(m, n + 1))
    nodes = (sp.Integer(1), t)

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
        matrix = DomainMatrix.from_Matrix(
            sp.Matrix(derivative_rows + [value_row])
        ).convert_to(R)
        minors.append(R.to_sympy(matrix.det()))
    return minors


def check(m, d):
    checked = 0
    for assignment in product(range(2), repeat=d):
        p1, pt = core_minors(m, d, assignment)
        gcd = sp.gcd(sp.Poly(p1, t, domain=sp.QQ),
                     sp.Poly(pt, t, domain=sp.QQ))
        if gcd.is_zero or gcd.degree() != 0:
            raise AssertionError(
                f"nonconstant/zero core-minor gcd: m={m}, d={d}, "
                f"assignment={assignment}, gcd={gcd.as_expr()}"
            )
        checked += 1
    return checked


if __name__ == "__main__":
    for d in (9, 10):
        count = check(m=2, d=d)
        print(f"m=2, d={d}: {count} assignments; core-minor gcds are constants")
