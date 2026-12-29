#!/usr/bin/env python3
"""Exact elimination for one degree-20 Casas--Alvero support/scenario slice.

Requires SymPy.  This checks supports S={2,m2,m3}, 3 <= m2 < m3 <= 19,
when the three nonzero roots witnessing the three active Hasse-derivative
conditions are distinct.  Relabelling the witnesses and scaling let us set
(theta_1,theta_2,theta_3)=(1,x,y).

The output is a finite-slice exclusion only; it is not a proof of the
Casas--Alvero conjecture in degree 20.
"""

from itertools import combinations
import sympy as sp


D = 20
X, Y = sp.symbols("x y")


def scenario_equations(support):
    """Return the three exact root equations F_1,F_2,F_3 in ZZ[x,y].

    Write m_0=0 and a_{m_0}=1.  For the kth support exponent m_k, the
    triangular witness equation H_{D-m_k}(P)(theta_k)=0 determines

      a_{m_k} = -sum_{i<k} binom(D-m_i,m_k-m_i)
                         a_{m_i} theta_k^(m_k-m_i).

    We use theta=(1,x,y).  Multiplying P(theta_l)=0 by
    theta_l^(m_3) gives F_l=0 without negative powers.
    """
    if len(support) != 3 or tuple(sorted(support)) != tuple(support):
        raise ValueError("support must be a strictly increasing triple")
    if support[0] != 2 or not (3 <= support[1] < support[2] <= 19):
        raise ValueError("this script covers exactly S={2,m2,m3}, 3<=m2<m3<=19")

    exponents = (0, *support)
    witnesses = (sp.Integer(1), X, Y)
    coeffs = [sp.Integer(1)]

    for k, mk in enumerate(support, start=1):
        theta = witnesses[k - 1]
        coeff = -sum(
            sp.binomial(D - mi, mk - mi)
            * coeffs[i]
            * theta ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coeffs.append(sp.expand(coeff))

    equations = []
    ms = exponents[-1]
    for theta in witnesses:
        equations.append(
            sp.Poly(
                sp.expand(
                    sum(
                        coeffs[i] * theta ** (ms - exponents[i])
                        for i in range(len(exponents))
                    )
                ),
                X,
                Y,
                domain=sp.ZZ,
            )
        )
    return equations


def eliminate_support(support):
    """Return exact resultant/gcd data for one support triple.

    If F_1=F_2=F_3=0 has a solution (x,y) over C, then x is a common
    zero of Res_y(F_1,F_2) and Res_y(F_1,F_3).  If both resultants are
    nonzero and their gcd in Q[x] is constant, no such solution exists.
    """
    f1, f2, f3 = (p.as_expr() for p in scenario_equations(support))
    r12 = sp.Poly(sp.resultant(f1, f2, Y), X, domain=sp.ZZ)
    r13 = sp.Poly(sp.resultant(f1, f3, Y), X, domain=sp.ZZ)

    if r12.is_zero or r13.is_zero:
        return {"support": support, "status": "unresolved-zero-resultant"}

    common = sp.gcd(r12, r13)
    if common.degree() == 0:
        return {
            "support": support,
            "status": "excluded",
            "resultant_degrees": (r12.degree(), r13.degree()),
            "gcd_degree": 0,
        }
    return {
        "support": support,
        "status": "not-excluded",
        "resultant_degrees": (r12.degree(), r13.degree()),
        "gcd_degree": common.degree(),
    }


def main():
    supports = [(2, m2, m3) for m2, m3 in combinations(range(3, 20), 2)]
    results = [eliminate_support(support) for support in supports]
    excluded = [r for r in results if r["status"] == "excluded"]
    unresolved = [r for r in results if r["status"] != "excluded"]

    print(f"degree: {D}")
    print(f"support triples checked: {len(results)}")
    print(f"excluded by exact resultant gcd: {len(excluded)}")
    print(f"unresolved: {len(unresolved)}")
    for result in unresolved:
        print(result)

    if unresolved:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
