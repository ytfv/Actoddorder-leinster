#!/usr/bin/env python3
"""Exact rational Groebner exclusions for all degree-20 support-three strata.

This is a reproducible computer-algebra calculation, not a Lean theorem and
not a proof of the full Casas-Alvero conjecture.  It uses SymPy over QQ.
"""

from __future__ import annotations

import sympy as sp

X, B, C = sp.symbols("X B C")
EXPECTED_SUPPORTS = (
    (1, 5, 15),
    *((1, 10, k) for k in range(2, 19) if k != 10),
)


def normalized_polynomial(j: int, k: int) -> sp.Expr:
    """Normalize a support-three monic polynomial using its nonzero X term.

    Over an algebraically closed characteristic-zero field, a change
    X -> tX with t^19 equal to the original X coefficient makes that
    coefficient 1.  The remaining two nonzero coefficients are B and C.
    """
    if not (1 < j < 20 and 1 < k < 20 and j != k):
        raise ValueError("support exponents must be distinct and lie in 2..19")
    return X**20 + X + B * X**j + C * X**k


def reduced_hasse_resultants(j: int, k: int) -> tuple[sp.Expr, ...]:
    """Return the three necessary equations after removing forced factors."""
    f = normalized_polynomial(j, k)
    equations: list[sp.Expr] = []

    for order, coefficient in ((1, sp.Integer(1)), (j, B), (k, C)):
        hasse = sp.diff(f, X, order) / sp.factorial(order)
        resultant = sp.resultant(f, hasse, X)

        # At a support index i, the resultant has a forced factor a_i;
        # at i=1 the origin contributes the stronger factor a_1^2.
        forced_factor = coefficient ** (2 if order == 1 else 1)
        quotient = sp.cancel(resultant / forced_factor)
        numerator, denominator = sp.fraction(quotient)
        if denominator != 1:
            raise AssertionError(
                f"forced factor does not divide resultant at derivative {order}"
            )
        if sp.expand(quotient * forced_factor - resultant) != 0:
            raise AssertionError("resultant division failed exact reconstruction")
        equations.append(sp.expand(quotient))

    return tuple(equations)


def certify_support(j: int, k: int) -> None:
    """Verify that the three necessary equations generate the unit ideal."""
    equations = reduced_hasse_resultants(j, k)
    # Build the basis of the first two equations before adjoining the third.
    # In these two-variable systems this staged F5B computation is substantially
    # faster than asking SymPy to process all three dense resultants at once.
    first_basis = sp.groebner(
        equations[:2],
        B,
        C,
        order="grevlex",
        domain=sp.QQ,
        method="f5b",
    )
    third_remainder = first_basis.reduce(equations[2])[1]
    if third_remainder == 0:
        raise AssertionError(
            f"third resultant is redundant for support {{1,{j},{k}}}"
        )
    basis = sp.groebner(
        [*first_basis.polys, third_remainder],
        B,
        C,
        order="grevlex",
        domain=sp.QQ,
        method="f5b",
    )
    if len(basis.polys) != 1 or basis.polys[0].as_expr() != 1:
        raise AssertionError(
            f"support {{1,{j},{k}}} was not excluded; basis={basis.polys!r}"
        )


def main() -> None:
    for support in EXPECTED_SUPPORTS:
        _, j, k = support
        certify_support(j, k)
        print(f"excluded support {support}: Groebner basis [1] over QQ")

    print(f"All {len(EXPECTED_SUPPORTS)} support-three strata excluded exactly.")
    print(
        "This does not exclude support size four or larger and does not "
        "resolve the degree-20 case."
    )


if __name__ == "__main__":
    main()
