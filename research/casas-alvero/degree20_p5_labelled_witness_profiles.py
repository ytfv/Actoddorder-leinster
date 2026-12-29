#!/usr/bin/env python3
"""Retain p=5 residue-class labels for the degree-20 witnesses H_5,H_10,H_15.

This expands the 3,724 unordered root-multiplicity profiles into ordered
choices of actual characteristic-zero roots, constrained only by the exact
residue witness sets of the three quartics U_1,U_2,U_3. It does not impose
unproved equalities between roots with the same residue, nor claim that any
profile lifts to characteristic zero.
"""
from __future__ import annotations

import argparse
import csv
import itertools
from dataclasses import dataclass
from pathlib import Path
from collections import Counter

from degree20_p5_multiplicity_profiles import (
    REDUCTIONS,
    compatible_profiles,
)


@dataclass(frozen=True)
class Root:
    residue: int
    cluster: int
    index: int
    multiplicity: int

    @property
    def key(self) -> tuple[int, int]:
        return (self.cluster, self.index)


def roots_of_profile(profile, reduction) -> tuple[Root, ...]:
    _, c0, c1, c2 = profile
    roots: list[Root] = []
    for cluster, (residue, multiplicities) in enumerate(
        zip(reduction.roots, (c0, c1, c2), strict=True)
    ):
        roots.extend(
            Root(residue, cluster, index, multiplicity)
            for index, multiplicity in enumerate(multiplicities)
        )
    return tuple(roots)


def profile_witness_counts(profile, reduction) -> dict[str, int]:
    roots = roots_of_profile(profile, reduction)
    _, c0, _, _ = profile
    selected_index = next(i for i, m in enumerate(c0) if m == 1)
    centroid = Root(reduction.roots[0], 0, selected_index, 1)

    choices = tuple(
        tuple(root for root in roots if root.residue in allowed_residues)
        for allowed_residues in reduction.witness_residues
    )
    if any(not choice for choice in choices):
        raise AssertionError("a listed residue witness has no root in its cluster")

    counts = Counter()
    for w5, w10, w15 in itertools.product(*choices):
        counts["assignments"] += 1
        keys = (w5.key, w10.key, w15.key)
        distinct = len(set(keys))
        if distinct not in (2, 3):
            raise AssertionError(
                "the order-10 residue must be disjoint from the order-5/15 residue"
            )
        counts[f"distinct_{distinct}"] += 1
        if w5.key == w15.key:
            counts["w5_eq_w15"] += 1
        else:
            counts["w5_neq_w15"] += 1
        if w5.multiplicity > 5:
            counts["w5_automatic_by_multiplicity"] += 1
        if centroid.key in keys:
            counts["centroid_is_an_active_witness"] += 1
        for order, witness in ((5, w5), (10, w10), (15, w15)):
            if witness.key == centroid.key:
                counts[f"centroid_witness_order_{order}"] += 1

    result = {
        "assignments": counts["assignments"],
        "w5_eq_w15": counts["w5_eq_w15"],
        "w5_neq_w15": counts["w5_neq_w15"],
        "w5_multiplicity_6": counts["w5_automatic_by_multiplicity"],
        "centroid_is_an_active_witness": counts["centroid_is_an_active_witness"],
        "centroid_witness_order_5": counts["centroid_witness_order_5"],
        "centroid_witness_order_10": counts["centroid_witness_order_10"],
        "centroid_witness_order_15": counts["centroid_witness_order_15"],
        "distinct_2": counts["distinct_2"],
        "distinct_3": counts["distinct_3"],
    }
    if result["w5_eq_w15"] + result["w5_neq_w15"] != result["assignments"]:
        raise AssertionError("order-5/15 equality cases do not partition assignments")
    if result["distinct_2"] + result["distinct_3"] != result["assignments"]:
        raise AssertionError("distinct-root counts do not partition assignments")
    return result


def analyse(output: Path | None = None) -> dict[str, dict[str, int]]:
    expected = {
        "U1": {
            "profiles": 1225, "assignments": 219219,
            "w5_eq_w15": 38325, "w5_multiplicity_6": 3723,
            "centroid_is_an_active_witness": 35035,
            "distinct_2": 38325, "distinct_3": 180894,
        },
        "U2": {
            "profiles": 1225, "assignments": 219219,
            "w5_eq_w15": 38325, "w5_multiplicity_6": 3723,
            "centroid_is_an_active_witness": 35035,
            "distinct_2": 38325, "distinct_3": 180894,
        },
        "U3": {
            "profiles": 1274, "assignments": 252000,
            "w5_eq_w15": 40880, "w5_multiplicity_6": 3360,
            "centroid_is_an_active_witness": 74480,
            "distinct_2": 40880, "distinct_3": 211120,
        },
    }
    totals: dict[str, dict[str, int]] = {}
    rows = []
    for reduction in REDUCTIONS:
        aggregate = Counter()
        profiles = compatible_profiles(reduction)
        for profile_index, profile in enumerate(profiles, start=1):
            row_counts = profile_witness_counts(profile, reduction)
            aggregate.update(row_counts)
            _, c0, c1, c2 = profile
            rows.append({
                "reduction": reduction.name,
                "profile_index": profile_index,
                "c0": ".".join(map(str, c0)),
                "c1": ".".join(map(str, c1)),
                "c2": ".".join(map(str, c2)),
                **row_counts,
            })
        summary = {"profiles": len(profiles), **dict(aggregate)}
        totals[reduction.name] = summary
        for key, value in expected[reduction.name].items():
            if summary.get(key, 0) != value:
                raise AssertionError(
                    f"{reduction.name} {key}: {summary.get(key, 0)} != {value}"
                )

    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        fields = (
            "reduction", "profile_index", "c0", "c1", "c2",
            "assignments", "w5_eq_w15", "w5_neq_w15",
            "w5_multiplicity_6", "centroid_is_an_active_witness",
            "centroid_witness_order_5", "centroid_witness_order_10",
            "centroid_witness_order_15", "distinct_2", "distinct_3",
        )
        with output.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

    return totals


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--csv", type=Path,
        default=Path("degree20_p5_labelled_witness_profiles.csv"),
    )
    args = parser.parse_args()
    totals = analyse(args.csv)
    total_profiles = sum(row["profiles"] for row in totals.values())
    total_assignments = sum(row["assignments"] for row in totals.values())
    print(f"Profiles: {total_profiles}")
    print(f"Ordered (H_5,H_10,H_15) root assignments: {total_assignments}")
    for name, summary in totals.items():
        print(
            f"{name}: {summary['profiles']} profiles; "
            f"{summary['assignments']} assignments; "
            f"H_5=H_15: {summary['w5_eq_w15']}; "
            f"H_5 multiplicity-six automatic: {summary['w5_multiplicity_6']}; "
            f"centroid used: {summary['centroid_is_an_active_witness']}"
        )
    print(f"Wrote {total_profiles} labelled profile rows to {args.csv}")
    print("These are necessary residue-level possibilities, not liftable examples.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
