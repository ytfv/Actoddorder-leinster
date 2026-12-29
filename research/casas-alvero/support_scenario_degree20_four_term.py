#!/usr/bin/env python3
"""Exact first slice of the degree-20 support-size-four attack.

Three-witness scenarios are checked by rational resultants and a Q[x] gcd.
The all-distinct four-witness scenario has a projective modular certificate:
all four affine charts are checked over GF(p) by exact F5B Groebner bases.

Requires SymPy 1.14.0.
"""
from __future__ import annotations

import argparse
from itertools import combinations
import json

import sympy as sp

D = 20
X, Y, Z = sp.symbols("x y z")


def partitions_of_four_into_three():
    """The six set partitions of {1,2,3,4} into three blocks."""
    return (
        (0, 0, 1, 2),
        (0, 1, 0, 2),
        (0, 1, 1, 2),
        (0, 1, 2, 0),
        (0, 1, 2, 1),
        (0, 1, 2, 2),
    )


def validate_support(support):
    support = tuple(support)
    if (
        len(support) != 4
        or tuple(sorted(support)) != support
        or not (2 <= support[0] < support[1] < support[2] < support[3] <= 19)
    ):
        raise ValueError("support must satisfy 2 <= m1 < m2 < m3 < m4 <= 19")
    return support


