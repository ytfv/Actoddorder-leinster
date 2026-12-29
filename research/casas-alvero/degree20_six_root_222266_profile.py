#!/usr/bin/env python3
"""Exact mod-19 exclusion of the six-root degree-20 profile (2,2,2,2,6,6).

The order-19 Hasse derivative root is translated to 0. A nonzero root of
minimum 19-adic valuation is scaled to 1. Four necessary Hasse equations
(orders 18, 17, 16, 15) are reduced over F_19. The centroid relation
eliminates the last of the four remaining root coordinates. All 1,349
witness-orbit systems have unit Groebner ideal in F_19[x,y,z].

This is a profile-specific computer-assisted exclusion. It does not assume
the external global M <= 6 bound and does not solve degree 20.
Requires SymPy 1.14.0.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import sympy as sp

PRIME = 19
DEGREE = 20
PROFILE = (2, 2, 2, 2, 6, 6)
RAW_ASSIGNMENTS = tuple(itertools.product(range(6), repeat=4))
EXPECTED_CHARTS = (
    ((2, 2, 2, 2, 6, 6), ((2, 3), (4, 5)), 456),
    ((2, 6, 2, 2, 2, 6), ((2, 3, 4),), 371),
    ((6, 2, 2, 2, 2, 6), ((2, 3, 4),), 371),
    ((6, 6, 2, 2, 2, 2), ((2, 3, 4, 5),), 151),
)
EXPECTED_TOTAL_SYSTEMS = 1349
X, Y, Z = sp.symbols("x y z")


def chart_configurations():
    """Charts distinguish the centroid and minimum-valuation roots."""
    charts = set()
    for centroid in range(6):
        for normalized in range(6):
            if centroid == normalized:
                continue
            tail = tuple(sorted(
                PROFILE[i] for i in range(6) if i not in (centroid, normalized)
            ))
            multiplicities = (PROFILE[centroid], PROFILE[normalized], *tail)
            groups = tuple(
                tuple(i + 2 for i, value in enumerate(tail) if value == multiplicity)
                for multiplicity in sorted(set(tail))
                if sum(value == multiplicity for value in tail) > 1
            )
            charts.add((multiplicities, groups))
    return sorted(charts)


def group_actions(groups):
    """Permute only equal-multiplicity roots among the four unmarked roots."""
    choices = [tuple(itertools.permutations(group)) for group in groups]
    if not choices:
        return [{i: i for i in range(6)}]
    actions = []
    for selected in itertools.product(*choices):
        action = {i: i for i in range(6)}
        for group, permutation in zip(groups, selected):
            action.update(zip(group, permutation))
        actions.append(action)
    return actions


def canonical_assignments(groups):
    actions = group_actions(groups)
    representatives = {
        min(tuple(action[w] for w in raw) for action in actions)
        for raw in RAW_ASSIGNMENTS
    }
    return sorted(representatives)


def to_modular_polynomial(expression):
    """Reduce a rational polynomial to F_19[x,y,z], rejecting bad denominators."""
    rational = sp.Poly(expression, X, Y, Z, domain=sp.QQ)
    terms = []
    for monomial, coefficient in rational.terms():
        numerator, denominator = map(int, coefficient.as_numer_denom())
        if denominator % PRIME == 0:
            raise ArithmeticError(f"denominator {denominator} is not a 19-adic unit")
        value = numerator * pow(denominator, -1, PRIME) % PRIME
        if value:
            terms.append(value * X**monomial[0] * Y**monomial[1] * Z**monomial[2])
    return sp.expand(sum(terms, sp.Integer(0)))


def hasse_root_difference_equations(multiplicities):
    """Compute H^[k]f(alpha_j)=e_(20-k)(Delta_j), for k=15,...,18."""
    if len(multiplicities) != 6 or sum(multiplicities) != DEGREE:
        raise ValueError("expected six positive root multiplicities summing to 20")
    if multiplicities[-1] % PRIME == 0:
        raise ValueError("the eliminated centroid coefficient is not a 19-adic unit")

    # Root 0 is the centroid; root 1 is the minimum-valuation root scaled to 1.
    last = sp.expand(-(
        multiplicities[1] + multiplicities[2] * X
        + multiplicities[3] * Y + multiplicities[4] * Z
    ) / multiplicities[5])
    roots = [sp.Integer(0), sp.Integer(1), X, Y, Z, last]
    equations = {}

    for j in range(6):
        differences = []
        for ell in range(6):
            if ell != j:
                differences.extend(
                    [sp.expand(roots[j] - roots[ell])] * multiplicities[ell]
                )
        elementary = [sp.Integer(1)] + [sp.Integer(0)] * 5
        for difference in differences:
            for order in range(5, 0, -1):
                elementary[order] = sp.expand(
                    elementary[order] + difference * elementary[order - 1]
                )
        for order in range(2, 6):
            equations[j, order] = to_modular_polynomial(elementary[order])
    return roots, equations


def is_unit_ideal(generators):
    basis = sp.groebner(
        generators, X, Y, Z, order="grevlex", modulus=PRIME
    )
    return any(polynomial.total_degree() == 0 for polynomial in basis.polys)


def audit_chart(multiplicities, groups):
    _, equations = hasse_root_difference_equations(multiplicities)
    assignments = canonical_assignments(groups)
    survivors = []
    for witnesses in assignments:
        # Orders 18, 17, 16, 15 correspond to e_2, e_3, e_4, e_5.
        generators = [
            equations[witnesses[0], 2],
            equations[witnesses[1], 3],
            equations[witnesses[2], 4],
            equations[witnesses[3], 5],
        ]
        if not is_unit_ideal(generators):
            survivors.append(list(witnesses))
    return {
        "chart_multiplicities": list(multiplicities),
        "stabilizer_groups": [list(group) for group in groups],
        "raw_witness_assignments": len(RAW_ASSIGNMENTS),
        "orbit_representatives": len(assignments),
        "unit_ideals": len(assignments) - len(survivors),
        "survivors": survivors,
    }


def audit_all():
    charts = chart_configurations()
    expected = [(m, groups) for m, groups, _ in EXPECTED_CHARTS]
    if charts != expected:
        raise AssertionError(f"unexpected chart enumeration: {charts}")

    results = [audit_chart(m, groups) for m, groups in charts]
    for result, (_, _, expected_count) in zip(results, EXPECTED_CHARTS):
        if result["orbit_representatives"] != expected_count:
            raise AssertionError(f"unexpected orbit count: {result}")
        if result["unit_ideals"] != expected_count or result["survivors"]:
            raise AssertionError(f"a witness system remains: {result}")

    total = sum(result["orbit_representatives"] for result in results)
    if total != EXPECTED_TOTAL_SYSTEMS:
        raise AssertionError(f"expected {EXPECTED_TOTAL_SYSTEMS} systems, got {total}")

    return {
        "degree": DEGREE,
        "prime": PRIME,
        "multiplicity_profile": list(PROFILE),
        "raw_labelled_witness_assignments_per_chart": len(RAW_ASSIGNMENTS),
        "charted_profiles": len(results),
        "systems_checked": total,
        "systems_certified_unit_ideal": sum(r["unit_ideals"] for r in results),
        "systems_unresolved": sum(len(r["survivors"]) for r in results),
        "charts": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the full chart index as JSON")
    args = parser.parse_args()

    result = audit_all()
    summary = {key: value for key, value in result.items() if key != "charts"}
    print(json.dumps(summary, indent=2))
    for chart in result["charts"]:
        print(
            "chart:", chart["chart_multiplicities"],
            "stabilizers:", chart["stabilizer_groups"],
            "orbits:", chart["orbit_representatives"],
            "unit ideals:", chart["unit_ideals"],
            "survivors:", len(chart["survivors"]),
        )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(f"wrote exact check index: {args.output}")
    print("PASS: every witness system for profile (2,2,2,2,6,6) is excluded mod 19")


if __name__ == "__main__":
    main()
