#!/usr/bin/env python3
"""Exact modular exclusion of the centroid-multiplicity-14 chart.

The six-root profile is (14,2,1,1,1,1).  This chart fixes the centroid
root (multiplicity 14) at 0 and a minimum-valuation nonzero root
(multiplicity 2) at 1.  The remaining four roots are simple.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from itertools import product
from pathlib import Path
from typing import Any

import sympy as sp

from degree20_six_root_profile15 import (
    PRIMES,
    ORDERS,
    SYMMETRIC_ORDERS,
    X,
    Y,
    Z,
    audit_profile,
    canonical_witness_assignments,
    root_difference_equations,
    valid_witness_assignments,
)

CHART = (14, 2, 1, 1, 1, 1)
EXPECTED_ASSIGNMENTS = 151


def _first_occurrence_relabel(
    assignment: tuple[int, int, int, int],
) -> tuple[int, int, int, int]:
    """Canonicalize the four interchangeable simple-root labels independently."""
    relabel: dict[int, int] = {}
    next_label = 2
    result = []
    for root in assignment:
        if root < 2:
            result.append(root)
        else:
            if root not in relabel:
                relabel[root] = next_label
                next_label += 1
            result.append(relabel[root])
    return tuple(result)


def check_orbit_completeness() -> bool:
    """Independently verify the 151 S4-orbits cover all 6^4 labelled assignments."""
    engine_representatives = canonical_witness_assignments(CHART)
    independent_orbits = {
        _first_occurrence_relabel(assignment)
        for assignment in product(range(6), repeat=4)
    }
    represented_orbits = {
        _first_occurrence_relabel(assignment)
        for assignment in engine_representatives
    }
    return (
        len(engine_representatives) == EXPECTED_ASSIGNMENTS
        and len(independent_orbits) == EXPECTED_ASSIGNMENTS
        and represented_orbits == independent_orbits
    )


def check_root_difference_identity() -> bool:
    """Check the Hasse/root-difference identity by direct local expansion.

    At (x,y,z)=(2,3,4), the centroid equation gives w=-11 and the six
    roots are distinct.  For every root and all four Hasse orders, compare
    the coefficient in f(alpha+T) with the corresponding elementary
    symmetric function of the root differences.
    """
    multiplicities = CHART
    roots = (0, 1, 2, 3, 4, -11)
    if sum(m * root for m, root in zip(multiplicities, roots)) != 0:
        return False
    if len(set(roots)) != 6:
        return False

    equations = root_difference_equations(CHART)
    substitutions = {X: 2, Y: 3, Z: 4}
    variable = sp.Symbol("T")
    polynomial = sp.prod(
        (variable - root) ** multiplicity
        for root, multiplicity in zip(roots, multiplicities)
    )

    for j, root in enumerate(roots):
        shifted = sp.Poly(
            sp.expand(polynomial.subs(variable, root + variable)), variable
        )
        for order, symmetric_order in zip(ORDERS, SYMMETRIC_ORDERS):
            direct = shifted.nth(order)
            encoded = equations[j, symmetric_order].as_expr().subs(substitutions)
            if sp.Rational(direct) != sp.Rational(encoded):
                return False
    return True


def run() -> dict[str, Any]:
    """Reproduce every exact finite-field unit-ideal certificate in this chart."""
    if not check_orbit_completeness():
        raise AssertionError("the witness-orbit enumeration is not exhaustive")
    if not check_root_difference_identity():
        raise AssertionError("direct Hasse/root-difference check failed")

    canonical = canonical_witness_assignments(CHART)
    valid = valid_witness_assignments(CHART)
    if len(canonical) != EXPECTED_ASSIGNMENTS or len(valid) != EXPECTED_ASSIGNMENTS:
        raise AssertionError(
            f"expected {EXPECTED_ASSIGNMENTS} assignments, got "
            f"{len(canonical)} canonical and {len(valid)} valid"
        )

    certificates = audit_profile(CHART, primes=PRIMES)
    unresolved = [row for row in certificates if row["prime"] is None]
    if unresolved:
        raise AssertionError(f"unresolved witness systems: {unresolved[:10]}")
    if len(certificates) != EXPECTED_ASSIGNMENTS:
        raise AssertionError(
            f"expected {EXPECTED_ASSIGNMENTS} certificates, got {len(certificates)}"
        )

    prime_counts = Counter(row["prime"] for row in certificates)
    if dict(sorted(prime_counts.items())) != {101: 150, 103: 1}:
        raise AssertionError(f"certificate-prime distribution changed: {dict(prime_counts)}")

    return {
        "degree": 20,
        "unordered_multiplicity_profile": [14, 2, 1, 1, 1, 1],
        "chart": list(CHART),
        "centroid_root_multiplicity": 14,
        "valuation_minimal_root_multiplicity": 2,
        "raw_labelled_witness_assignments": 6**4,
        "symmetry_group": "S4 on the four simple roots",
        "canonical_assignments": len(canonical),
        "valid_assignments": len(valid),
        "unit_ideal_certificates": len(certificates),
        "unresolved": len(unresolved),
        "prime_counts": {str(p): n for p, n in sorted(prime_counts.items())},
        "orbit_audit": "PASS",
        "direct_Hasse_root_difference_audit": "PASS",
        "certificates": certificates,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the full JSON certificate table")
    args = parser.parse_args()
    result = run()
    summary = {key: value for key, value in result.items() if key != "certificates"}
    print(json.dumps(summary, indent=2))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {args.output}")
    print("PASS: all 151 witness systems have exact unit-ideal certificates")


if __name__ == "__main__":
    main()
