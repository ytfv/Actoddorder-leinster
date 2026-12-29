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


def main() -> None:
    q_count = verify_first_switch_near_misses()
    t_count, derivative_count = verify_second_moment_near_misses()
    print(
        "PASS: first-switch near-miss family; "
        f"{q_count} exact QQ polynomials (q=2..20)"
    )
    print(
        "PASS: second-moment near-miss family; "
        f"{t_count} exact QQ polynomials and {derivative_count} "
        "proper Hasse-derivative gcd checks (t=1..15)"
    )


if __name__ == "__main__":
    main()
