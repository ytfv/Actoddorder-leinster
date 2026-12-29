#!/usr/bin/env python3
"""Exact symbolic resultant certificate for the delta=4 two-interior branch.

Uses SymPy exact polynomial arithmetic over QQ(M)[A].  It derives the six
allowed witness patterns from the recurrence, forms the two necessary
endpoint equations U_T(A)=V_T(A)=0, computes their resultants, and verifies
the coefficient-sign/Descartes arguments recorded in
two_interior_boundary_delta4.md.

The general exclusion is proved by the symbolic resultant formulas and sign
arguments in the Markdown note.  The finite specializations below are
additional regression tests, not the source of the universal conclusion.
"""
from __future__ import annotations

import sympy as sp

A, M, u = sp.symbols("A M u")
K = sp.QQ.frac_field(M)
DENOMINATOR = (M + 1)**4 * (M + 2)**4 * (M + 3)**4 * (M + 4)**8
ALLOWED = ((2,), (3,), (2, 3), (4,), (2, 4), (3, 4))


def h_coefficients(T: tuple[int, ...]) -> dict[int, sp.Expr]:
    """Return h_r in h(X)=sum h_r X^r from the witness recurrence."""
    selected = set(T)
    z: dict[int, sp.Expr] = {0: sp.Integer(1), 1: sp.Integer(0)}
    b: dict[int, sp.Expr] = {0: sp.Integer(1), 1: sp.Integer(0)}
    for m in range(2, 5):
        if m in selected:
            earlier = [0] + sorted(j for j in selected if j < m)
            z[m] = -sum(sp.binomial(m, j) * z[j] for j in earlier)
            b[m] = z[m]
        else:
            b[m] = sp.Integer(0)
    return {
        4 - m: sp.binomial(4, m) * b[m]
        for m in range(5)
        if b[m] != 0
    }


def inverse_binomial_M_j(j: int) -> sp.Expr:
    """M! j!/(M+j)! = 1/binomial(M+j,j), with no unevaluated binomial."""
    if j == 0:
        return sp.Integer(1)
    return sp.factorial(j) / sp.prod(M + t for t in range(1, j + 1))


def endpoint_polynomials(h: dict[int, sp.Expr]) -> tuple[sp.Poly, sp.Poly]:
    """Exact U,V for f(0)=0 and f(1)=0, over QQ(M)[A]."""
    U = sum(coefficient * A**r / (M + r)
            for r, coefficient in h.items())
    V = sum(
        coefficient * sp.binomial(r, j) * inverse_binomial_M_j(j)
        * A**(r - j) * (1 - A)**j
        for r, coefficient in h.items()
        for j in range(r + 1)
    )
    return (
        sp.Poly(sp.cancel(U), A, domain=K),
        sp.Poly(sp.cancel(V), A, domain=K),
    )


def coefficient_signs(poly: sp.Expr) -> list[int]:
    coefficients = sp.Poly(sp.expand(poly.subs(M, u + 2)), u).all_coeffs()
    return [int(sp.sign(c)) for c in coefficients if c != 0]


def audit() -> None:
    assert ALLOWED == ((2,), (3,), (2, 3), (4,), (2, 4), (3, 4))

    for T in ALLOWED:
        h = h_coefficients(T)
        U, V = endpoint_polynomials(h)

        # These leading coefficients ensure degree-four specialization for
        # every integer M>=2, so the resultant specializes as stated.
        assert sp.factor(U.LC() - 1 / (M + 4)) == 0
        assert sp.factor(V.LC() - M / (M + 4)) == 0
        assert U.degree() == V.degree() == 4

        resultant = sp.factor(U.resultant(V))
        numerator, denominator = map(sp.factor, sp.fraction(resultant))
        assert sp.factor(denominator - DENOMINATOR) == 0

        signs = coefficient_signs(numerator)
        if T == (2, 4):
            # The exceptional numerator has exactly one sign variation
            # after M=u+2.  The sign changes between u=1 and u=2.
            assert signs.count(1) > 0 and signs.count(-1) > 0
            assert sum(x != y for x, y in zip(signs, signs[1:])) == 1
            assert sp.factor(numerator.subs(M, 3)) < 0
            assert sp.factor(numerator.subs(M, 4)) > 0
        else:
            # All coefficients are strictly of one sign, so the numerator
            # cannot vanish for u=M-2 >= 0.
            assert len(set(signs)) == 1

        # Exact specialization regressions, checking the gcd independently.
        for m_value in range(2, 15):
            U_m = sp.Poly(U.as_expr().subs(M, m_value), A, domain=sp.QQ)
            V_m = sp.Poly(V.as_expr().subs(M, m_value), A, domain=sp.QQ)
            assert U_m.degree() == V_m.degree() == 4
            assert sp.gcd(U_m, V_m).degree() == 0

        print(f"T={T}: resultant = {resultant}")
        print(f"    shifted numerator coefficient signs = {signs}")

    q24 = (
        5*M**11 + 95*M**10 + 579*M**9 + 533*M**8
        - 7234*M**7 - 23406*M**6 + 514*M**5 + 80302*M**4
        + 60093*M**3 - 45185*M**2 - 21125*M + 10125
    )
    assert sp.factor(
        q24.subs(M, 2) + 314361
    ) == 0
    assert sp.factor(
        q24.subs(M, 3) + 3702912
    ) == 0
    assert sp.factor(
        q24.subs(M, 4) - 117037737
    ) == 0
    print("PASS: six symbolic resultants and all sign certificates verified")
    print("PASS: direct QQ[A] gcd regression for M=2,...,14 in all six cases")


if __name__ == "__main__":
    audit()
