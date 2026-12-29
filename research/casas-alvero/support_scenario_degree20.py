#!/usr/bin/env python3
"""Exact resultant exclusion for all three-term supports in degree 20.

This checks every support S={m1,m2,m3} contained in {2,...,19} in the
scenario where the three active Hasse-derivative conditions are witnessed
by three distinct nonzero roots. The three witnesses are normalized,
using weighted scaling and relabelling, to (1,x,y).

Requires SymPy. All polynomial and gcd calculations are exact over ZZ/QQ.
This is a finite support-size-three exclusion, not a proof of the
degree-20 or unrestricted Casas-Alvero conjecture.
"""

from __future__ import annotations

import argparse
from itertools import combinations
from math import comb

import sympy as sp


DEGREE = 20
X, Y = sp.symbols("x y")


def scenario_equations(support: tuple[int, int, int]) -> tuple[sp.Poly, ...]:
    """Construct the three root equations F_1,F_2,F_3 in ZZ[x,y]."""
    if len(support) != 3 or tuple(sorted(support)) != tuple(support):
        raise ValueError("support must be a strictly increasing triple")
    if not (2 <= support[0] < support[1] < support[2] <= 19):
        raise ValueError("support must be contained in {2,...,19}")

    exponents = (0, *support)
    witnesses = (sp.Integer(1), X, Y)
    coeffs = [sp.Integer(1)]

    # Triangular witness recurrence:
    # a_mk = -sum_{i<k} binom(20-m_i, m_k-m_i) a_mi theta_k^(m_k-m_i).
    for k, mk in enumerate(support, start=1):
        theta = witnesses[k - 1]
        coeff = -sum(
            comb(DEGREE - mi, mk - mi) * coeffs[i] * theta ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coeffs.append(sp.expand(coeff))

    # f(theta_l)=0, after removing the nonzero factor theta_l^(20-m_3).
    equations = []
    largest_support = support[-1]
    for theta in witnesses:
        expression = sum(
            coeffs[i] * theta ** (largest_support - exponents[i])
            for i in range(len(exponents))
        )
        equations.append(sp.Poly(sp.expand(expression), X, Y, domain=sp.ZZ))
    return tuple(equations)


def remove_nonzero_coordinate_monomial(poly: sp.Poly) -> sp.Poly:
    """Remove a common x^a*y^b factor; safe on the witness domain x,y != 0."""
    if poly.is_zero:
        return poly
    min_x = min(monomial[0] for monomial in poly.monoms())
    min_y = min(monomial[1] for monomial in poly.monoms())
    monomial = sp.Poly(X**min_x * Y**min_y, X, Y, domain=sp.ZZ)
    return poly.exquo(monomial)


def eliminate_support(support: tuple[int, int, int]) -> dict:
    """Certify no common zero on (C*)^2 via two exact resultants."""
    F1, F2, F3 = (
        remove_nonzero_coordinate_monomial(F)
        for F in scenario_equations(support)
    )

    R12 = sp.Poly(
        sp.resultant(F1.as_expr(), F2.as_expr(), Y), X, domain=sp.ZZ
    )
    R13 = sp.Poly(
        sp.resultant(F1.as_expr(), F3.as_expr(), Y), X, domain=sp.ZZ
    )

    if R12.is_zero or R13.is_zero:
        return {
            "support": support,
            "status": "unresolved-zero-resultant",
            "resultant_degrees": (
                None if R12.is_zero else R12.degree(),
                None if R13.is_zero else R13.degree(),
            ),
        }

    common = sp.gcd(R12, R13)
    if common.degree() == 0:
        return {
            "support": support,
            "status": "excluded",
            "resultant_degrees": (R12.degree(), R13.degree()),
            "gcd_degree": 0,
        }
    return {
        "support": support,
        "status": "not-excluded",
        "resultant_degrees": (R12.degree(), R13.degree()),
        "gcd_degree": common.degree(),
    }


def scan_supports(min_m1: int = 2, max_m1: int = 17) -> list[dict]:
    """Scan supports whose smallest exponent lies in [min_m1,max_m1]."""
    if not (2 <= min_m1 <= max_m1 <= 17):
        raise ValueError("require 2 <= min_m1 <= max_m1 <= 17")
    supports = [
        S for S in combinations(range(2, 20), 3)
        if min_m1 <= S[0] <= max_m1
    ]
    return [eliminate_support(S) for S in supports]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-m1", type=int, default=2)
    parser.add_argument("--max-m1", type=int, default=17)
    args = parser.parse_args()

    results = scan_supports(args.min_m1, args.max_m1)
    excluded = [result for result in results if result["status"] == "excluded"]
    unresolved = [result for result in results if result["status"] != "excluded"]

    print(f"degree: {DEGREE}")
    print(f"smallest support exponent range: {args.min_m1}..{args.max_m1}")
    print(f"support triples checked: {len(results)}")
    print(f"excluded by exact resultant gcd: {len(excluded)}")
    print(f"unresolved: {len(unresolved)}")
    if unresolved:
        for result in unresolved:
            print(result)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
