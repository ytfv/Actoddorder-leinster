#!/usr/bin/env python3
"""Exact four-index support census for the degree-20 Casas–Alvero sieve.

This checks only the necessary modular support filter documented in
research/casas-alvero/RESEARCH.md. It does not test or prove the full
Casas–Alvero equations.
"""
from itertools import combinations
from math import comb

N = 20
PRIMES = (19, 2, 5, 17)
INDICES = tuple(range(2, N))


def possible_units(support: tuple[int, ...], prime: int) -> tuple[int, ...]:
    possible: list[int] = []
    for m in support:
        predecessors = (0, *possible)
        if any(comb(N - i, m - i) % prime != 0 for i in predecessors):
            possible.append(m)
    return tuple(possible)


def admissible(support: tuple[int, ...], prime: int) -> bool:
    possible = possible_units(support, prime)
    if not possible:
        return False
    if len(possible) == 1:
        return comb(N, possible[0]) % prime == 1
    return True


def main() -> None:
    supports = list(combinations(INDICES, 4))
    print(f"initial four-index supports: {len(supports)}")
    for prime in PRIMES:
        supports = [s for s in supports if admissible(s, prime)]
        print(f"after p={prime}: {len(supports)}")
    print("survivors:")
    for support in supports:
        print("{" + ",".join(map(str, support)) + "}")


if __name__ == "__main__":
    main()
