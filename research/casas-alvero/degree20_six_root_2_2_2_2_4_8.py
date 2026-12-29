#!/usr/bin/env python3
"""Exact F_19 exclusion of the degree-20 six-root profile (2,2,2,2,4,8).

The minimum-valuation root is fixed at 1 and the order-19 centroid root at 0.
The four Hasse conditions of orders 18,17,16,15 are encoded as root-difference
elementary symmetric equations e_2,e_3,e_4,e_5. All seven
centroid/minimum-root charts are checked, quotienting only by permutations
of the remaining roots with equal multiplicities.

Requires SymPy 1.14.0. This is a computer-assisted exclusion, not yet a
Lean formalization.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import sympy as sp

from degree20_six_root_profile15 import (
    SYMMETRIC_ORDERS,
    VARIABLES,
    canonical_witness_assignments,
    root_difference_equations,
)
from degree20_six_root_profile_sweep import charted_profiles

PRIME = 19
PROFILE = (2, 2, 2, 2, 4, 8)
EXPECTED_CHART_COUNTS = (776, 371, 371, 371, 151, 371, 151)
RAW_ASSIGNMENT_COUNT = 6**4


def _primitive_integer_polynomial(poly: sp.Poly) -> sp.Poly:
    """Clear rational denominators and integer content without changing zeros."""
    _, integer_poly = poly.clear_denoms(convert=True)
    _, primitive_poly = integer_poly.primitive()
    return primitive_poly


def modular_unit_ideal(
    equations: dict[tuple[int, int], sp.Poly],
    assignment: tuple[int, int, int, int],
) -> bool:
    """Whether the four assigned equations generate the unit ideal over F_19."""
    generators = []
    for bit, symmetric_order in enumerate(SYMMETRIC_ORDERS):
        polynomial = _primitive_integer_polynomial(
            equations[assignment[bit], symmetric_order]
        )
        reduced = sp.Poly(
            polynomial.as_expr(), *VARIABLES, domain=sp.GF(PRIME)
        )
        generators.append(reduced.as_expr())

    basis = sp.groebner(
        generators, *VARIABLES, modulus=PRIME, order="grevlex"
    )
    return any(poly.total_degree() == 0 for poly in basis.polys)


def audit_chart(
    multiplicities: tuple[int, int, int, int, int, int],
) -> dict[str, Any]:
    """Check every canonical witness assignment in one chart."""
    if multiplicities[5] % PRIME == 0:
        raise ValueError("the eliminated root multiplicity must be a 19-adic unit")

    equations = root_difference_equations(multiplicities)
    assignments = canonical_witness_assignments(multiplicities)
    survivors = [
        list(assignment)
        for assignment in assignments
        if not modular_unit_ideal(equations, assignment)
    ]
    return {
        "chart": list(multiplicities),
        "canonical_assignments": len(assignments),
        "raw_labelled_assignments": RAW_ASSIGNMENT_COUNT,
        "unit_ideals": len(assignments) - len(survivors),
        "survivors": survivors,
    }


def run_audit() -> dict[str, Any]:
    """Audit all charts for the unordered partition (8,4,2,2,2,2)."""
    charts = charted_profiles(PROFILE)
    if len(charts) != len(EXPECTED_CHART_COUNTS):
        raise AssertionError(f"expected seven charts, got {charts}")

    results = [
        audit_chart(tuple(chart))  # type: ignore[arg-type]
        for chart in charts
    ]
    counts = tuple(row["canonical_assignments"] for row in results)
    total = sum(counts)
    unit_total = sum(row["unit_ideals"] for row in results)
    survivors = [
        {"chart": row["chart"], "witnesses": assignment}
        for row in results
        for assignment in row["survivors"]
    ]
    if counts != EXPECTED_CHART_COUNTS:
        raise AssertionError(f"chart orbit counts changed: {counts}")
    if total != 2562 or unit_total != total or survivors:
        raise AssertionError(
            f"expected 2,562 unit ideals and no survivors; "
            f"got total={total}, units={unit_total}, "
            f"survivors={survivors[:5]}"
        )

    return {
        "degree": 20,
        "distinct_roots": 6,
        "multiplicity_profile": list(PROFILE),
        "certification_prime": PRIME,
        "charts": results,
        "systems_checked": total,
        "unit_ideals": unit_total,
        "unresolved_systems": len(survivors),
        "status": "profile (2,2,2,2,4,8) excluded",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        help="write the complete per-chart finite-field certificate summary",
    )
    args = parser.parse_args()

    result = run_audit()
    summary = {key: value for key, value in result.items() if key != "charts"}
    print(json.dumps(summary, indent=2))
    for chart in result["charts"]:
        print(
            "chart", chart["chart"],
            "systems", chart["canonical_assignments"],
            "unit ideals", chart["unit_ideals"],
            "survivors", len(chart["survivors"]),
        )
    if args.output:
        args.output.write_text(
            json.dumps(result, indent=2) + "\n", encoding="utf-8"
        )
        print(f"wrote certificate summary: {args.output}")


if __name__ == "__main__":
    main()
