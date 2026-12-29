#!/usr/bin/env python3
"""Exact small-degree resultant experiments for the Casas–Alvero conjecture.

Requires SymPy. This is an exploratory verification script, not a proof for
arbitrary degree. All computations are over QQ.
"""
from __future__ import annotations

import argparse
import sympy as sp


def compute(degree: int) -> None:
    if degree < 3:
        raise ValueError("degree must be at least 3")

    x = sp.Symbol("x")
    # After translating the common root of P and P^(n-1) to zero:
    # P = x^n + a_(n-2)x^(n-2) + ... + a_1*x.
    coeffs = {
        j: sp.Symbol(f"a{j}")
        for j in range(1, degree - 1)
    }
    variables = [coeffs[j] for j in sorted(coeffs)]
    polynomial = x**degree + sum(
        coeffs[j] * x**j for j in coeffs
    )

    resultants = []
    print(f"degree {degree}")
    for order in range(1, degree - 1):
        hasse = sp.diff(polynomial, x, order) / sp.factorial(order)
        resultant = sp.factor(sp.resultant(polynomial, hasse, x))
        resultants.append(resultant)
        print(f"  R_{order} = {resultant}")

    basis = sp.groebner(resultants, *variables, order="grevlex", domain=sp.QQ)
    print(f"  Groebner basis size: {len(basis.polys)}")
    print(f"  zero-dimensional: {basis.is_zero_dimensional}")
    print("  leading monomials:")
    for item in basis.polys:
        print(f"    {item.LM(order=basis.order)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-degree", type=int, default=5)
    args = parser.parse_args()
    for n in range(3, args.max_degree + 1):
        compute(n)


if __name__ == "__main__":
    main()
