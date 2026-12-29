#!/usr/bin/env python3
"""Fixed-prime exclusion of the degree-20 profile (2,2,4,4,4,4).

The common-prime engine audits every centroid/minimum-valuation chart and
every canonical assignment for Hasse orders 18,17,16,15 at the same prime.
The independent direct-factor/grlex audit is in the companion *_grlex.py.
"""
from __future__ import annotations

import json

from degree20_six_root_common_prime import audit_partition_at_prime

PROFILE = (2, 2, 4, 4, 4, 4)
PRIME = 19
EXPECTED_CHARTS = (
    ((2, 2, 4, 4, 4, 4), 151),
    ((2, 4, 2, 4, 4, 4), 371),
    ((4, 2, 2, 4, 4, 4), 371),
    ((4, 4, 2, 2, 4, 4), 456),
)


def run_audit() -> dict:
    """Certify all 1,349 chart/assignment systems at the one fixed prime 19."""
    result = audit_partition_at_prime(PROFILE, PRIME)
    if not result["common_prime_certificate"]:
        raise AssertionError(result)
    if result["systems_total"] != 1349 or result["systems_checked"] != 1349:
        raise AssertionError(f"unexpected system total: {result}")
    chart_rows = tuple(
        (tuple(row["chart"]), row["systems"])
        for row in result["chart_counts"]
    )
    if chart_rows != EXPECTED_CHARTS:
        raise AssertionError(f"unexpected chart census: {chart_rows}")
    if result["unit_ideals"] != 1349:
        raise AssertionError(f"unexpected unit-ideal count: {result}")
    return result


def main() -> None:
    result = run_audit()
    print(json.dumps(result, indent=2))
    print("PASS: all 1,349 systems are unit ideals over F_19")


if __name__ == "__main__":
    main()
