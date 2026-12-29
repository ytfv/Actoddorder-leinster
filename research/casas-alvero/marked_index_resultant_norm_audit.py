#!/usr/bin/env python3
"""Exact symbolic audit of the marked-index resultant norm.

Requires SymPy. For delta=1,2,3,4, form
  Qvee(Z) = sum_j a_j Z^j
  (n)_delta * Phi(Z,T)
    = sum_j a_j (T)_j (n-j)_(delta-j) Z^j
and compute their resultant in Z over the polynomial coefficient ring.

The exact all-degree formulas are proved in
marked_index_resultant_norm_20261229.md. This script checks the construction,
degree, leading coefficient, constant coefficient, and root-product sign
with symbolic indeterminates. It is not a finite-degree search for CA
polynomials and does not prove the unrestricted conjecture.
"""

from __future__ import annotations

import sympy as sp


def falling(x: sp.Expr, count: int) -> sp.Expr:
    """Return x_(count) = x(x-1)...(x-count+1)."""
    return sp.prod(x - h for h in range(count))


def audit(delta: int) -> None:
    n, z, T = sp.symbols("n z T")
    a = [sp.Integer(1)] + list(sp.symbols(f"a1:{delta + 1}"))
    qvee = sp.expand(sum(a[j] * z**j for j in range(delta + 1)))

    n_falling = falling(n, delta)
    # This is (n)_delta * Phi(Z,T); all denominators are cleared exactly.
    phi_scaled = sp.expand(sum(
        a[j]
        * falling(T, j)
        * sp.prod(n - h for h in range(j, delta))
        * z**j
        for j in range(delta + 1)
    ))

    resultant = sp.Poly(sp.resultant(qvee, phi_scaled, z), T)
    expected_degree = delta**2
    expected_leading = (-1)**(delta**2) * a[delta]**delta
    expected_constant = a[delta]**delta * n_falling**delta
    expected_root_product = n_falling**delta

    assert resultant.degree() == expected_degree, (
        delta, resultant.degree(), expected_degree
    )
    assert sp.simplify(resultant.LC() - expected_leading) == 0, (
        delta, sp.factor(resultant.LC()), sp.factor(expected_leading)
    )
    actual_constant = sp.factor(resultant.eval(0))
    assert sp.simplify(actual_constant - expected_constant) == 0, (
        delta, actual_constant, sp.factor(expected_constant)
    )

    root_product = sp.factor(
        (-1)**expected_degree * resultant.eval(0) / resultant.LC()
    )
    assert sp.simplify(root_product - expected_root_product) == 0, (
        delta, root_product, sp.factor(expected_root_product)
    )

    print(
        f"delta={delta}: degree={resultant.degree()}, "
        "leading/constant coefficients and root product verified"
    )


def main() -> None:
    for delta in range(1, 5):
        audit(delta)
    print("All exact symbolic marked-index resultant audits passed.")


if __name__ == "__main__":
    main()
