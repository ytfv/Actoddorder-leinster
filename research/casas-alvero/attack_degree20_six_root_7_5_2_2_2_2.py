#!/usr/bin/env python3
"""Exact fixed-prime exclusion scan for the degree-20 profile (7,5,2,2,2,2)."""
from __future__ import annotations

from degree20_six_root_fixed_prime import check_profile

PROFILE = (7, 5, 2, 2, 2, 2)
PRIME = 19
EXPECTED_ORBITS = {
    (2, 2, 7, 5, 2, 2): 776,
    (2, 5, 7, 2, 2, 2): 371,
    (2, 7, 5, 2, 2, 2): 371,
    (5, 2, 7, 2, 2, 2): 371,
    (5, 7, 2, 2, 2, 2): 151,
    (7, 2, 5, 2, 2, 2): 371,
    (7, 5, 2, 2, 2, 2): 151,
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
