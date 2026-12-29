#!/usr/bin/env python3
"""Enumerate and audit every six-root multiplicity profile in degree 20.

The exact modular certificate engine is shared with
degree20_six_root_profile15.py. This driver supplies exhaustive outer
enumeration: all 90 unordered partitions of 20 into six positive
multiplicities, every centroid-root and valuation-minimal-root choice, and
all canonical witness assignments for Hasse orders 18, 17, 16, 15.

The complete sweep is opt-in: there are 745,578 canonical witness
assignments before the order-15/multiplicity-15 impossibility is removed,
leaving 745,427 valid systems for modular certification.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from degree20_six_root_profile15 import (
    PRIMES,
    audit_profile,
    canonical_witness_assignments,
    valid_witness_assignments,
)


def integer_partitions(total: int, length: int, minimum: int = 1):
    """Yield nondecreasing positive integer partitions of total into length parts."""
    if length < 1:
        return
    if length == 1:
        if total >= minimum:
            yield (total,)
        return
    largest_first = total // length
    for first in range(minimum, largest_first + 1):
        for tail in integer_partitions(total - first, length - 1, first):
            yield (first,) + tail


def six_root_partitions() -> list[tuple[int, ...]]:
    """All unordered six-part multiplicity profiles of 20."""
    return list(integer_partitions(20, 6))


def charted_profiles(
    multiplicities: tuple[int, int, int, int, int, int],
) -> list[tuple[int, int, int, int, int, int]]:
    """Chart by centroid root, normalized nonzero root, then sorted remaining roots.

    Root 0 is the centroid root and is translated to 0. Root 1 is a nonzero
    root of minimum p-adic valuation and is scaled to 1. The other four
    roots are interchangeable, so only their multiplicities are sorted.
    """
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("a profile must contain six positive parts summing to 20")
    if min(multiplicities) < 1:
        raise ValueError("root multiplicities must be positive")

    charts = set()
    for centroid_index in range(6):
        for normalized_index in range(6):
            if normalized_index == centroid_index:
                continue
            tail = tuple(sorted(
                multiplicities[index]
                for index in range(6)
                if index not in (centroid_index, normalized_index)
            ))
            charts.add((
                multiplicities[centroid_index],
                multiplicities[normalized_index],
                *tail,
            ))
    return sorted(charts)


def chart_system_counts(
    profile: tuple[int, int, int, int, int, int],
) -> list[dict[str, Any]]:
    """Return exact canonical and valid witness-system counts for each chart."""
    rows = []
    for chart in charted_profiles(profile):
        canonical = canonical_witness_assignments(chart)
        valid = valid_witness_assignments(chart)
        rows.append({
            "chart": list(chart),
            "canonical_assignments": len(canonical),
            "valid_assignments": len(valid),
            "order15_multiplicity15_exclusions": len(canonical) - len(valid),
        })
    return rows


def enumeration_summary() -> dict[str, Any]:
    """Count the complete six-root frontier without running Gröbner bases."""
    profiles = six_root_partitions()
    chart_rows = [
        row
        for profile in profiles
        for row in chart_system_counts(profile)
    ]
    return {
        "degree": 20,
        "distinct_roots": 6,
        "unordered_profiles": len(profiles),
        "charted_profiles": len(chart_rows),
        "canonical_witness_systems": sum(
            row["canonical_assignments"] for row in chart_rows
        ),
        "valid_witness_systems": sum(
            row["valid_assignments"] for row in chart_rows
        ),
        "excluded_order15_at_multiplicity15": sum(
            row["order15_multiplicity15_exclusions"] for row in chart_rows
        ),
    }


def audit_partition(
    profile: tuple[int, int, int, int, int, int],
    primes: tuple[int, ...] = PRIMES,
) -> dict[str, Any]:
    """Try exact modular unit-ideal certificates for every chart and assignment."""
    if tuple(sorted(profile)) != profile:
        raise ValueError("the unordered profile must be nondecreasing")
    if len(profile) != 6 or sum(profile) != 20 or min(profile) < 1:
        raise ValueError("profile must be six positive integers summing to 20")

    chart_results = []
    for chart in charted_profiles(profile):
        certificates = audit_profile(chart, primes=primes)
        unresolved = [item for item in certificates if item["prime"] is None]
        chart_results.append({
            "chart": list(chart),
            "canonical_assignments": len(
                canonical_witness_assignments(chart)
            ),
            "certified_assignments": len(certificates) - len(unresolved),
            "unresolved_assignments": unresolved,
            "certificates": certificates,
        })

    unresolved_count = sum(
        len(row["unresolved_assignments"]) for row in chart_results
    )
    return {
        "degree": 20,
        "distinct_roots": 6,
        "multiplicity_profile": list(profile),
        "charted_profiles": len(chart_results),
        "systems_checked": sum(
            row["canonical_assignments"] for row in chart_results
        ),
        "systems_certified": sum(
            row["certified_assignments"] for row in chart_results
        ),
        "systems_unresolved": unresolved_count,
        "charts": chart_results,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--partition",
        type=str,
        help="one sorted six-part profile, e.g. 1,1,1,1,2,14",
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="run every six-root profile (745,427 systems; potentially expensive)",
    )
    parser.add_argument(
        "--summary-only",
        action="store_true",
        help="count all profiles and witness assignments without Gröbner computations",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="write complete certificate JSON for the selected partition or all profiles",
    )
    args = parser.parse_args()

    if args.summary_only:
        if args.partition or args.all:
            parser.error("--summary-only cannot be combined with --partition or --all")
        result = enumeration_summary()
    elif args.partition:
        if args.all:
            parser.error("choose either --partition or --all")
        profile = tuple(int(piece) for piece in args.partition.split(","))
        if len(profile) != 6 or tuple(sorted(profile)) != profile:
            parser.error("--partition must be six nondecreasing comma-separated integers")
        result = audit_partition(profile)
    elif args.all:
        profiles = six_root_partitions()
        results = [audit_partition(profile) for profile in profiles]
        result = {
            "degree": 20,
            "distinct_roots": 6,
            "unordered_profiles": len(profiles),
            "systems_checked": sum(item["systems_checked"] for item in results),
            "systems_certified": sum(item["systems_certified"] for item in results),
            "systems_unresolved": sum(item["systems_unresolved"] for item in results),
            "profiles": results,
        }
    else:
        parser.error("select --partition, --all, or --summary-only")

    summary = {
        key: value for key, value in result.items()
        if key not in ("charts", "profiles")
    }
    print(json.dumps(summary, indent=2))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(result, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"wrote certificate table: {args.output}")
    if result.get("systems_unresolved", 0):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
