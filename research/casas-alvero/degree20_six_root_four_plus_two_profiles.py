#!/usr/bin/env python3
"""Exact F_19 exclusions for two further degree-20 six-root profiles.

Profiles:
  (2,2,2,2,6,6)
  (2,2,4,4,4,4)

For each profile the minimum-valuation root is normalized to 1 and the
order-19 centroid root to 0. The necessary Hasse equations of orders
18,17,16,15 are root-difference elementary symmetric equations e_2,...,e_5.
All four centroid/minimum-root charts are checked, with exact quotienting
by permutations of remaining roots with equal multiplicities.

Requires SymPy 1.14.0. These are computer-assisted exclusions, not yet
formalized in Lean.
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
PROFILES = (
    (2, 2, 2, 2, 6, 6),
    (2, 2, 4, 4, 4, 4),
)
EXPECTED_CHART_COUNTS = {
    (2, 2, 2, 2, 6, 6): (456, 371, 371, 151),
    (2, 2, 4, 4, 4, 4): (151, 371, 371, 456),
}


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
    """Check all canonical witness assignments in one chart."""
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
        "unit_ideals": len(assignments) - len(survivors),
        "survivors": survivors,
    }


def run_audit() -> dict[str, Any]:
    """Audit both unordered multiplicity profiles."""
    profile_results = []
    for profile in PROFILES:
        charts = charted_profiles(profile)
        expected = EXPECTED_CHART_COUNTS[profile]
        if len(charts) != len(expected):
            raise AssertionError(f"unexpected charts for {profile}: {charts}")
        chart_results = [
            audit_chart(tuple(chart))  # type: ignore[arg-type]
            for chart in charts
        ]
        counts = tuple(row["canonical_assignments"] for row in chart_results)
        total = sum(counts)
        units = sum(row["unit_ideals"] for row in chart_results)
        survivors = [
            {"chart": row["chart"], "witnesses": assignment}
            for row in chart_results
            for assignment in row["survivors"]
        ]
        if counts != expected or total != 1349 or units != total or survivors:
            raise AssertionError(
                f"profile {profile}: counts={counts}, units={units}, "
                f"survivors={survivors[:5]}"
            )
        profile_results.append({
            "multiplicity_profile": list(profile),
            "charts": chart_results,
            "systems_checked": total,
            "unit_ideals": units,
            "unresolved_systems": len(survivors),
        })

    return {
        "degree": 20,
        "distinct_roots": 6,
        "certification_prime": PRIME,
        "profiles": profile_results,
        "systems_checked": sum(row["systems_checked"] for row in profile_results),
        "unit_ideals": sum(row["unit_ideals"] for row in profile_results),
        "unresolved_systems": sum(row["unresolved_systems"] for row in profile_results),
        "status": "both listed six-root profiles excluded",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        help="write the complete per-chart certificate summary to JSON",
    )
    args = parser.parse_args()
    result = run_audit()
    summary = {key: value for key, value in result.items() if key != "profiles"}
    print(json.dumps(summary, indent=2))
    for profile in result["profiles"]:
        print(
            "profile", tuple(profile["multiplicity_profile"]),
            "systems", profile["systems_checked"],
            "unit ideals", profile["unit_ideals"],
            "survivors", profile["unresolved_systems"],
        )
        for chart in profile["charts"]:
            print(
                "  chart", chart["chart"],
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
