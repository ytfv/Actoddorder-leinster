#!/usr/bin/env python3
"""Exact support-scenario elimination for degree-20 supports {3,m2,m3}.

A centred four-term CA polynomial has the form
  f(X)=X^20+a_3 X^17+a_m2 X^(20-m2)+a_m3 X^(20-m3),
with 3 <= m2 < m3 <= 19 and all displayed support coefficients nonzero.
The three active Hasse-derivative conditions must have three distinct
nonzero witnesses: otherwise {0} plus at most two nonzero witnesses is a
recycling set of size at most three, excluded in degree 20 by Massri.

After scaling the first witness to 1, the triangular witness equations
determine the three coefficients in terms of x,y. The three witness-root
conditions become F1=F2=F3=0. A common solution forces x to be a common root
of Res_y(F1,F2) and Res_y(F1,F3). Every one of the 120 exact resultant gcds
over Q[x] is 1.

This excludes only this support/scenario slice; it is not a proof of the
degree-20 case.
"""
from __future__ import annotations

import argparse
import json
from itertools import combinations

import sympy as sp

DEGREE = 20
X, Y = sp.symbols("x y")


def scenario_equations(
    support: tuple[int, int, int],
) -> tuple[sp.Poly, sp.Poly, sp.Poly]:
    """Construct the three exact witness-root equations in ZZ[x,y]."""
    if not (3 <= support[0] < support[1] < support[2] <= 19):
        raise ValueError("support must satisfy 3 <= m1 < m2 < m3 <= 19")
    exponents = (0, *support)
    witnesses = (sp.Integer(1), X, Y)
    coefficients = [sp.Integer(1)]

    for k, mk in enumerate(support, start=1):
        theta = witnesses[k - 1]
        coefficient = -sum(
            sp.binomial(DEGREE - mi, mk - mi)
            * coefficients[i]
            * theta ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coefficients.append(sp.expand(coefficient))

    largest = support[-1]
    equations = []
    for theta in witnesses:
        equation = sum(
            coefficients[i] * theta ** (largest - exponents[i])
            for i in range(4)
        )
        equations.append(
            sp.Poly(sp.expand(equation), X, Y, domain=sp.ZZ)
        )
    return tuple(equations)


def eliminate_support(support: tuple[int, int, int]) -> dict[str, object]:
    """Exclude a support when the two exact resultant polynomials are coprime."""
    f1, f2, f3 = (poly.as_expr() for poly in scenario_equations(support))
    r12 = sp.Poly(sp.resultant(f1, f2, Y), X, domain=sp.ZZ)
    r13 = sp.Poly(sp.resultant(f1, f3, Y), X, domain=sp.ZZ)

    if r12.is_zero or r13.is_zero:
        return {"support": support, "status": "unresolved-zero-resultant"}

    common = sp.gcd(r12, r13)
    return {
        "support": support,
        "status": "excluded" if common.degree() == 0 else "unresolved-common-factor",
        "resultant_degrees": (r12.degree(), r13.degree()),
        "gcd_degree": common.degree(),
    }


def run_scan() -> dict[str, object]:
    supports = list(combinations(range(4, 20), 2))
    supports = [(3, m2, m3) for m2, m3 in supports]
    results = [eliminate_support(support) for support in supports]
    unresolved = [row for row in results if row["status"] != "excluded"]
    return {
        "degree": DEGREE,
        "smallest_support_exponent": 3,
        "support_triples_checked": len(results),
        "excluded": len(results) - len(unresolved),
        "unresolved": unresolved,
        "resultant_degree_ranges": {
            "R12": (
                min(row["resultant_degrees"][0] for row in results),
                max(row["resultant_degrees"][0] for row in results),
            ),
            "R13": (
                min(row["resultant_degrees"][1] for row in results),
                max(row["resultant_degrees"][1] for row in results),
            ),
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", help="optional path for the complete exact scan")
    args = parser.parse_args()
    result = run_scan()
    print(json.dumps(result, indent=2))
    if result["unresolved"]:
        raise SystemExit(1)
    if result["support_triples_checked"] != 120 or result["excluded"] != 120:
        raise SystemExit("incomplete support scan")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")
    print("PASS")


if __name__ == "__main__":
    main()
