#!/usr/bin/env python3
"""Search for one prime per centroid/witness case, common across all min-root charts.

A prime may depend on the chosen four-witness assignment orbit, but it must
work for every possible valuation-minimal root and every chart assignment
induced by that orbit. This is weaker than requiring one prime for the whole
multiplicity profile, and is still sufficient for the p-adic descent.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from itertools import product
from pathlib import Path
from typing import Any

from degree20_six_root_common_prime import (
    DEFAULT_PRIMES,
    modular_unit_certificate_at_prime,
    validate_prime,
    validate_profile,
)
from degree20_six_root_profile15 import (
    root_difference_equations,
    valid_witness_assignments,
)
from degree20_six_root_profile_sweep import six_root_partitions


WITNESS_COUNT = 4


def _masks(assignment: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * 6
    for bit, root in enumerate(assignment):
        out[root] |= 1 << bit
    return tuple(out)


def _canonical_assignment(
    assignment: tuple[int, int, int, int],
    multiplicities: tuple[int, int, int, int, int, int],
    *,
    centroid_only_fixed: bool,
) -> tuple[int, int, int, int]:
    """Canonicalize under equal-multiplicity permutations of unmarked roots."""
    masks = _masks(assignment)
    if centroid_only_fixed:
        tail = tuple(sorted(
            (multiplicities[j], masks[j]) for j in range(1, 6)
        ))
        canonical_masks = [masks[0], *(mask for _, mask in tail)]
    else:
        tail = tuple(sorted(
            (multiplicities[j], masks[j]) for j in range(2, 6)
        ))
        canonical_masks = [masks[0], masks[1], *(mask for _, mask in tail)]

    return tuple(
        next(j for j, mask in enumerate(canonical_masks) if (mask >> bit) & 1)
        for bit in range(WITNESS_COUNT)
    )


def centroid_witness_assignment_orbits(
    centroided_profile: tuple[int, int, int, int, int, int],
) -> list[dict[str, Any]]:
    """Partition raw witness tuples by relabeling equal-multiplicity tail roots.

    Root 0 is the centroid. Roots 1,...,5 are not yet distinguished by a
    valuation-minimal-root choice. The order-15 witness cannot have
    multiplicity 15, so those impossible tuples are removed before grouping.
    """
    if len(centroided_profile) != 6 or sum(centroided_profile) != 20:
        raise ValueError("centroided profile must have six parts summing to 20")
    if min(centroided_profile) < 1:
        raise ValueError("all multiplicities must be positive")

    buckets: dict[tuple[Any, ...], list[tuple[int, int, int, int]]] = defaultdict(list)
    for assignment in product(range(6), repeat=WITNESS_COUNT):
        if centroided_profile[assignment[3]] == 15:
            continue
        masks = _masks(assignment)
        key = (
            masks[0],
            tuple(sorted(
                (centroided_profile[j], masks[j]) for j in range(1, 6)
            )),
        )
        buckets[key].append(assignment)

    out = []
    for key, members in sorted(buckets.items(), key=lambda item: item[0]):
        canonical_masks = [key[0], *(mask for _, mask in key[1])]
        representative = tuple(
            next(j for j, mask in enumerate(canonical_masks) if (mask >> bit) & 1)
            for bit in range(WITNESS_COUNT)
        )
        out.append({
            "representative": representative,
            "members": tuple(sorted(members)),
        })
    return out


def induced_chart_assignments(
    centroided_profile: tuple[int, int, int, int, int, int],
    orbit_members: tuple[tuple[int, int, int, int], ...],
    normalized_multiplicity: int,
) -> tuple[
    tuple[int, int, int, int, int, int],
    tuple[tuple[int, int, int, int], ...],
]:
    """Transport one uncharted witness orbit into a chosen minimum-root chart.

    One representative root of the requested multiplicity is designated as
    the valuation-minimal root. Every member of the pre-chart orbit is then
    transported and quotiented only by permutations of the remaining
    equal-multiplicity roots.
    """
    candidates = [
        j for j in range(1, 6)
        if centroided_profile[j] == normalized_multiplicity
    ]
    if not candidates:
        raise ValueError("normalized multiplicity does not occur off the centroid")
    normalized_root = candidates[0]
    order = [
        0,
        normalized_root,
        *sorted(
            (j for j in range(1, 6) if j != normalized_root),
            key=lambda j: (centroided_profile[j], j),
        ),
    ]
    chart = tuple(centroided_profile[j] for j in order)
    new_index = {old: new for new, old in enumerate(order)}

    assignments = {
        _canonical_assignment(
            tuple(new_index[j] for j in raw_assignment),
            chart,
            centroid_only_fixed=False,
        )
        for raw_assignment in orbit_members
    }
    return chart, tuple(sorted(assignments))


def assignment_orbit_chart_systems(
    profile: tuple[int, int, int, int, int, int],
) -> list[dict[str, Any]]:
    """Build all chart systems grouped by centroid multiplicity and witness orbit."""
    validate_profile(profile)
    grouped: list[dict[str, Any]] = []

    for centroid_multiplicity in sorted(set(profile)):
        remaining = list(profile)
        remaining.remove(centroid_multiplicity)
        centroided = (centroid_multiplicity, *sorted(remaining))
        orbits = centroid_witness_assignment_orbits(centroided)

        for orbit_index, orbit in enumerate(orbits):
            charts = []
            for normalized_multiplicity in sorted(set(centroided[1:])):
                chart, assignments = induced_chart_assignments(
                    centroided,
                    orbit["members"],
                    normalized_multiplicity,
                )
                charts.append({
                    "normalized_multiplicity": normalized_multiplicity,
                    "chart": chart,
                    "assignments": assignments,
                })
            grouped.append({
                "centroid_multiplicity": centroid_multiplicity,
                "centroided_profile": centroided,
                "orbit_index": orbit_index,
                "representative": orbit["representative"],
                "charts": tuple(charts),
            })

    return grouped


def verify_assignment_orbit_coverage(
    profile: tuple[int, int, int, int, int, int],
) -> dict[str, Any]:
    """Check that these case groups partition every valid chart/witness orbit."""
    groups = assignment_orbit_chart_systems(profile)
    coverage: dict[tuple[int, tuple[int, ...]], set[tuple[int, int, int, int]]] = {}
    owner: dict[
        tuple[int, tuple[int, ...], tuple[int, int, int, int]], int
    ] = {}

    for group in groups:
        c = group["centroid_multiplicity"]
        for row in group["charts"]:
            key = (c, row["chart"])
            coverage.setdefault(key, set())
            for assignment in row["assignments"]:
                owner_key = (c, row["chart"], assignment)
                if owner_key in owner:
                    raise AssertionError(
                        f"duplicate chart system assigned to two witness cases: {owner_key}"
                    )
                owner[owner_key] = group["orbit_index"]
                coverage[key].add(assignment)

    expected_count = 0
    for centroid_multiplicity in sorted(set(profile)):
        remaining = list(profile)
        remaining.remove(centroid_multiplicity)
        centroided = (centroid_multiplicity, *sorted(remaining))
        for normalized_multiplicity in sorted(set(centroided[1:])):
            normalized_root = next(
                j for j in range(1, 6)
                if centroided[j] == normalized_multiplicity
            )
            order = [
                0,
                normalized_root,
                *sorted(
                    (j for j in range(1, 6) if j != normalized_root),
                    key=lambda j: (centroided[j], j),
                ),
            ]
            chart = tuple(centroided[j] for j in order)
            expected = set(valid_witness_assignments(chart))
            actual = coverage.get((centroid_multiplicity, chart), set())
            if actual != expected:
                missing = len(expected - actual)
                extra = len(actual - expected)
                raise AssertionError(
                    f"coverage mismatch for centroid={centroid_multiplicity}, "
                    f"chart={chart}: missing={missing}, extra={extra}"
                )
            expected_count += len(expected)

    if len(owner) != expected_count:
        raise AssertionError(
            f"global coverage mismatch: owned {len(owner)}, expected {expected_count}"
        )
    return {
        "profile": list(profile),
        "centroid_cases": len(set(profile)),
        "assignment_orbits": len(groups),
        "chart_witness_systems": expected_count,
        "coverage": "complete and disjoint",
    }


def audit_assignmentwise_profile(
    profile: tuple[int, int, int, int, int, int],
    primes: tuple[int, ...] = DEFAULT_PRIMES,
) -> dict[str, Any]:
    """Find a prime for each centroid/witness orbit, common across its charts."""
    validate_profile(profile)
    for prime in primes:
        validate_prime(prime)

    groups = assignment_orbit_chart_systems(profile)
    verify_assignment_orbit_coverage(profile)

    chart_equations: dict[tuple[int, ...], dict[tuple[int, int], Any]] = {}
    for group in groups:
        for row in group["charts"]:
            chart = row["chart"]
            if chart not in chart_equations:
                chart_equations[chart] = root_difference_equations(chart)

    certificates = []
    total_systems = 0
    for group in groups:
        systems = sum(len(row["assignments"]) for row in group["charts"])
        total_systems += systems
        chosen_prime = None
        attempts = []
        for prime in primes:
            checked = 0
            first_nonunit = None
            for row in group["charts"]:
                equations = chart_equations[row["chart"]]
                for assignment in row["assignments"]:
                    is_unit, basis_size = modular_unit_certificate_at_prime(
                        equations, assignment, prime
                    )
                    checked += 1
                    if not is_unit:
                        first_nonunit = {
                            "chart": list(row["chart"]),
                            "witnesses_for_orders_18_17_16_15": list(assignment),
                            "groebner_basis_size": basis_size,
                        }
                        break
                if first_nonunit is not None:
                    break
            attempts.append({
                "prime": prime,
                "case_certified": first_nonunit is None,
                "systems_in_case": systems,
                "systems_checked": checked,
                "first_nonunit_system": first_nonunit,
            })
            if first_nonunit is None:
                chosen_prime = prime
                break

        certificates.append({
            "centroid_multiplicity": group["centroid_multiplicity"],
            "centroided_profile": list(group["centroided_profile"]),
            "witness_orbit_representative": list(group["representative"]),
            "systems_in_case": systems,
            "prime": chosen_prime,
            "candidate_attempts": attempts,
        })

    unresolved = [item for item in certificates if item["prime"] is None]
    prime_counts: dict[str, int] = {}
    for item in certificates:
        if item["prime"] is not None:
            prime_counts[str(item["prime"])] = prime_counts.get(str(item["prime"]), 0) + 1

    return {
        "degree": 20,
        "distinct_roots": 6,
        "multiplicity_profile": list(profile),
        "centroid_witness_cases": len(certificates),
        "cases_certified": len(certificates) - len(unresolved),
        "cases_unresolved": len(unresolved),
        "chart_witness_systems": total_systems,
        "systems_per_common_prime": prime_counts,
        "unresolved_cases": unresolved,
        "case_certificates": certificates,
    }


def audit_all_profiles(
    primes: tuple[int, ...] = DEFAULT_PRIMES,
) -> dict[str, Any]:
    results = [
        audit_assignmentwise_profile(profile, primes)
        for profile in six_root_partitions()
    ]
    unresolved_profiles = [
        item for item in results if item["cases_unresolved"]
    ]
    return {
        "degree": 20,
        "distinct_roots": 6,
        "unordered_profiles": len(results),
        "profiles_with_all_witness_cases_certified": len(results) - len(unresolved_profiles),
        "profiles_with_unresolved_witness_cases": len(unresolved_profiles),
        "witness_cases_certified": sum(item["cases_certified"] for item in results),
        "chart_witness_systems": sum(item["chart_witness_systems"] for item in results),
        "profiles": results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--partition",
        help="one sorted six-part profile, e.g. 1,1,1,1,3,13",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="attempt all 90 profiles using one prime per witness case",
    )
    parser.add_argument(
        "--summary-only",
        action="store_true",
        help="check combinatorial coverage without running Groebner computations",
    )
    parser.add_argument(
        "--primes",
        default=",".join(str(prime) for prime in DEFAULT_PRIMES),
        help="comma-separated candidate primes, each required to exceed 15",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="write the full assignment-wise certificate table as JSON",
    )
    args = parser.parse_args()

    primes = tuple(int(piece) for piece in args.primes.split(",") if piece)
    for prime in primes:
        validate_prime(prime)

    if args.summary_only:
        if args.partition or args.all:
            parser.error("--summary-only cannot be combined with --partition or --all")
        profiles = six_root_partitions()
        checks = [verify_assignment_orbit_coverage(profile) for profile in profiles]
        result = {
            "unordered_profiles": len(checks),
            "assignment_orbit_cases": sum(item["assignment_orbits"] for item in checks),
            "chart_witness_systems": sum(item["chart_witness_systems"] for item in checks),
            "coverage": "complete and disjoint for every profile",
        }
    elif args.partition:
        if args.all:
            parser.error("choose either --partition or --all")
        profile = tuple(int(piece) for piece in args.partition.split(","))
        validate_profile(profile)
        result = audit_assignmentwise_profile(profile, primes)
    elif args.all:
        result = audit_all_profiles(primes)
    else:
        parser.error("select --partition, --all, or --summary-only")

    summary = {
        key: value for key, value in result.items()
        if key not in ("profiles", "case_certificates", "unresolved_cases")
    }
    print(json.dumps(summary, indent=2))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"wrote assignment-wise audit: {args.output}")
    if result.get("profiles_with_unresolved_witness_cases", 0):
        raise SystemExit(1)
    if result.get("cases_unresolved", 0):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
