#!/usr/bin/env python3
"""Exact degree-20 exclusion audit for six-root profile (4,4,3,3,3,3).

This profile has four centroid/minimum-valuation charts. The shared exact
Hasse-equation and symmetry helpers live in degree20_six_root_662222.py.
Every 6^4 witness assignment for orders 18,17,16,15 is included modulo the
equal-multiplicity stabilizer of its chart.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

from degree20_six_root_662222 import (
    canonical_assignments,
    equations_for_assignment,
    is_unit_ideal,
)

PRIME = 19
CHARTS = (
    (4, 4, 3, 3, 3, 3),
    (4, 3, 4, 3, 3, 3),
    (3, 4, 4, 3, 3, 3),
    (3, 3, 4, 4, 3, 3),
)
EXPECTED_ORBIT_COUNTS = (151, 371, 371, 456)


def run_audit(
    prime: int = PRIME,
    method: str = "f5b",
    csv_path: Path | None = None,
) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    total = 0

    for chart_number, multiplicities in enumerate(CHARTS, start=1):
        assignments = canonical_assignments(multiplicities)
        expected = EXPECTED_ORBIT_COUNTS[chart_number - 1]
        if len(assignments) != expected:
            raise AssertionError(
                f"chart {chart_number}: expected {expected} witness orbits, "
                f"got {len(assignments)}"
            )

        unit_count = 0
        failures = []
        for position, witnesses in enumerate(assignments, start=1):
            equations = equations_for_assignment(
                multiplicities, witnesses, prime
            )
            unit, basis_size = is_unit_ideal(equations, prime, method)
            total += 1
            unit_count += int(unit)
            rows.append({
                "method": method,
                "prime": prime,
                "chart": chart_number,
                "multiplicities": multiplicities,
                "witnesses": witnesses,
                "unit": unit,
                "basis_size": basis_size,
            })
            if not unit:
                failures.append((witnesses, basis_size))
            if position % 100 == 0:
                print(
                    f"{method} p={prime} chart {chart_number}: "
                    f"{position}/{len(assignments)} checked; unit={unit_count}",
                    flush=True,
                )

        if unit_count != expected or failures:
            raise AssertionError(
                f"chart {chart_number} not excluded: {unit_count}/{expected} "
                f"unit ideals; first failures={failures[:10]}"
            )
        print(
            f"{method} p={prime} chart {chart_number}: "
            f"{unit_count}/{expected} unit ideals",
            flush=True,
        )

    if total != sum(EXPECTED_ORBIT_COUNTS):
        raise AssertionError(f"expected 1349 systems, checked {total}")

    if csv_path is not None:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(
                ("method", "prime", "chart", "m0", "m1", "m2",
                 "m3", "m4", "m5", "w18", "w17", "w16", "w15",
                 "unit_ideal", "groebner_basis_size")
            )
            for row in rows:
                writer.writerow(
                    (row["method"], row["prime"], row["chart"],
                     *row["multiplicities"], *row["witnesses"],
                     int(row["unit"]), row["basis_size"])
                )

    print(
        f"PASS [{method}]: all {total} witness systems have unit Groebner "
        f"basis over F_{prime}."
    )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=PRIME)
    parser.add_argument(
        "--method", choices=("f5b", "buchberger", "both"), default="both"
    )
    parser.add_argument("--csv", type=Path, default=None)
    args = parser.parse_args()

    methods = ("f5b", "buchberger") if args.method == "both" else (args.method,)
    combined = []
    for method in methods:
        path = args.csv
        if path is not None and len(methods) > 1:
            path = path.with_name(f"{path.stem}-{method}{path.suffix}")
        combined.extend(run_audit(args.prime, method, path))

    if len(methods) == 2:
        boundary = sum(EXPECTED_ORBIT_COUNTS)
        if ([r["unit"] for r in combined[:boundary]]
                != [r["unit"] for r in combined[boundary:]]):
            raise AssertionError("f5b and buchberger disagree")
        print("PASS: f5b and buchberger agree on all 1349 systems.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
