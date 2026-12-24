#!/usr/bin/env python3
"""Search C3-semidirect cyclic-square cores with split eigenspaces.

We search groups of the form
    B = (H0 x H1 x H2) semidirect C3,
where each Hi is finite abelian of odd order, every prime divisor is
1 mod 3, C3 acts trivially on H0, and acts by primitive cube-root
scalars on H1 and H2 (the two nontrivial characters).

For a p-primary type lambda, S_p(lambda) is the sum of the orders of
all subgroups of the corresponding finite abelian p-group.  Since the
three C3-isotypic components are distinct, every C3-invariant subgroup
splits across them.  The normal-subgroup sum is therefore

    D(B) = D(H0) * (D(H1) * D(H2) + 3*|H1|*|H2|),

and |B| = 3*|H0|*|H1|*|H2|.

This is an exact exhaustive search within this family, not a search
over all finite groups.  Requires sympy.
"""

from __future__ import annotations

import argparse
from functools import lru_cache
from itertools import product
from math import isqrt

import sympy as sp


def partitions(n: int, max_part: int | None = None):
    if n == 0:
        yield ()
        return
    if max_part is None:
        max_part = n
    for k in range(min(n, max_part), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def conjugate(partition: tuple[int, ...]) -> tuple[int, ...]:
    if not partition:
        return ()
    return tuple(
        sum(1 for part in partition if part >= i)
        for i in range(1, partition[0] + 1)
    )


def gaussian_binomial(n: int, k: int, p: int) -> int:
    if k < 0 or k > n:
        return 0
    numerator = denominator = 1
    for i in range(k):
        numerator *= p ** (n - i) - 1
        denominator *= p ** (k - i) - 1
    return numerator // denominator


@lru_cache(maxsize=None)
def subgroup_order_sum(partition: tuple[int, ...], p: int) -> int:
    """Sum of subgroup orders in an abelian p-group of type partition."""
    conjugate_partition = conjugate(partition)
    total = 0
    for exponent in range(sum(partition) + 1):
        for mu in partitions(exponent):
            padded_lam = partition + (0,) * max(0, len(mu) - len(partition))
            padded_mu = mu + (0,) * max(0, len(partition) - len(mu))
            if any(a > b for a, b in zip(padded_mu, padded_lam)):
                continue
            mu_conjugate = conjugate(mu)
            length = max(len(conjugate_partition), len(mu_conjugate))
            lam = conjugate_partition + (0,) * (length + 1 - len(conjugate_partition))
            nu = mu_conjugate + (0,) * (length + 1 - len(mu_conjugate))
            count = 1
            for i in range(length):
                count *= p ** (nu[i + 1] * (lam[i] - nu[i]))
                count *= gaussian_binomial(
                    lam[i] - nu[i + 1], nu[i] - nu[i + 1], p
                )
            # A subgroup of type mu has order p^exponent.
            total += count * p ** exponent
    return total


def local_splits(p: int, exponent: int):
    """Options (D0, D1*D2, |H1||H2|) for one p-primary component."""
    options = set()
    for e0 in range(exponent + 1):
        for lam0 in partitions(e0):
            remaining = exponent - e0
            for e1 in range(remaining + 1):
                e2 = remaining - e1
                for lam1 in partitions(e1):
                    for lam2 in partitions(e2):
                        d0 = subgroup_order_sum(lam0, p)
                        d1d2 = (
                            subgroup_order_sum(lam1, p)
                            * subgroup_order_sum(lam2, p)
                        )
                        moving_order = p ** remaining
                        options.add((d0, d1d2, moving_order))
    return tuple(options)


def core_options(m: int):
    """Combine all p-primary eigenspace splittings for |H0 H1 H2|=m."""
    factors = [(int(p), int(e)) for p, e in sp.factorint(m).items()]
    options = {(1, 1, 1)}
    for p, exponent in factors:
        local = local_splits(p, exponent)
        options = {
            (d0 * ld0, d12 * ld12, moving * lmoving)
            for d0, d12, moving in options
            for ld0, ld12, lmoving in local
        }
    return options


def search(limit: int):
    tested = 0
    for m in range(1, limit + 1):
        factors = sp.factorint(m)
        if any(int(p) % 3 != 1 for p in factors):
            continue

        # |B| = 3m = r^2+r+1 iff 12m-3 = (2r+1)^2.
        discriminant = 12 * m - 3
        root = isqrt(discriminant)
        if root * root != discriminant or root % 2 == 0:
            continue
        r = (root - 1) // 2
        if r < 3 or not sp.isprime(r):
            continue

        tested += 1
        target = 2 * r * r
        for d0, d12, moving_order in core_options(m):
            if d0 * (d12 + 3 * moving_order) == target:
                return {
                    "r": r,
                    "m": m,
                    "order": 3 * m,
                    "D": target,
                    "H0_normal_sum": d0,
                    "H1H2_invariant_sum": d12,
                    "moving_order": moving_order,
                    "candidate_count": tested,
                }

    return {"limit": limit, "candidate_count": tested, "hits": []}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=1_000_000)
    args = parser.parse_args()
    print(search(args.limit))
