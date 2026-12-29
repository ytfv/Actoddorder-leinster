#!/usr/bin/env python3
"""Exact fixed-prime exclusion scan for the degree-20 profile (4,4,4,3,3,2)."""
from __future__ import annotations

from degree20_six_root_fixed_prime import check_profile

PROFILE = (4, 4, 4, 3, 3, 2)
PRIME = 19
EXPECTED_ORBITS = {
    (2, 3, 4, 4, 4, 3): 371,
    (2, 4, 4, 4, 3, 3): 456,
    (3, 2, 4, 4, 4, 3): 371,
    (3, 3, 4, 4, 4, 2): 371,
    (3, 4, 4, 4, 3, 2): 776,
    (4, 2, 4, 4, 3, 3): 456,
    (4, 3, 4, 4, 3, 2): 776,
    (4, 4, 4, 3, 3, 2): 776,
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
