#!/usr/bin/env python3
"""Exact elimination for degree-20 support triples with minimum exponent 3.

This covers S={3,m2,m3}, 4 <= m2 < m3 <= 19, in the scenario where the
three active Hasse-derivative conditions have three distinct nonzero roots
as witnesses. It uses the exact triangular recurrence from Marashdeh,
Theorem 4.1, then eliminates y by two resultants and checks their gcd in Q[x].

The script is deliberately limited to this support/scenario slice.
"""
from __future__ import annotations

import argparse
from itertools import combinations
import json

import sympy as sp

D = 20
X, Y = sp.symbols("x y")


def scenario_equations(support: tuple[int, int, int]) -> tuple[sp.Poly, sp.Poly, sp.Poly]:
    """Construct the three exact root equations F_1,F_2,F_3 in ZZ[x,y]."""
    if len(support) != 3 or tuple(sorted(support)) != support:
        raise ValueError("support must be a strictly increasing triple")
    if support[0] != 3 or not (4 <= support[1] < support[2] <= 19):
        raise ValueError("this script covers S={3,m2,m3}, 4<=m2<m3<=19")

    exponents = (0, *support)
    witnesses = (sp.Integer(1), X, Y)
    coeffs = [sp.Integer(1)]

    for k, mk in enumerate(support, start=1):
        theta = witnesses[k - 1]
        coeff = -sum(
            sp.binomial(D - mi, mk - mi) * coeffs[i] * theta ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coeffs.append(sp.expand(coeff))

    highest_support = support[-1]
    return tuple(
        sp.Poly(
            sp.expand(sum(
                coeffs[i] * theta ** (highest_support - exponents[i])
                for i in range(len(exponents))
            )),
            X, Y, domain=sp.ZZ,
        )
        for theta in witnesses
    )


def eliminate_support(support: tuple[int, int, int]) -> dict[str, object]:
    """Exclude a support if the two exact elimination resultants are coprime."""
    f1, f2, f3 = (p.as_expr() for p in scenario_equations(support))
    r12 = sp.Poly(sp.resultant(f1, f2, Y), X, domain=sp.ZZ)
    r13 = sp.Poly(sp.resultant(f1, f3, Y), X, domain=sp.ZZ)

    if r12.is_zero or r13.is_zero:
        return {"support": support, "status": "unresolved-zero-resultant"}

    common = sp.gcd(r12, r13)
    if common.degree() == 0:
        return {
            "support": support,
            "status": "excluded",
            "resultant_degrees": (r12.degree(), r13.degree()),
            "gcd_degree": 0,
        }
    return {
        "support": support,
        "status": "not-excluded",
        "resultant_degrees": (r12.degree(), r13.degree()),
        "gcd_degree": common.degree(),
    }


def all_supports() -> list[tuple[int, int, int]]:
    return [(3, m2, m3) for m2, m3 in combinations(range(4, 20), 2)]


def run_all() -> dict[str, object]:
    results = [eliminate_support(support) for support in all_supports()]
    unresolved = [r for r in results if r["status"] != "excluded"]
    return {
        "degree": D,
        "minimum_support_exponent": 3,
        "support_size": 3,
        "scenario": "three distinct nonzero witnesses, one for each active condition",
        "total": len(results),
        "excluded": len(results) - len(unresolved),
        "unresolved": unresolved,
        "cases": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", help="write the complete case table as JSON")
    args = parser.parse_args()
    result = run_all()
    print(json.dumps({k: v for k, v in result.items() if k != "cases"}, indent=2))
    if result["unresolved"]:
        for row in result["unresolved"]:
            print(row)
        raise SystemExit(1)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")
    print("PASS: every support triple in this slice is excluded")


if __name__ == "__main__":
    main()
