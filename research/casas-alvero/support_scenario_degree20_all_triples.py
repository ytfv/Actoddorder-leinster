#!/usr/bin/env python3
"""Exact resultant-gcd exclusion for degree-20 support triples.

For every S={m1,m2,m3} in {2,...,19}, construct the three nonzero-witness
scenario equations from Marashdeh's triangular recurrence, normalise the
first witness to 1, and test two exact resultants.

A support is marked excluded only when both resultants in ZZ[x] are nonzero
and their gcd has degree zero. Then the three root equations have no common
solution in C^2. This is a finite computer-assisted exclusion, not a proof
of the full Casas-Alvero conjecture.

Requires SymPy.
"""
from __future__ import annotations

import argparse
import itertools
import json
from math import comb
from pathlib import Path

import sympy as sp

DEGREE = 20
X, Y = sp.symbols("x y")


def support_triples(min_first_exponent: int = 2):
    """All triples m1<m2<m3 in {min_first_exponent,...,19}."""
    if not 2 <= min_first_exponent <= 17:
        raise ValueError("min_first_exponent must lie between 2 and 17")
    return itertools.combinations(range(min_first_exponent, DEGREE), 3)


def scenario_equations(support: tuple[int, int, int]):
    """Return F_1,F_2,F_3 in ZZ[x,y] for three distinct nonzero witnesses.

    Set m_0=0, a_{m_0}=1. The witnesses for the active Hasse conditions
    indexed by m_1,m_2,m_3 are (1,x,y), respectively. The triangular
    recurrence determines

      a_{m_k} = -sum_{i<k} binom(20-m_i,m_k-m_i)
                         a_{m_i} theta_k^(m_k-m_i).

    Multiplying f(theta_l)=0 by theta_l^m3 clears negative powers and
    gives the returned polynomial F_l.
    """
    support = tuple(support)
    if (
        len(support) != 3
        or tuple(sorted(support)) != support
        or not (2 <= support[0] < support[1] < support[2] <= 19)
    ):
        raise ValueError("support must be a triple 2 <= m1 < m2 < m3 <= 19")

    exponents = (0, *support)
    witnesses = (sp.Integer(1), X, Y)
    coefficients = [sp.Integer(1)]

    for k, mk in enumerate(support, start=1):
        theta = witnesses[k - 1]
        coefficient = -sum(
            comb(DEGREE - mi, mk - mi)
            * coefficients[i]
            * theta ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coefficients.append(sp.expand(coefficient))

    largest_exponent = support[-1]
    equations = []
    for theta in witnesses:
        expression = sp.expand(
            theta**largest_exponent
            + sum(
                coefficients[i] * theta ** (largest_exponent - exponents[i])
                for i in range(1, len(exponents))
            )
        )
        equations.append(sp.Poly(expression, X, Y, domain=sp.ZZ))
    return equations


def eliminate_support(support: tuple[int, int, int]) -> dict:
    """Exact resultant/gcd test for one support triple."""
    f1, f2, f3 = (poly.as_expr() for poly in scenario_equations(support))
    r12 = sp.Poly(sp.resultant(f1, f2, Y), X, domain=sp.ZZ)
    r13 = sp.Poly(sp.resultant(f1, f3, Y), X, domain=sp.ZZ)

    if r12.is_zero or r13.is_zero:
        return {
            "support": list(support),
            "status": "unresolved-zero-resultant",
            "resultant_12_degree": None if r12.is_zero else r12.degree(),
            "resultant_13_degree": None if r13.is_zero else r13.degree(),
        }

    common = sp.gcd(r12, r13)
    return {
        "support": list(support),
        "status": "excluded" if common.degree() == 0 else "not-excluded",
        "resultant_12_degree": r12.degree(),
        "resultant_13_degree": r13.degree(),
        "gcd_degree": common.degree(),
    }


def run(min_first_exponent: int = 2) -> dict:
    results = [eliminate_support(s) for s in support_triples(min_first_exponent)]
    excluded = [r for r in results if r["status"] == "excluded"]
    unresolved = [r for r in results if r["status"] != "excluded"]
    by_first_exponent = {}
    for m1 in range(min_first_exponent, DEGREE - 2):
        block = [r for r in results if r["support"][0] == m1]
        by_first_exponent[str(m1)] = {
            "checked": len(block),
            "excluded": sum(r["status"] == "excluded" for r in block),
            "unresolved": sum(r["status"] != "excluded" for r in block),
        }
    return {
        "degree": DEGREE,
        "min_first_exponent": min_first_exponent,
        "support_triples_checked": len(results),
        "excluded": len(excluded),
        "unresolved": len(unresolved),
        "max_resultant_12_degree": max(
            (r["resultant_12_degree"] or 0 for r in results), default=0
        ),
        "max_resultant_13_degree": max(
            (r["resultant_13_degree"] or 0 for r in results), default=0
        ),
        "by_first_exponent": by_first_exponent,
        "cases": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--min-first-exponent",
        type=int,
        default=2,
        help="2 checks all 816 supports; 3 checks the 680 formerly omitted cases",
    )
    parser.add_argument(
        "--json",
        type=Path,
        help="optional path for the complete per-support result table",
    )
    args = parser.parse_args()

    result = run(args.min_first_exponent)
    summary = {key: value for key, value in result.items() if key != "cases"}
    print(json.dumps(summary, indent=2))

    if args.json:
        args.json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {args.json}")

    if result["unresolved"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
