#!/usr/bin/env python3
"""Exclude the four-root degree-20 multiplicity pattern (4,5,5,6).

The p=2/p=5 joint residue-fibre argument, together with the published
maximum-multiplicity bound M <= 6, shows that a four-root counterexample
would have multiplicities {4,5,5,6}. The centroid is a root because the
19th Hasse derivative is linear. Translate it to 0 and scale a second
root to 1. The other roots are x and y, with
    m_1 + m_2*x + m_3*y = 0.

For each of the 12 assignments of (4,5,5,6) to (0,1,x,y), the CA
conditions at derivative orders 6 and 12 imply P_6(x)=P_12(x)=0, where
P_k is the product of the four Hasse-derivative evaluations at the roots.
The exact gcd in Q[x] is 1 in every case, a contradiction.

Requires SymPy. This is an exact algebraic certificate; the separate
p-adic residue-fibre argument deriving the multiplicity pattern is
documented in degree20_p5_low_multiplicity.md.
"""
from itertools import permutations

import sympy as sp

X = sp.symbols("X")


def hasse_value_at_root(multiplicities, root_index, order):
    roots = [
        sp.Integer(0),
        sp.Integer(1),
        X,
        -(multiplicities[1] + multiplicities[2] * X) / multiplicities[3],
    ]
    root_multiplicity = multiplicities[root_index]
    if order < root_multiplicity:
        return sp.Integer(0)

    # If f(X)=prod_i (X-a_i)^m_i, then
    # f(a_i+T)=T^m_i prod_{j!=i}(a_i-a_j+T)^m_j.
    # The Hasse derivative f^[order](a_i) is the coefficient of
    # T^(order-m_i) in the remaining product.
    target = order - root_multiplicity
    coeffs = [sp.Integer(1)] + [sp.Integer(0)] * target
    ai = roots[root_index]
    for j, (rj, mj) in enumerate(zip(roots, multiplicities)):
        if j == root_index:
            continue
        delta = ai - rj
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


def witness_product(multiplicities, order):
    evaluations = [
        hasse_value_at_root(multiplicities, i, order)
        for i in range(4)
    ]
    return sp.Poly(sp.expand(sp.prod(evaluations)), X, domain=sp.QQ)


def main():
    patterns = sorted(set(permutations((4, 5, 5, 6))))
    assert len(patterns) == 12
    for pattern in patterns:
        p6 = witness_product(pattern, 6)
        p12 = witness_product(pattern, 12)
        common = sp.gcd(p6, p12)
        assert not p6.is_zero and not p12.is_zero
        assert common.degree() == 0, (pattern, common.as_expr())
        print(
            f"{pattern}: deg(P6)={p6.degree()}, "
            f"deg(P12)={p12.degree()}, gcd=1"
        )
    print("All 12 four-root multiplicity assignments are excluded.")


if __name__ == "__main__":
    main()
