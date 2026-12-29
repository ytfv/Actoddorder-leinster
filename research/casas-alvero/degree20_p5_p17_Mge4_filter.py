#!/usr/bin/env python3
"""Intersect p=5 degree-20 root profiles with the p=17 M>=4 obstruction.

The p=17 cubic reduction forces a submultiset of non-centroid roots of total
multiplicity two. This is only applied when the maximum root multiplicity
M is at least four. Profiles with M<=3 are left untouched because the
x^17 * cubic reduction used in the proof requires M>=4.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

from degree20_p5_multiplicity_profiles import REDUCTIONS, compatible_profiles


EXPECTED = {
    "U1": {"profiles": 1225, "m_ge_4": 945, "survivors": 933, "excluded": 12},
    "U2": {"profiles": 1225, "m_ge_4": 945, "survivors": 933, "excluded": 12},
    "U3": {"profiles": 1274, "m_ge_4": 974, "survivors": 963, "excluded": 11},
}


def profile_data(profile) -> tuple[list[int], list[int], int]:
    """Return all root multiplicities, non-centroid multiplicities, and M."""
    _, c0, c1, c2 = profile
    centroid_index = next(i for i, multiplicity in enumerate(c0) if multiplicity == 1)
    all_roots = list(c0) + list(c1) + list(c2)
    non_centroid = (
        [m for i, m in enumerate(c0) if i != centroid_index]
        + list(c1)
        + list(c2)
    )
    return all_roots, non_centroid, max(all_roots)


def has_mass_two(multiplicities: list[int]) -> bool:
    """A submultiset of total two is either one double root or two simple roots."""
    return 2 in multiplicities or multiplicities.count(1) >= 2


def analyse(output: Path | None = None) -> dict[str, dict[str, int]]:
    totals: dict[str, dict[str, int]] = {}
    rows: list[dict[str, object]] = []

    for reduction in REDUCTIONS:
        counts = Counter()
        for index, profile in enumerate(compatible_profiles(reduction), start=1):
            _, c0, c1, c2 = profile
            all_roots, non_centroid, max_m = profile_data(profile)
            mass_two = has_mass_two(non_centroid)
            high_multiplicity = max_m >= 4
            p17_survives = (not high_multiplicity) or mass_two

            counts["profiles"] += 1
            counts["m_ge_4"] += high_multiplicity
            counts["m_le_3"] += not high_multiplicity
            counts["noncentroid_mass_two"] += mass_two
            counts["survivors"] += p17_survives
            counts["excluded"] += high_multiplicity and not mass_two

            rows.append({
                "reduction": reduction.name,
                "profile_index": index,
                "c0": ".".join(map(str, c0)),
                "c1": ".".join(map(str, c1)),
                "c2": ".".join(map(str, c2)),
                "root_multiplicities": ".".join(map(str, sorted(all_roots))),
                "noncentroid_multiplicities": ".".join(map(str, sorted(non_centroid))),
                "max_multiplicity": max_m,
                "has_noncentroid_mass_two": int(mass_two),
                "p17_M_ge_4_survives": int(p17_survives),
            })

        result = dict(counts)
        totals[reduction.name] = result
        if result != {
            "profiles": EXPECTED[reduction.name]["profiles"],
            "m_ge_4": EXPECTED[reduction.name]["m_ge_4"],
            "m_le_3": EXPECTED[reduction.name]["profiles"] - EXPECTED[reduction.name]["m_ge_4"],
            "noncentroid_mass_two": EXPECTED[reduction.name]["survivors"]
                - (EXPECTED[reduction.name]["profiles"] - EXPECTED[reduction.name]["m_ge_4"]),
            "survivors": EXPECTED[reduction.name]["survivors"]
                + (EXPECTED[reduction.name]["profiles"] - EXPECTED[reduction.name]["m_ge_4"]),
            "excluded": EXPECTED[reduction.name]["excluded"],
        }:
            raise AssertionError(f"{reduction.name}: unexpected p=17 intersection {result}")

    if output is not None:
        output.parent.mkdir(parents=True, exist_ok=True)
        fields = (
            "reduction", "profile_index", "c0", "c1", "c2",
            "root_multiplicities", "noncentroid_multiplicities",
            "max_multiplicity", "has_noncentroid_mass_two",
            "p17_M_ge_4_survives",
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
        default=Path("degree20_p5_p17_Mge4_profiles.csv"),
    )
    args = parser.parse_args()
    totals = analyse(args.csv)
    total_profiles = sum(v["profiles"] for v in totals.values())
    total_excluded = sum(v["excluded"] for v in totals.values())
    total_high = sum(v["m_ge_4"] for v in totals.values())
    total_low = sum(v["m_le_3"] for v in totals.values())
    print(f"p=5 profiles: {total_profiles}")
    print(f"Profiles with maximum multiplicity M>=4: {total_high}")
    print(f"Profiles with M<=3 (p=17 branch not applied): {total_low}")
    print(f"Excluded in the M>=4 branch by the p=17 necessary condition: {total_excluded}")
    print(f"Profiles remaining after this necessary filter: {total_profiles-total_excluded}")
    for name, result in totals.items():
        print(
            f"{name}: {result['profiles']} total, {result['m_ge_4']} with M>=4, "
            f"{result['excluded']} excluded, "
            f"{result['survivors']} remaining including M<=3"
        )
    print(f"Wrote profile audit to {args.csv}")
    print("Surviving profiles are necessary residue-level possibilities, not lifts.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
