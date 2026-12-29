#!/usr/bin/env python3
"""Exact support-four resultant audit for the next three (1,2,t,u) families.

This module imports the exact Cramer/resultant engine from
degree20_support_four_high_exponent_families.py in the parent PR branch.
It checks every u in (1,2,8,u), 9 <= u <= 18;
(1,2,9,u), 10 <= u <= 18; and (1,2,10,u), 11 <= u <= 18.
All computations are exact over QQ.
"""
from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import sympy as sp

from degree20_support_four_high_exponent_families import (
    A,
    B,
    C,
    D,
    Z,
    centred_support,
    coincident_branch,
    generic_branch,
)

FAMILIES = {
    "128": {
        "prefix": (1, 2, 8),
        "u_values": tuple(range(9, 19)),
        "q": Z**5 + 2*Z**4 + 3*Z**3 + 4*Z**2 + 5*Z + 6,
        "generic_gcd": Z**32 * (Z - 1)**64
                       * (Z**5 + 2*Z**4 + 3*Z**3 + 4*Z**2 + 5*Z + 6)**12,
        "resultant_degrees": (616, 496),
    },
    "129": {
        "prefix": (1, 2, 9),
        "u_values": tuple(range(10, 19)),
        "q": Z**6 + 2*Z**5 + 3*Z**4 + 4*Z**3 + 5*Z**2 + 6*Z + 7,
        "generic_gcd": Z**31 * (Z - 1)**62
                       * (Z**6 + 2*Z**5 + 3*Z**4 + 4*Z**3 + 5*Z**2 + 6*Z + 7)**11,
        "resultant_degrees": (639, 499),
    },
    "1210": {
        "prefix": (1, 2, 10),
        "u_values": tuple(range(11, 19)),
        "q": Z**7 + 2*Z**6 + 3*Z**5 + 4*Z**4 + 5*Z**3 + 6*Z**2 + 7*Z + 8,
        "generic_gcd": Z**30 * (Z - 1)**60
                       * (Z**7 + 2*Z**6 + 3*Z**5 + 4*Z**4 + 5*Z**3 + 6*Z**2 + 7*Z + 8)**10,
        "resultant_degrees": (660, 500),
    },
}


def support_cases(family: str = "all") -> list[tuple[int, int, int, int]]:
    names = tuple(FAMILIES) if family == "all" else (family,)
    return [
        (*FAMILIES[name]["prefix"], u)
        for name in names
        for u in FAMILIES[name]["u_values"]
    ]


def family_name(support: tuple[int, int, int, int]) -> str:
    prefix = tuple(support[:3])
    for name, data in FAMILIES.items():
        if data["prefix"] == prefix and support[3] in data["u_values"]:
            return name
    raise ValueError(f"support is outside the audited families: {support}")


def expected_z1_solution(support: tuple[int, int, int, int]) -> dict:
    """Solve P(1)=H_1(P)(1)=H_u(P)(1)=0 with C free."""
    _, _, t, u = support
    top = sp.binomial(20, u)
    return {
        A: (t - 2)*C + 18 - (u - 2)*top,
        B: -(t - 1)*C - 19 + (u - 1)*top,
        D: -top,
    }


def audit_support(support: tuple[int, int, int, int]) -> dict:
    name = family_name(support)
    expected = FAMILIES[name]

    delta, singular, Rs, Rt, common = generic_branch(support)
    assert sp.factor(delta.as_expr()) == sp.factor(Z*(Z - 1)**2*expected["q"])
    assert sp.factor(singular.as_expr()) == sp.factor(Z*(Z - 1)**2)
    assert sp.factor(common.as_expr()) == sp.factor(expected["generic_gcd"])
    assert (Rs.degree(), Rt.degree()) == expected["resultant_degrees"]

    solution, coincident_gcd = coincident_branch(support)
    target = expected_z1_solution(support)
    assert all(sp.expand(solution[key] - value) == 0
               for key, value in target.items())
    assert coincident_gcd.degree() == 0

    return {
        "exponents": list(support),
        "centred_support": list(centred_support(support)),
        "family": name,
        "delta": sp.factor(delta.as_expr()).__str__(),
        "singular_consistency_gcd": sp.factor(singular.as_expr()).__str__(),
        "resultant_degrees": [Rs.degree(), Rt.degree()],
        "generic_resultant_gcd": sp.factor(common.as_expr()).__str__(),
        "coincident_branch_gcd_degree": coincident_gcd.degree(),
        "status": "excluded",
    }


def run_audit(family: str = "all") -> dict:
    cases = support_cases(family)
    started = time.perf_counter()
    results = [audit_support(support) for support in cases]
    return {
        "degree": 20,
        "supports_checked": len(results),
        "excluded": sum(row["status"] == "excluded" for row in results),
        "centred_supports": [row["centred_support"] for row in results],
        "elapsed_seconds": round(time.perf_counter() - started, 3),
        "cases": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family", choices=("all", "128", "129", "1210"), default="all")
    parser.add_argument(
        "--json",
        type=Path,
        default=Path("research/casas-alvero/degree20_support_four_next_families.json"),
    )
    args = parser.parse_args()

    result = run_audit(args.family)
    print(json.dumps({key: value for key, value in result.items()
                      if key not in ("cases", "centred_supports")}, indent=2))
    for row in result["cases"]:
        print(json.dumps(row, sort_keys=True))
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(result['cases'])} support records to {args.json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
