#!/usr/bin/env python3
"""Exact characteristic-zero generic-branch certificates for all s=2 supports.

The 120 supports are {1,2,t,u} with 3 <= t < u <= 18.  The underlying
support_four_generic_modular_scan.py computes the two generic-branch
resultants by finite-field interpolation, checks their full Sylvester degree
bounds, and proves a common characteristic-zero divisor using minimum-weight
Sylvester valuations at the irreducible factors of z*Delta.

If a prime has an accidental extra modular gcd factor, the scanner retries
at independent primes. A support is reported as excluded only when one prime
gives a modular gcd equal to the exact characteristic-zero divisor forced
by the valuation bounds. The output records each prime attempt.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys

import sympy as sp

from support_four_generic_modular_scan import scan_support_with_fallback

DEFAULT_PRIME = 65521
DEFAULT_FALLBACK_PRIMES = (65519, 65537)
HEADER = [
    "s", "t", "u", "degree_Delta", "bound_Rs", "degree_Rs_mod",
    "bound_Rt", "degree_Rt_mod", "degree_gcd_mod", "degree_gcd_radical",
    "gcd_radical_supported_on_zDelta", "gcd_mod", "sha256_Rs", "sha256_Rt",
    "degree_guaranteed_common_factor", "exact_charzero_gcd_lift",
    "guaranteed_common_factor", "guaranteed_factor_degree_preserved",
    "factor_valuation_bounds", "lift_prime", "primes_attempted_count",
    "primes_attempted", "attempts_prime_gcd_exact_supported_factor_degree",
]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=DEFAULT_PRIME)
    parser.add_argument(
        "--fallback-primes",
        type=int,
        nargs="*",
        default=list(DEFAULT_FALLBACK_PRIMES),
    )
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--stop", type=int, default=120)
    args = parser.parse_args()

    supports = [
        (2, t, u)
        for t in range(3, 18)
        for u in range(t + 1, 19)
    ]
    if len(supports) != math.comb(16, 2):
        raise AssertionError("support enumeration does not contain 120 cases")
    if not (0 <= args.start < args.stop <= len(supports)):
        parser.error("require 0 <= --start < --stop <= 120")

    primes = [args.prime] + [
        p for p in args.fallback_primes if p != args.prime
    ]
    if len(set(primes)) != len(primes):
        parser.error("primary and fallback primes must be distinct")
    for prime in primes:
        if not sp.isprime(prime):
            parser.error(f"not a prime: {prime}")

    rows = []
    unresolved = []
    fallback_count = 0
    for index, support in enumerate(
        supports[args.start:args.stop], start=args.start
    ):
        row = scan_support_with_fallback(*support, primes)
        rows.append(row)
        if row[15] != 1:
            unresolved.append(row)
        if row[20] > 1:
            fallback_count += 1
        print(
            f"{index + 1}/120 support={support} exact_lift={row[15]} "
            f"prime={row[19]} attempts={row[21]}",
            file=sys.stderr,
            flush=True,
        )

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(HEADER)
    writer.writerows(rows)
    print(
        f"COMPLETE: {len(rows)} supports; exact characteristic-zero "
        f"certificates={len(rows) - len(unresolved)}; "
        f"fallback-prime cases={fallback_count}; unresolved={len(unresolved)}",
        file=sys.stderr,
        flush=True,
    )
    if unresolved:
        raise SystemExit(3)


if __name__ == "__main__":
    main()
