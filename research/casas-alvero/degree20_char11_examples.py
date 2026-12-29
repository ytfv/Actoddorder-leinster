#!/usr/bin/env python3
"""Explicit degree-20 Casas--Alvero polynomials over F_11.

These examples are residual supports encountered in the degree-20
support-size-five p-adic sieve. They demonstrate that a first reduction
modulo 11 cannot exclude these residual supports: each polynomial is a
non-monomial CA polynomial over the algebraic closure of F_11.

They are not characteristic-zero counterexamples and do not establish a
lift to Z_11. In each example H_10(f)=0 identically, illustrating the
positive-characteristic degeneracy at the lost support index m=10.
"""
from __future__ import annotations

from math import comb
from typing import NamedTuple

import sympy as sp

P = 11
X = sp.Symbol("X")


class Example(NamedTuple):
    support: tuple[int, ...]
    coefficients: tuple[int, ...]  # coefficients a_m in increasing support order
    witnesses: tuple[int, ...]     # one witness for each active order 20-m


EXAMPLES = {
    "T_3_5_16_19": Example(
        support=(3, 5, 16, 19),
        coefficients=(4, 4, 8, 5),
        witnesses=(1, 8, 1, 8),
    ),
    "T_3_13_16_19": Example(
        support=(3, 13, 16, 19),
        coefficients=(4, 8, 7, 2),
        witnesses=(1, 1, 1, 3),
    ),
    "T_3_14_16_19": Example(
        support=(3, 14, 16, 19),
        coefficients=(4, 6, 4, 7),
        witnesses=(1, 7, 7, 9),
    ),
}


def polynomial(example: Example) -> sp.Poly:
    coefficients = [0] * 21
    coefficients[20] = 1
    for m, a_m in zip(example.support, example.coefficients):
        coefficients[20 - m] = a_m % P
    return sp.Poly.from_list(list(reversed(coefficients)), gens=X, modulus=P)


def hasse_derivative(poly: sp.Poly, order: int) -> sp.Poly:
    if not 0 <= order <= 20:
        raise ValueError("Hasse derivative order must lie in 0,...,20")
    expression = sum(
        (comb(j, order) % P) * poly.nth(j) * X ** (j - order)
        for j in range(order, 21)
    )
    return sp.Poly(expression, X, modulus=P)


def verify_example(example: Example) -> dict[str, object]:
    f = polynomial(example)
    active_checks = []
    for m, witness in zip(example.support, example.witnesses):
        order = 20 - m
        derivative = hasse_derivative(f, order)
        active_checks.append({
            "support_index": m,
            "derivative_order": order,
            "witness": witness,
            "f_at_witness": int(f.eval(witness)) % P,
            "hasse_at_witness": int(derivative.eval(witness)) % P,
        })

    gcd_degrees = [
        sp.gcd(f, hasse_derivative(f, order)).degree()
        for order in range(1, 20)
    ]
    tenth = hasse_derivative(f, 10)
    return {
        "polynomial": f.as_expr(),
        "active_checks": active_checks,
        "all_19_gcds_nonconstant": all(d >= 1 for d in gcd_degrees),
        "gcd_degrees": gcd_degrees,
        "H10_is_zero": tenth.is_zero,
        "nonmonomial": len(example.support) > 0,
    }


def main() -> None:
    for label, example in EXAMPLES.items():
        result = verify_example(example)
        if not result["all_19_gcds_nonconstant"]:
            raise SystemExit(f"{label}: CA verification failed")
        if not result["H10_is_zero"]:
            raise SystemExit(f"{label}: H_10 is unexpectedly nonzero")
        if any(
            row["f_at_witness"] or row["hasse_at_witness"]
            for row in result["active_checks"]
        ):
            raise SystemExit(f"{label}: active witness check failed")
        print(label, result)


if __name__ == "__main__":
    main()
