#!/usr/bin/env python3
"""Exact finite audit of selected-root tensor eigenvalue collisions.

The eigenvalue for a map phi:I -> [r]\\{i} is
    product_{i in I} (a_phi(i) - a_i).
We encode it by its factorization signature over Q[a_1,...,a_r]:
the multiplicities of each canonical factor (a_v-a_u), u<v,
and the overall sign. No floating-point arithmetic is used.
"""
from __future__ import annotations

from collections import Counter
from itertools import product


def collision_exponent(t: int) -> int:
    """L_t = max(floor(t/4), floor(t/3)-1), with L_t >= 0."""
    return max(t // 4, t // 3 - 1, 0)


def exact_spectrum(r: int, t: int) -> dict[str, int]:
    """Enumerate the exact eigenvalue signatures for selected I={0,...,t-1}."""
    if r < 2:
        raise ValueError("r must be at least 2")
    if not 1 <= t <= r:
        raise ValueError("t must satisfy 1 <= t <= r")

    selected = tuple(range(t))
    choices = tuple(tuple(j for j in range(r) if j != i) for i in selected)

    pairs = tuple((u, v) for u in range(r) for v in range(u + 1, r))
    pair_index = {edge: index for index, edge in enumerate(pairs)}

    fibers: Counter[tuple[tuple[int, ...], int]] = Counter()
    for targets in product(*choices):
        edge_exponents = [0] * len(pairs)
        sign_parity = 0

        for source, target in zip(selected, targets):
            edge = (source, target) if source < target else (target, source)
            edge_exponents[pair_index[edge]] += 1
            if source > target:
                sign_parity ^= 1

        signature = (tuple(edge_exponents), sign_parity)
        fibers[signature] += 1

    dimension = (r - 1) ** t
    observed_max_fiber = max(fibers.values())
    theoretical_max_fiber = 2 ** collision_exponent(t)

    assert sum(fibers.values()) == dimension
    assert observed_max_fiber == theoretical_max_fiber, (
        r,
        t,
        observed_max_fiber,
        theoretical_max_fiber,
    )

    return {
        "r": r,
        "t": t,
        "dimension": dimension,
        "distinct_eigenvalues": len(fibers),
        "max_fiber": observed_max_fiber,
        "fiber_bound": theoretical_max_fiber,
    }


def main() -> None:
    print("r,t,D,distinct_eigenvalues,max_fiber,theoretical_fiber_bound")
    for r in range(2, 8):
        for t in range(1, r + 1):
            row = exact_spectrum(r, t)
            print(
                f"{row['r']},{row['t']},{row['dimension']},"
                f"{row['distinct_eigenvalues']},{row['max_fiber']},"
                f"{row['fiber_bound']}"
            )
    print("Exact signature enumeration passed for every 2 <= r <= 7 and 1 <= t <= r.")


if __name__ == "__main__":
    main()
