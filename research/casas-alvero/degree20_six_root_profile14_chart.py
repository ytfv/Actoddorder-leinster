#!/usr/bin/env python3
"""Exact modular audit of one degree-20 six-root multiplicity chart.

Chart (1,1,1,1,2,14) means:
- centroid root multiplicity 1, translated to 0;
- minimum-valuation nonzero root multiplicity 1, scaled to 1;
- remaining four roots have sorted multiplicities (1,2,14).

The existing profile-15 engine constructs the four root-difference equations
for Hasse orders 18,17,16,15 and searches exact finite-field unit-ideal
certificates at primes greater than 20.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from degree20_six_root_profile15 import (
    PRIMES,
    audit_profile,
    canonical_witness_assignments,
    valid_witness_assignments,
)

DEFAULT_CHART = (1, 1, 1, 1, 2, 14)


def run(chart: tuple[int, int, int, int, int, int] = DEFAULT_CHART) -> dict:
    if len(chart) != 6 or sum(chart) != 20 or min(chart) < 1:
        raise ValueError("chart must contain six positive multiplicities summing to 20")
    canonical = canonical_witness_assignments(chart)
    valid = valid_witness_assignments(chart)
    if len(canonical) != len(valid):
        raise AssertionError(
            f"candidate pruning changed chart count: {len(canonical)} canonical "
            f"and {len(valid)} valid"
        )

    certificates = audit_profile(chart, primes=PRIMES)
    unresolved = [row for row in certificates if row["prime"] is None]
    if unresolved:
        raise AssertionError(f"unresolved witness systems: {unresolved[:10]}")
    if len(certificates) != len(valid):
        raise AssertionError(
            f"expected {len(valid)} certificates, got {len(certificates)}"
        )

    prime_counts = Counter(row["prime"] for row in certificates)
    if sum(prime_counts.values()) != 776:
        raise AssertionError("certificate prime counts do not sum to 776")
    return {
        "degree": 20,
        "profile": sorted(chart),
        "chart": list(chart),
        "canonical_assignments": len(canonical),
        "valid_assignments": len(valid),
        "unit_ideal_certificates": len(certificates),
        "unresolved": len(unresolved),
        "prime_counts": {str(p): n for p, n in sorted(prime_counts.items())},
        "certificates": certificates,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="write the complete JSON certificate table")
    parser.add_argument("--chart", default="1,1,1,1,2,14", help="six chart multiplicities in order: centroid, normalized root, then the sorted remaining four")
    args = parser.parse_args()
    chart = tuple(int(piece) for piece in args.chart.split(","))
    if len(chart) != 6 or tuple(sorted(chart[2:])) != chart[2:]:
        parser.error("--chart must contain six multiplicities; the last four must be nondecreasing")
    result = run(chart)
    print(json.dumps({k: v for k, v in result.items() if k != "certificates"}, indent=2))
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
