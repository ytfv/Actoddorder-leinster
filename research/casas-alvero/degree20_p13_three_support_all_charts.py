#!/usr/bin/env python3
"""Exact characteristic-13 audit of all projective witness charts.

The reduced degree-20 polynomial has support indices {3,4,19}.  Its three
nonzero binomial coefficients are 9, 9, 7 in F_13.  A nonzero reduced
coefficient at index m forces its corresponding Hasse-derivative witness
r_m to be nonzero, because H^[20-m]f(0) = binom(20,m) b_m.

Consequently at least one of r_3, r_4, r_19 is nonzero.  Scaling the variable
by that nonzero witness gives one of the three charts r_3=1, r_4=1, r_19=1.
This script verifies that the three witness equations have no common point
in any chart, using exact Groebner bases over F_13.

SymPy is used only for exact polynomial arithmetic.  A Groebner basis [1]
means that 1 belongs to the generated ideal, so the chart has no point over
the algebraic closure either.
"""

from math import comb

import sympy as sp

P = 13
x, z = sp.symbols("x z")


def reduced_polynomial(r3, r4, r19):
    """Return f(X) from the triangular Hasse-witness recurrence."""
    b3 = -r3**3
    b4 = -r4**4 - 4 * b3 * r4
    b19 = -r19**19 - 7 * b3 * r19**16 - 2 * b4 * r19**15
    X = sp.Symbol("X")
    return sp.Poly(
        X**20 + 9 * b3 * X**17 + 9 * b4 * X**16 + 7 * b19 * X,
        X,
        modulus=P,
    )


def check_chart(name, r3, r4, r19):
    f = reduced_polynomial(r3, r4, r19)
    equations = [
        sp.expand(f.as_expr().subs(f.gens[0], witness))
        for witness in (r3, r4, r19)
    ]
    basis = sp.groebner(equations, x, z, order="lex", modulus=P)
    assert len(basis.polys) == 1 and basis.polys[0].as_expr() == 1, (
        name,
        basis,
    )
    print(f"{name}: Groebner basis is [1] (no point over algebraic closure)")


def main():
    # Check the exact binomial data used in the reduced recurrence.
    assert comb(20, 3) % P == 9
    assert comb(20, 4) % P == 9
    assert comb(20, 19) % P == 7
    assert comb(19, 3) % P == 7
    assert comb(19, 4) % P == 2

    check_chart("r_3 = 1", sp.Integer(1), x, z)
    check_chart("r_4 = 1", x, sp.Integer(1), z)
    check_chart("r_19 = 1", x, z, sp.Integer(1))
    print("All three projective witness charts are empty over F_13bar.")


if __name__ == "__main__":
    main()
