#!/usr/bin/env python3
"""Exact three-node interpolation rank census for m=2, d=6.

There are 3^6 marked-witness assignments to three distinct nodes. Simultaneous
permutation of the three node labels preserves the rank problem, so we check
one restricted-growth representative per S_3 orbit (122 representatives).

For nodes 1,z,w, form the three (d+1)-square core minors consisting of all d
derivative rows f^(m+s)(c_s) and, respectively, one value row f(1), f(z), f(w).
A rank drop of the full (d+3)-by-(d+1) matrix forces all three core minors to
vanish. If the gcd in Q[z] of their three pairwise resultants with respect to w
is a nonzero constant, they have no common finite complex zero (z,w), so the
full matrix has full column rank for all distinct nonzero nodes.

All arithmetic is exact over Q. This is a finite diagnostic, not a proof for
arbitrary d.
"""

from itertools import product
import sympy as sp

z, w = sp.symbols("z w")


def canonical_assignment(assignment):
    """Canonical representative under permutation of the three node labels."""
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


def pairwise_resultant_gcd(m, d, assignment):
    p0, p1, p2 = core_minors(m, d, assignment)
    resultants = (
        sp.resultant(p0, p1, w),
        sp.resultant(p0, p2, w),
        sp.resultant(p1, p2, w),
    )
    polys = tuple(sp.Poly(r, z, domain=sp.QQ) for r in resultants)
    common = sp.gcd(sp.gcd(polys[0], polys[1]), polys[2])
    return common


def main():
    representatives = sorted({
        canonical_assignment(a) for a in product(range(3), repeat=6)
    })
    assert len(representatives) == 122

    for assignment in representatives:
        common = pairwise_resultant_gcd(m=2, d=6, assignment=assignment)
        if common.is_zero or common.degree() != 0:
            raise AssertionError(
                f"nonconstant/zero pairwise-resultant gcd: "
                f"assignment={assignment}, gcd={common.as_expr()}"
            )

    print(
        "m=2, d=6: 729 assignments / 122 node-permutation orbits; "
        "all pairwise-resultant gcds are nonzero constants"
    )


if __name__ == "__main__":
    main()
