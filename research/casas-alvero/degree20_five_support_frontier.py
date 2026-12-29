#!/usr/bin/env python3
"""Independent exact frontier check for degree-20 support size five.

For any rational prime p, the all-roots minimum-valuation descent from
Attack 07 shows that a characteristic-zero CA polynomial with support S
would reduce to a nontrivial CA polynomial with some nonempty support
T subset {m in S : p does not divide binom(20,m)}.

This implementation starts from all 8568 supports, uses only conservative
singleton/pair tests at p=2,3,5,7,11,13,17,19, then applies the exact
mod-13 triple resultant certificates already checked in
degree20_four_support_descent.py. It independently reproduces the 38
unresolved supports listed in Attack 08. It is a frontier audit, not a
support-size-five exclusion.
"""
from __future__ import annotations

from itertools import combinations
import json
from math import comb

from degree20_four_support_descent import (
    FINAL_PRIME,
    pair_possible,
    singleton_possible,
    triple_resultant_certificate,
)

DEGREE = 20
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def residual_subset_may_be_ca(T: tuple[int, ...], p: int) -> bool:
    """Conservative necessary-condition test for a residual support."""
    if not T:
        return False
    if len(T) == 1:
        return singleton_possible(T[0], p)
    if len(T) == 2:
        return pair_possible(T[0], T[1], p)
    return True


def support_can_survive_prime(S: tuple[int, ...], p: int) -> bool:
    """Whether at least one nonempty eligible residual subset is possible."""
    eligible = tuple(m for m in S if comb(DEGREE, m) % p != 0)
    return any(
        residual_subset_may_be_ca(T, p)
        for size in range(1, len(eligible) + 1)
        for T in combinations(eligible, size)
    )


def support_five_frontier() -> dict[str, object]:
    """Enumerate every five-index support and apply the exact safe filters."""
    supports = list(combinations(range(2, DEGREE), 5))
    initial_count = len(supports)
    stages = []
    for p in PRIMES:
        supports = [S for S in supports if support_can_survive_prime(S, p)]
        stages.append({"prime": p, "survivors": len(supports)})

    unresolved = []
    excluded = []
    for S in supports:
        eligible = tuple(m for m in S if comb(DEGREE, m) % FINAL_PRIME != 0)
        if len(eligible) != 3:
            unresolved.append(S)
            continue

        proper_subsets = [
            T
            for size in (1, 2)
            for T in combinations(eligible, size)
            if residual_subset_may_be_ca(T, FINAL_PRIME)
        ]
        if proper_subsets:
            unresolved.append(S)
            continue

        certificate = triple_resultant_certificate(eligible, FINAL_PRIME)
        if certificate["excluded"]:
            excluded.append({
                "original_support": S,
                "mod_13_residual_support": eligible,
                "certificate": certificate,
            })
        else:
            unresolved.append(S)

    return {
        "degree": DEGREE,
        "support_size": 5,
        "initial_supports": initial_count,
        "prime_stages": stages,
        "after_prime_sieve": len(supports),
        "excluded_by_mod_13_triple_certificates": len(excluded),
        "excluded_supports": excluded,
        "unresolved_count": len(unresolved),
        "unresolved_supports": unresolved,
    }


def main() -> None:
    print(json.dumps(support_five_frontier(), indent=2))


if __name__ == "__main__":
    main()
