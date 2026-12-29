#!/usr/bin/env python3
"""Exact support-stratum test for Casas–Alvero resultants.

Example:
  python support_stratum.py --degree 20 --support 1,2,3

The script tests whether the reduced resultant equations have a common zero
with every supported coefficient nonzero. It uses an auxiliary variable z
and the saturation equation z*prod(a_j)-1 = 0. A unit Groebner basis certifies
that the selected stratum is empty over the algebraic closure of QQ.

Requires SymPy. Large supports can be expensive.
"""
from __future__ import annotations

import argparse
import math
import sympy as sp


def test_support(degree: int, support: tuple[int, ...]) -> bool:
    if degree < 3 or not support:
        raise ValueError("degree must be >= 3 and support must be nonempty")
    if tuple(sorted(set(support))) != support:
        raise ValueError("support must be strictly increasing")
    if support[0] < 1 or support[-1] > degree - 2:
        raise ValueError("support indices must lie in [1, degree-2]")

    x = sp.Symbol("x")
    coeffs = {j: sp.Symbol(f"a{j}") for j in support}
    variables = [coeffs[j] for j in support]
    polynomial = x**degree + sum(coeffs[j] * x**j for j in support)

    equations = []
    for i in support:
        hasse = sp.diff(polynomial, x, i) / sp.factorial(i)
        resultant = sp.factor(sp.resultant(polynomial, hasse, x))
        automatic_factor = coeffs[i] ** (2 if i == 1 else 1)
        reduced = sp.cancel(resultant / automatic_factor)
        if sp.denom(reduced) != 1:
            raise ArithmeticError(f"unexpected non-polynomial quotient for i={i}")
        equations.append(sp.expand(reduced))

    z = sp.Symbol("z")
    saturation = 1 - z * sp.prod(variables)
    basis = sp.groebner(
        equations + [saturation],
        *(variables + [z]),
        order="grevlex",
        domain=sp.QQ,
    )
    is_empty = len(basis.polys) == 1 and basis.polys[0].as_expr() == 1

    print(f"degree={degree}, support={support}")
    print(f"reduced equation total degrees={[sp.Poly(f, *variables).total_degree() for f in equations]}")
    print(f"Groebner basis size={len(basis.polys)}")
    print(f"unit ideal / empty torus stratum={is_empty}")
    if is_empty:
        print("certificate check: Groebner basis is exactly {1}")
    else:
        print("leading monomials:")
        for item in basis.polys:
            print(f"  {item.LM(order=basis.order)}")
    return is_empty


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--degree", type=int, required=True)
    parser.add_argument("--support", type=str, required=True)
    args = parser.parse_args()
    support = tuple(int(part) for part in args.support.split(","))
    test_support(args.degree, support)


if __name__ == "__main__":
    main()
