#!/usr/bin/env python3
"""Exact witness-system generator for the Casas--Alvero problem.

For a monic degree-d polynomial write
    f(X) = sum_{i=0}^d binom(d,i) b_i X^i,
and
    N_k(X) = (d-k)!/d! * f^(k)(X)
           = sum_{i=k}^d binom(d-k,i-k) b_i X^(i-k).

After translating a root of exact multiplicity m to 0, orders k<m
may be witnessed at 0. Given a proposed witness y_k for each k>=m,
the equation N_k(y_k)=0 determines b_k triangularly, from k=d-1
down to 0. The remaining Casas--Alvero conditions are f(y_k)=0,
together with f(1)=0 after scaling a second distinct root to 1.

This module uses only exact rational arithmetic. It generates/checks
candidate witness tuples; it does NOT perform an exhaustive search and
does not claim a proof of the degree-20 case.
"""

from fractions import Fraction
from math import comb


def build_coefficients(degree, multiplicity, witnesses):
    """Return b[0..degree] from the triangular witness recursion.

    witnesses[k] is the proposed common root for derivative order k,
    for every k in multiplicity..degree-1. For k<multiplicity we use 0.
    Witnesses at orders >= multiplicity are allowed to be zero too.
    """
    d = degree
    m = multiplicity
    if not (2 <= m < d):
        raise ValueError("multiplicity must satisfy 2 <= m < degree")
    missing = [k for k in range(m, d) if k not in witnesses]
    if missing:
        raise ValueError(f"missing witnesses for orders: {missing}")

    b = [Fraction(0) for _ in range(d + 1)]
    b[d] = Fraction(1)
    for k in range(d - 1, -1, -1):
        y = Fraction(0) if k < m else Fraction(witnesses[k])
        b[k] = -sum(
            comb(d - k, i - k) * b[i] * y ** (i - k)
            for i in range(k + 1, d + 1)
        )
    return b


def evaluate_polynomial(degree, b, x):
    """Evaluate f(X)=sum binom(d,i)b_i X^i exactly by Horner's rule."""
    x = Fraction(x)
    value = Fraction(0)
    for i in range(degree, -1, -1):
        value = value * x + comb(degree, i) * b[i]
    return value


def evaluate_normalized_derivative(degree, b, order, x):
    """Evaluate N_k=(d-k)!/d! * f^(k) exactly by Horner's rule."""
    d = degree
    k = order
    if not (0 <= k <= d):
        raise ValueError("derivative order must lie in [0, degree]")
    x = Fraction(x)
    value = Fraction(0)
    for i in range(d, k - 1, -1):
        value = value * x + comb(d - k, i - k) * b[i]
    return value


def audit_witness_tuple(degree, multiplicity, witnesses, second_root=1):
    """Return exact residuals for a proposed normalized witness tuple."""
    d = degree
    m = multiplicity
    b = build_coefficients(d, m, witnesses)
    chosen = {
        k: Fraction(0) if k < m else Fraction(witnesses[k])
        for k in range(d)
    }
    derivative_residuals = {
        k: evaluate_normalized_derivative(d, b, k, chosen[k])
        for k in range(d)
    }
    root_residuals = {
        k: evaluate_polynomial(d, b, witnesses[k])
        for k in range(m, d)
    }
    return {
        "binomial_coefficients": b,
        "exact_multiplicity": b[:m] == [0] * m and b[m] != 0,
        "derivative_residuals": derivative_residuals,
        "witness_root_residuals": root_residuals,
        "second_root_residual": evaluate_polynomial(d, b, second_root),
    }


def self_test():
    # A generic exact rational tuple checks the triangular derivative equations.
    d, m = 8, 3
    witnesses = {k: Fraction(k - 4, k + 2) for k in range(m, d)}
    result = audit_witness_tuple(d, m, witnesses)
    assert result["exact_multiplicity"]
    assert all(v == 0 for v in result["derivative_residuals"].values())

    # The same construction works at the degree-20 target size.
    d, m = 20, 6
    witnesses = {k: Fraction(k - 7, k + 3) for k in range(m, d)}
    result = audit_witness_tuple(d, m, witnesses)
    assert result["exact_multiplicity"]
    assert all(v == 0 for v in result["derivative_residuals"].values())

    # For the trivial polynomial X^d, all derivative witnesses are 0,
    # and the second-root condition fails, as it must.
    d, m = 5, 2
    witnesses = {k: Fraction(0) for k in range(m, d)}
    result = audit_witness_tuple(d, m, witnesses)
    assert result["binomial_coefficients"] == [0, 0, 0, 0, 0, 1]
    assert result["second_root_residual"] == 1
    print("PASS: exact triangular recursion, derivative normalisation, and trivial-case guard")


if __name__ == "__main__":
    self_test()
