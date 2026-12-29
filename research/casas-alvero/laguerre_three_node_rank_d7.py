#!/usr/bin/env python3
"""Exact three-node interpolation rank census for m=2, d=7.

There are 3^7 marked-witness assignments to three distinct nodes. Simultaneous
permutation of the node labels preserves the rank problem, so check one
restricted-growth representative per S_3 orbit (365 representatives).

For nodes 1,z,w, form the three (d+1)-square core minors consisting of all d
derivative rows f^(m+s)(c_s) and, respectively, one value row f(1), f(z),
f(w). A rank drop of the full (d+3)-by-(d+1) matrix forces all three core
minors to vanish. Therefore the two resultants Res_w(P_1,P_z) and Res_w(P_1,P_w) must
both vanish at z. If their gcd in Q[z] is a nonzero constant, the three core
minors have no common finite complex zero. All arithmetic is exact over Q.

This is a finite diagnostic, not a proof for arbitrary d.
"""

from itertools import product
import sympy as sp

z, w = sp.symbols("z w")


def canonical_assignment(assignment):
    labels = {}
    out = []
    for node in assignment:
        if node not in labels:
            labels[node] = len(labels)
        out.append(labels[node])
    return tuple(out)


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


def two_resultant_gcd(m, d, assignment):
    p1, pz, pw = core_minors(m, d, assignment)
    r1z = sp.Poly(sp.resultant(p1, pz, w), z, domain=sp.QQ)
    r1w = sp.Poly(sp.resultant(p1, pw, w), z, domain=sp.QQ)
    return sp.gcd(r1z, r1w)


def main():
    representatives = sorted({
        canonical_assignment(a) for a in product(range(3), repeat=7)
    })
    assert len(representatives) == 365

    for assignment in representatives:
        common = two_resultant_gcd(m=2, d=7, assignment=assignment)
        if common.is_zero or common.degree() != 0:
            raise AssertionError(
                f"nonconstant/zero two-resultant gcd: "
                f"assignment={assignment}, gcd={common.as_expr()}"
            )

    print(
        "m=2, d=7: 2187 assignments / 365 node-permutation orbits; "
        "all pairwise-resultant gcds are nonzero constants"
    )


if __name__ == "__main__":
    main()