def support4_equations(support, blocks):
    """Three-root partition: return the three root equations in ZZ[x,y]."""
    support = validate_support(support)
    blocks = tuple(blocks)
    root_count = max(blocks) + 1
    if len(blocks) != 4 or root_count != 3:
        raise ValueError("blocks must be one of the six partitions into three blocks")

    roots = {0: sp.Integer(1), 1: X, 2: Y}
    theta = [roots[b] for b in blocks]
    exponents = (0, *support)
    coefficients = [sp.Integer(1)]

    for k, mk in enumerate(support, start=1):
        t = theta[k - 1]
        coefficient = -sum(
            sp.binomial(D - mi, mk - mi)
            * coefficients[i]
            * t ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coefficients.append(sp.expand(coefficient))

    top = support[-1]
    equations = []
    for root in (sp.Integer(1), X, Y):
        equations.append(
            sp.Poly(
                sp.expand(
                    root**top
                    + sum(
                        coefficients[i + 1] * root ** (top - support[i])
                        for i in range(4)
                    )
                ),
                X, Y, domain=sp.ZZ,
            )
        )
    return tuple(equations)


def support4_all_distinct_chart(support, normalized_index):
    """All-distinct scenario, with one chosen witness root normalized to 1.

    The four root equations are homogeneous of degree m4 in the four
    witness roots. Each chart theta_k=1 is therefore an affine chart of
    the same projective system.
    """
    support = validate_support(support)
    if normalized_index not in range(4):
        raise ValueError("normalized_index must be 0,1,2,3")

    free_variables = (X, Y, Z)
    roots = []
    next_variable = 0
    for i in range(4):
        if i == normalized_index:
            roots.append(sp.Integer(1))
        else:
            roots.append(free_variables[next_variable])
            next_variable += 1

    exponents = (0, *support)
    coefficients = [sp.Integer(1)]
    for k, mk in enumerate(support):
        t = roots[k]
        coefficient = -sum(
            sp.binomial(D - mi, mk - mi)
            * coefficients[i]
            * t ** (mk - mi)
            for i, mi in enumerate(exponents[: k + 1])
        )
        coefficients.append(sp.expand(coefficient))

    top = support[-1]
    equations = []
    for root in roots:
        equations.append(
            sp.expand(
                root**top
                + sum(
                    coefficients[i + 1] * root ** (top - support[i])
                    for i in range(4)
                )
            )
        )
    return tuple(equations)


def eliminate_three_root_scenario(support, blocks):
    """Exclude one three-root partition if two exact resultants are coprime."""
    f1, f2, f3 = (p.as_expr() for p in support4_equations(support, blocks))
    r12 = sp.Poly(sp.resultant(f1, f2, Y), X, domain=sp.ZZ)
    r13 = sp.Poly(sp.resultant(f1, f3, Y), X, domain=sp.ZZ)

    if r12.is_zero or r13.is_zero:
        return {
            "status": "unresolved-zero-resultant",
            "resultant_degrees": [
                None if r12.is_zero else r12.degree(),
                None if r13.is_zero else r13.degree(),
            ],
        }

    common = sp.gcd(r12, r13)
    return {
        "status": "excluded" if common.degree() == 0 else "not-excluded",
        "resultant_degrees": [r12.degree(), r13.degree()],
        "gcd_degree": common.degree(),
    }


def all_distinct_projective_modular_test(support, prime=1009):
    """Check all four projective charts over GF(prime), using exact F5B.

    If all four chart ideals are unit ideals, the projective system has no
    point over the algebraic closure of GF(prime). The valuation argument in
    the accompanying note then excludes a characteristic-zero projective
    solution as well.
    """
    chart_results = []
    for normalized_index in range(4):
        equations = support4_all_distinct_chart(support, normalized_index)
        basis = sp.groebner(
            equations, X, Y, Z,
            order="grevlex",
            method="f5b",
            domain=sp.GF(prime),
        )
        unit = len(basis.polys) == 1 and basis.polys[0].as_expr() == 1
        chart_results.append({
            "normalized_index": normalized_index,
            "unit_ideal": unit,
            "basis_size": len(basis.polys),
            "basis_degrees": [sp.total_degree(g.as_expr()) for g in basis.polys],
        })
    return {
        "prime": prime,
        "status": "excluded" if all(row["unit_ideal"] for row in chart_results) else "unresolved",
        "charts": chart_results,
    }


def run_three_root_prefix(prefix=(2, 3, 4), last_start=5, last_end=19):
    prefix = tuple(prefix)
    if len(prefix) != 3 or tuple(sorted(prefix)) != prefix:
        raise ValueError("prefix must be an increasing triple")
    if not (2 <= prefix[0] < prefix[1] < prefix[2] < last_start <= last_end <= 19):
        raise ValueError("invalid prefix or last-exponent range")

    cases = []
    for last in range(last_start, last_end + 1):
        support = (*prefix, last)
        for blocks in partitions_of_four_into_three():
            result = eliminate_three_root_scenario(support, blocks)
            cases.append({
                "support": list(support),
                "blocks": list(blocks),
                **result,
            })

    unresolved = [case for case in cases if case["status"] != "excluded"]
    degrees = [
        degree
        for case in cases
        for degree in case.get("resultant_degrees", [])
        if degree is not None
    ]
    return {
        "degree": D,
        "scenario": "four active conditions assigned to exactly three distinct nonzero witnesses",
        "support_prefix": list(prefix),
        "last_exponent_range": [last_start, last_end],
        "supports_checked": last_end - last_start + 1,
        "scenarios_checked": len(cases),
        "excluded": len(cases) - len(unresolved),
        "unresolved": unresolved,
        "resultant_degree_range": [min(degrees), max(degrees)] if degrees else None,
        "cases": cases,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prefix", default="2,3,4",
                        help="fixed first three support indices, e.g. 2,3,4")
    parser.add_argument("--last-start", type=int, default=5)
    parser.add_argument("--last-end", type=int, default=19)
    parser.add_argument("--all-distinct", default=None,
                        help="also test one all-distinct support, e.g. 2,3,4,5")
    parser.add_argument("--prime", type=int, default=1009)
    parser.add_argument("--json", default=None)
    args = parser.parse_args()

    prefix = tuple(int(x) for x in args.prefix.split(","))
    result = run_three_root_prefix(prefix, args.last_start, args.last_end)
    if args.all_distinct:
        support = tuple(int(x) for x in args.all_distinct.split(","))
        result["all_distinct"] = all_distinct_projective_modular_test(support, args.prime)

    print(json.dumps({k: v for k, v in result.items() if k != "cases"}, indent=2))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")
    if result["unresolved"]:
        raise SystemExit(1)
    if "all_distinct" in result and result["all_distinct"]["status"] != "excluded":
        raise SystemExit(2)


if __name__ == "__main__":
    main()
