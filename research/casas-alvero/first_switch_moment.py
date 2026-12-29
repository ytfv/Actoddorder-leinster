#!/usr/bin/env python3
"""Exact QQ stress tests for first-switch moment arguments.

Requires sympy==1.14.0. No floating-point arithmetic is used.
This verifies finite stress-test ranges, not the general Casas--Alvero theorem.
"""
from __future__ import annotations

from math import comb, factorial

import sympy as sp


X = sp.symbols("X")


def hasse_derivative(poly: sp.Poly, order: int) -> sp.Poly:
    """Return the Hasse derivative (1/order!) * ordinary derivative."""
    if order < 0:
        raise ValueError("Hasse order must be nonnegative")
    if order > poly.degree():
        return sp.Poly(0, X, domain=sp.QQ)
    expression = sp.diff(poly.as_expr(), X, order) / factorial(order)
    return sp.Poly(expression, X, domain=sp.QQ)


def verify_first_switch_near_misses(max_q: int = 20) -> int:
    """G_q fails only the first-switch derivative, for q in [2,max_q]."""
    checked = 0
    for q in range(2, max_q + 1):
        n = q + 2
        f = sp.Poly(X**2 * (X**q - 1), X, domain=sp.QQ)
        h2 = hasse_derivative(f, 2)

        expected = sp.Poly(comb(n, 2) * X**q - 1, X, domain=sp.QQ)
        assert h2 == expected
        assert sp.gcd(f, h2).degree() == 0

        # Every other proper Hasse derivative has zero as a common root.
        for order in range(1, n):
            if order == 2:
                continue
            assert hasse_derivative(f, order).eval(0) == 0

        # The nonzero roots are the q-th roots of unity, so p_q=q and
        # p_1,...,p_{q-1}=0; the first-switch index is q.
        checked += 1
    return checked


def verify_second_moment_near_misses(max_t: int = 15) -> tuple[int, int]:
    """Verify the exact Hasse gcd pattern for a finite range of t."""
    checked_polynomials = 0
    checked_derivatives = 0

    for t in range(1, max_t + 1):
        n = 2 * t + 4
        radius_squared = sp.Rational(2 * t * t + 7 * t + 5, t)
        f_expr = sp.expand(
            X**2 * (X**2 - 1) * (X**2 - radius_squared) ** t
        )
        f = sp.Poly(f_expr, X, domain=sp.QQ)

        # Root-moment and Newton-normalization check.
        p2 = sp.Integer(2) + 2 * t * radius_squared
        assert p2 == n * (n - 1)

        h_n_minus_2 = hasse_derivative(f, n - 2)
        normalized = sp.Poly(
            h_n_minus_2.as_expr() / comb(n, 2), X, domain=sp.QQ
        )
        assert normalized == sp.Poly(X**2 - 1, X, domain=sp.QQ)

        # Independent exact gcd classification for every proper order.
        actual_bad = []
        for order in range(1, n):
            derivative = hasse_derivative(f, order)
            if sp.gcd(f, derivative).degree() == 0:
                actual_bad.append(order)
            checked_derivatives += 1

        predicted_bad = [
            order
            for order in range(1, n)
            if order % 2 == 0 and t <= order <= 2 * t
        ]
        assert actual_bad == predicted_bad, (
            f"t={t}: expected bad orders {predicted_bad}, got {actual_bad}"
        )
        checked_polynomials += 1

    return checked_polynomials, checked_derivatives



def verify_unequal_multiplicity_cancellation() -> None:
    """Check a q=s=3 first-switch pattern with unequal multiplicities."""
    f_expr = sp.expand(X * (X - 1) ** 2 * (X**2 + 2 * X + 3))
    f = sp.Poly(f_expr, X, domain=sp.QQ)
    roots_with_multiplicity = [
        (sp.Integer(1), 2),
        (-1 + sp.sqrt(2) * sp.I, 1),
        (-1 - sp.sqrt(2) * sp.I, 1),
    ]

    moments = [
        sp.simplify(sum(m * root**j for root, m in roots_with_multiplicity))
        for j in (1, 2, 3)
    ]
    assert moments == [0, 0, 12]

    # The first-switch derivative has no common root with f.
    h2 = hasse_derivative(f, 2)
    assert h2 == sp.Poly(10 * X**3 - 4, X, domain=sp.QQ)
    assert sp.gcd(f, h2).degree() == 0

    # Every other proper Hasse order has a common root: 1 for k=1,
    # and 0 for k=3,4.
    assert hasse_derivative(f, 1).eval(1) == 0
    assert hasse_derivative(f, 3).eval(0) == 0
    assert hasse_derivative(f, 4).eval(0) == 0

    # The Lagrange product identity holds for the weighted moment data:
    # p_q = -N*P(0), with P the squarefree polynomial of distinct roots.
    distinct_root_poly = sp.Poly((X - 1) * (X**2 + 2 * X + 3), X, domain=sp.QQ)
    nonzero_root_count = 3
    total_nonzero_multiplicity = 4
    p3 = moments[2]
    assert p3 == -total_nonzero_multiplicity * distinct_root_poly.eval(0)

    # No root of this near-miss satisfies the required CA witness equation
    # alpha^3 = p3/(3*binom(5,3)) = 2/5.
    for root, _multiplicity in roots_with_multiplicity:
        assert sp.simplify(root**3 - sp.Rational(2, 5)) != 0


def main() -> None:
    q_count = verify_first_switch_near_misses()
    t_count, derivative_count = verify_second_moment_near_misses()
    verify_unequal_multiplicity_cancellation()
    print(
        "PASS: first-switch near-miss family; "
        f"{q_count} exact QQ polynomials (q=2..20)"
    )
    print(
        "PASS: second-moment near-miss family; "
        f"{t_count} exact QQ polynomials and {derivative_count} "
        "proper Hasse-derivative gcd checks (t=1..15)"
    )
    print("PASS: unequal-multiplicity q=s=3 cancellation near-miss")


if __name__ == "__main__":
    main()
