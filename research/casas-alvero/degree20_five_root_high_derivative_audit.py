#!/usr/bin/env python3
"""Independent high-order exact audit of the degree-20 five-root exclusion.

Builds f first, computes Hasse derivatives from their coefficient formula,
and checks orders 18,17,16. This is independent of the Taylor-coefficient
convolution in degree20_five_root_CA_exclusion.py. Requires SymPy.
The residue-fibre and root-multiplicity inputs remain separate hypotheses.
"""
from itertools import product
from math import comb
import sympy as sp

X, u, v = sp.symbols("X u v")
PROFILES = ((1, 3, 5, 5, 6), (1, 4, 4, 5, 6), (1, 4, 5, 5, 5))
ORDERS = (18, 17, 16)


def hasse_evaluations(profile):
    _, m1, m2, m3, m4 = profile
    z = sp.cancel(-(m1 + m2*u + m3*v) / m4)
    roots = [sp.Integer(0), sp.Integer(1), u, v, z]
    assert sp.cancel(sum(m*a for m, a in zip(profile, roots))) == 0
    f = sp.Poly(sp.prod((X-a)**m for a, m in zip(roots, profile)),
                X, domain="EX")
    result = {}
    for k in ORDERS:
        # f^[k](X) = sum_j binom(j,k)c_j X^(j-k).
        D = sp.expand(sum(c*comb(j[0], k)*X**(j[0]-k)
                          for j, c in f.terms() if j[0] >= k))
        vals = []
        for a in roots:
            p = sp.Poly(sp.cancel(D.subs(X, a)), u, v, domain=sp.QQ)
            den, p = p.clear_denoms(convert=True)
            assert den > 0 and not p.is_zero
            vals.append(p.as_expr())
        result[k] = vals
    return result


def main():
    count = 0
    for profile in PROFILES:
        vals = hasse_evaluations(profile)
        for assignment in product(range(5), repeat=3):
            equations = [vals[k][i] for k, i in zip(ORDERS, assignment)]
            G = sp.groebner(equations, u, v, order="lex", domain=sp.QQ)
            assert len(G.polys) == 1 and G.polys[0].as_expr() == 1, (
                profile, assignment, [p.as_expr() for p in G.polys])
            count += 1
        print(f"{profile}: 125 unit-ideal systems for orders 18,17,16")
    assert count == 375
    print("All 375 high-order witness systems are empty over C.")


if __name__ == "__main__":
    main()
