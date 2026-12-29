#!/usr/bin/env python3
"""Fixed-prime modular audit for one complete six-root multiplicity profile.

The whole-profile runner seeks a convenient sufficient certificate: one prime
which makes every chart and every valid high-order witness assignment a unit
ideal. A more flexible proof may split first by centroid multiplicity and the
orbit of a chosen four-witness assignment, then choose one prime per such case;
that prime must still work across every minimum-valuation chart induced by the
case. See Attack 14 and the assignment-wise runner.

Different unordered multiplicity profiles may use different primes.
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
    root_difference_equations,
    valid_witness_assignments,
)
from degree20_six_root_profile_sweep import charted_profiles, six_root_partitions


DEFAULT_PRIMES = (
    17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79,
    83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149,
    151, 157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
)


def validate_profile(profile: tuple[int, ...]) -> None:
    if (
        len(profile) != 6
        or sum(profile) != 20
        or min(profile) < 1
        or tuple(sorted(profile)) != profile
    ):
        raise ValueError("profile must be six nondecreasing positive parts summing to 20")


def validate_prime(prime: int) -> None:
    # Six distinct roots in degree 20 have every multiplicity <= 15.
    # Thus p > 15 makes every multiplicity denominator invertible; it also
    # ensures 20 is invertible, as required for the order-19 centroid root.
    if prime <= 15 or not sp.isprime(prime) or 20 % prime == 0:
        raise ValueError("prime must satisfy p > 15 and p not dividing 20")


def modular_unit_certificate_at_prime(
    equations: dict[tuple[int, int], sp.Poly],
    assignment: tuple[int, int, int, int],
    prime: int,
) -> tuple[bool, int]:
    """Reduce exact QQ equations directly to F_p and test whether the ideal is (1).

    We clear only rational denominators, never integer content. The common
    denominator is a unit for an admissible p, so this preserves the equation
    modulo p. Dividing out a content divisible by p would not be legitimate:
    it can turn a zero reduction into a nonzero polynomial.
    """
    validate_prime(prime)
    generators = []
    for index, symmetric_order in enumerate(SYMMETRIC_ORDERS):
        polynomial = equations[assignment[index], symmetric_order]
        denominator, integral_polynomial = polynomial.clear_denoms(convert=True)
        if int(denominator) % prime == 0:
            raise ValueError(
                f"prime {prime} divides a rational denominator in the chart equations"
            )
        reduced = integral_polynomial.set_domain(sp.GF(prime))
        generators.append(reduced.as_expr())

    basis = sp.groebner(
        generators, *VARIABLES, order="grevlex", modulus=prime
    )
    is_unit = any(
        polynomial.total_degree() == 0 and polynomial.as_expr() != 0
        for polynomial in basis.polys
    )
    return is_unit, len(basis.polys)


def audit_partition_at_prime(
    profile: tuple[int, int, int, int, int, int],
    prime: int,
) -> dict[str, Any]:
    """Test one prime against every chart and witness assignment for a profile."""
    validate_profile(profile)
    validate_prime(prime)

    charts = charted_profiles(profile)
    chart_counts = [
        {
            "chart": list(chart),
            "systems": len(valid_witness_assignments(chart)),
        }
        for chart in charts
    ]
    expected_systems = sum(row["systems"] for row in chart_counts)
    systems_checked = 0
    successful_chart_rows = []

    for chart in charts:
        assignments = valid_witness_assignments(chart)
        equations = root_difference_equations(chart)
        for assignment in assignments:
            is_unit, basis_size = modular_unit_certificate_at_prime(
                equations, assignment, prime
            )
            systems_checked += 1
            if not is_unit:
                return {
                    "multiplicity_profile": list(profile),
                    "prime": prime,
                    "common_prime_certificate": False,
                    "systems_total": expected_systems,
                    "systems_checked": systems_checked,
                    "chart_counts": chart_counts,
                    "first_nonunit_system": {
                        "chart": list(chart),
                        "witnesses_for_orders_18_17_16_15": list(assignment),
                        "groebner_basis_size": basis_size,
                    },
                }
        successful_chart_rows.append({
            "chart": list(chart),
            "systems": len(assignments),
            "unit_ideals": len(assignments),
        })

    if systems_checked != expected_systems:
        raise AssertionError(
            f"internal coverage error: checked {systems_checked}, expected {expected_systems}"
        )
    return {
        "multiplicity_profile": list(profile),
        "prime": prime,
        "common_prime_certificate": True,
        "systems_total": expected_systems,
        "systems_checked": systems_checked,
        "unit_ideals": systems_checked,
        "chart_counts": successful_chart_rows,
    }


def find_profile_common_prime(
    profile: tuple[int, int, int, int, int, int],
    primes: tuple[int, ...] = DEFAULT_PRIMES,
) -> dict[str, Any]:
    """Search for one prime working simultaneously for the whole profile."""
    validate_profile(profile)
    attempts = []
    for prime in primes:
        result = audit_partition_at_prime(profile, prime)
        attempts.append({
            "prime": prime,
            "common_prime_certificate": result["common_prime_certificate"],
            "systems_total": result["systems_total"],
            "systems_checked": result["systems_checked"],
            "first_nonunit_system": result.get("first_nonunit_system"),
        })
        if result["common_prime_certificate"]:
            return {
                "multiplicity_profile": list(profile),
                "common_prime_found": True,
                "common_prime": prime,
                "systems_certified": result["systems_total"],
                "chart_counts": result["chart_counts"],
                "candidate_attempts": attempts,
            }
    return {
        "multiplicity_profile": list(profile),
        "common_prime_found": False,
        "common_prime": None,
        "systems_certified": 0,
        "candidate_attempts": attempts,
    }


def audit_all_profiles(
    primes: tuple[int, ...] = DEFAULT_PRIMES,
) -> dict[str, Any]:
    """Use one fixed prime per unordered profile; primes may differ by profile."""
    profiles = six_root_partitions()
    results = [find_profile_common_prime(profile, primes) for profile in profiles]
    unresolved = [item for item in results if not item["common_prime_found"]]
    return {
        "degree": 20,
        "distinct_roots": 6,
        "unordered_profiles": len(profiles),
        "profiles_with_common_prime": len(results) - len(unresolved),
        "profiles_unresolved": len(unresolved),
        "systems_certified": sum(item["systems_certified"] for item in results),
        "profiles": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--partition",
        help="one sorted profile, e.g. 1,1,1,1,3,13",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="attempt every profile (large computation; one prime is sought per profile)",
    )
    parser.add_argument(
        "--primes",
        default=",".join(str(prime) for prime in DEFAULT_PRIMES),
        help="comma-separated candidate primes, each required to exceed 15",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="write the full candidate-prime audit as JSON",
    )
    args = parser.parse_args()

    primes = tuple(int(piece) for piece in args.primes.split(",") if piece)
    for prime in primes:
        validate_prime(prime)

    if args.partition:
        if args.all:
            parser.error("choose either --partition or --all")
        profile = tuple(int(piece) for piece in args.partition.split(","))
        validate_profile(profile)
        result = find_profile_common_prime(profile, primes)
    elif args.all:
        result = audit_all_profiles(primes)
    else:
        parser.error("select --partition or --all")

    summary = {
        key: value
        for key, value in result.items()
        if key != "profiles"
    }
    print(json.dumps(summary, indent=2))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"wrote fixed-prime audit: {args.output}")
    if result.get("profiles_unresolved", 0):
        raise SystemExit(1)
    if result.get("common_prime_found") is False:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
