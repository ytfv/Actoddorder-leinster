#!/usr/bin/env python3
"""Exclude the three five-root degree-20 multiplicity profiles.

The p=2/p=5/p=19 joint residue-fibre sieve, together with the
maximum-multiplicity bound M <= 6 and the simple centroid root, leaves
exactly these possible sorted profiles for a five-root counterexample:
    (1,3,5,5,6), (1,4,4,5,6), (1,4,5,5,5).

For each profile, put the centroid root at 0 and a root of multiplicity
profile[1] at 1. The centroid condition determines the final root z as a
rational affine function of x,y. For each of the three derivative orders
6, 12, 18, the CA property requires at least one of the five roots to
annihilate that Hasse derivative. We enumerate all 5^3 witness assignments.
For each assignment, an exact Groebner basis over Q is [1], so the three
necessary equations have no common complex solution.

This is an exact computer-algebra exclusion of the five-root case. It does
not address six or more distinct roots and does not solve degree 20.
Requires SymPy.
"""

from itertools import product

import sympy as sp

X, x, y = sp.symbols("X x y")

PROFILES = (
    (1, 3, 5, 5, 6),
    (1, 4, 4, 5, 6),
    (1, 4, 5, 5, 5),
)
ORDERS = (6, 12, 18)


def hasse_value_at_root(multiplicities, roots, root_index, order):
    """Return f^[order](a_i) for f=prod_j (X-a_j)^m_j."""
    mi = multiplicities[root_index]
    if order < mi:
        return sp.Integer(0)

    target = order - mi
    coeffs = [sp.Integer(1)] + [sp.Integer(0)] * target
    ai = roots[root_index]

    for j, (rj, mj) in enumerate(zip(roots, multiplicities)):
        if j == root_index:
            continue
        delta = sp.expand(ai - rj)
        factor = [
            sp.binomial(mj, ell) * delta ** (mj - ell)
            for ell in range(min(mj, target) + 1)
        ]
        new = [sp.Integer(0)] * (target + 1)
        for u in range(target + 1):
            for v in range(min(len(factor), target - u + 1)):
                new[u + v] += coeffs[u] * factor[v]
        coeffs = [sp.expand(value) for value in new]

    return sp.expand(coeffs[target])


def centered_five_root_data(profile):
    """Roots 0,1,x,y,z with the weighted centroid equal to zero."""
    m0, m1, m2, m3, m4 = profile
    z = sp.expand(-(m1 + m2 * x + m3 * y) / m4)
    roots = [sp.Integer(0), sp.Integer(1), x, y, z]
    return list(profile), roots


def main():
    total_assignments = 0
    for profile in PROFILES:
        multiplicities, roots = centered_five_root_data(profile)
        evaluations = {
            order: [
                hasse_value_at_root(multiplicities, roots, i, order)
                for i in range(5)
            ]
            for order in ORDERS
        }

        for witnesses in product(range(5), repeat=len(ORDERS)):
            equations = [
                evaluations[order][root_index]
                for order, root_index in zip(ORDERS, witnesses)
            ]
            basis = sp.groebner(
                equations, x, y, order="lex", domain=sp.QQ
            )
            assert (
                len(basis.polys) == 1
                and basis.polys[0].as_expr() == 1
            ), (profile, witnesses, [p.as_expr() for p in basis.polys])
            total_assignments += 1

        print(
            f"{profile}: all {5 ** len(ORDERS)} witness assignments "
            "for orders 6,12,18 have unit Groebner basis"
        )

    assert total_assignments == 3 * 5 ** 3
    print(
        f"All {total_assignments} exact five-root witness systems "
        "are excluded over Q."
    )


if __name__ == "__main__":
    main()
