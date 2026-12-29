#!/usr/bin/env python3
"""Exact fixed-prime exclusion scan for the degree-20 profile (6,4,4,2,2,2)."""
from __future__ import annotations

from degree20_six_root_fixed_prime import check_profile

PROFILE = (6, 4, 4, 2, 2, 2)
PRIME = 19
EXPECTED_ORBITS = {
    (2, 2, 6, 4, 4, 2): 776,
    (2, 4, 6, 4, 2, 2): 776,
    (2, 6, 4, 4, 2, 2): 456,
    (4, 2, 6, 4, 2, 2): 776,
    (4, 4, 6, 2, 2, 2): 371,
    (4, 6, 4, 2, 2, 2): 371,
    (6, 2, 4, 4, 2, 2): 456,
    (6, 4, 4, 2, 2, 2): 371,
}


def main() -> None:
    results = check_profile(PROFILE, EXPECTED_ORBITS, PRIME)
    print("prime:", PRIME)
    print("profile:", PROFILE)
    print("valuation charts:", len(results))
    print("total symmetry-reduced systems:", sum(r["symmetry_orbits"] for r in results))
    print("total unit ideals:", sum(r["unit_ideals"] for r in results))


if __name__ == "__main__":
    main()
