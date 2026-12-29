"""Exact exclusion of the (4,4,4,4,4) five-root degree-20 profile.

This script handles only the exact equal five-root profile, whose five
multiplicities are all four. No global root-multiplicity bound is assumed;
the exclusion is independent of the unverified degree-20 M <= 6 claim.

The CA conditions at orders 19,18,17,16 imply simultaneous vanishing of
P_1,P_2,P_3,P_4, where P_s is the product over roots of the elementary
symmetric e_s of the repeated root-difference multiset. The order-19
condition fixes the weighted centroid at a root. For equal multiplicities,
translate that root to 0, scale another root to 1, and write the remaining
roots as x,y,z with 1+x+y+z=0, hence z=-1-x-y.

If P_2=P_3=P_4=0, then y is a common root of
Res_x(P_2,P_3) and Res_x(P_2,P_4). The exact rational gcd of these two
resultants is 1, so no such (x,y) exists. An independent Groebner-basis
calculation over QQ also returns the unit ideal.
"""
from __future__ import annotations

import sympy as sp

X, Y = sp.symbols("x y")
MULTIPLICITIES = (4, 4, 4, 4, 4)


def elementary_symmetric(values: list[sp.Expr], order: int) -> sp.Expr:
    e = [sp.Integer(1)] + [sp.Integer(0)] * order
    for value in values:
        for k in range(order, 0, -1):
            e[k] = sp.expand(e[k] + value * e[k - 1])
    return sp.expand(e[order])


def obstruction_polynomials() -> tuple[sp.Poly, sp.Poly, sp.Poly]:
    roots = [sp.Integer(0), sp.Integer(1), X, Y, -1 - X - Y]
    elementary: dict[tuple[int, int], sp.Expr] = {}
    for j in range(5):
        differences: list[sp.Expr] = []
        for ell in range(5):
            if ell != j:
                differences.extend(
                    [sp.expand(roots[j] - roots[ell])] * MULTIPLICITIES[ell]
                )
        for order in (2, 3, 4):
            elementary[j, order] = elementary_symmetric(differences, order)
    return tuple(
        sp.Poly(
            sp.expand(sp.prod(elementary[j, order] for j in range(5))),
            X, Y, domain=sp.QQ
        )
        for order in (2, 3, 4)
    )


def exact_resultant_certificate() -> dict[str, object]:
    p2, p3, p4 = obstruction_polynomials()
    r23 = sp.Poly(sp.resultant(p2, p3, X), Y, domain=sp.QQ)
    r24 = sp.Poly(sp.resultant(p2, p4, X), Y, domain=sp.QQ)
    if r23.is_zero or r24.is_zero:
        raise AssertionError("an elimination resultant vanished identically")
    common = sp.gcd(r23, r24)
    if common.degree() != 0:
        raise AssertionError(f"resultants have nonconstant gcd: {common.as_expr()}")
    return {
        "degrees_P": tuple(p.total_degree() for p in (p2, p3, p4)),
        "terms_P": tuple(len(p.terms()) for p in (p2, p3, p4)),
        "degrees_resultants": (r23.degree(), r24.degree()),
        "terms_resultants": (len(r23.terms()), len(r24.terms())),
        "gcd_degree": common.degree(),
        "gcd": common.as_expr(),
    }


def groebner_unit_certificate() -> bool:
    p2, p3, p4 = obstruction_polynomials()
    basis = sp.groebner([p2.as_expr(), p3.as_expr(), p4.as_expr()],
                        X, Y, order="grevlex", domain=sp.QQ)
    return len(basis.polys) == 1 and basis.polys[0].as_expr() == 1


def main() -> None:
    print(exact_resultant_certificate())
    if not groebner_unit_certificate():
        raise SystemExit("independent Groebner check failed")
    print("Groebner unit-ideal check: PASS")
    print("five-root profile (4,4,4,4,4): EXCLUDED")


if __name__ == "__main__":
    main()
