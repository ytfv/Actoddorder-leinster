"""Exact multiplicity partitions for the degree-20 Casas--Alvero case.

A profile is a nonincreasing tuple of positive root multiplicities summing
to 20. Jandhyala's December 2026 preprint, Theorem B, proves that every root
of a hypothetical degree-20 counterexample has multiplicity at most 6.

The default min_roots=4 records the lower bound forced by that multiplicity
bound alone (together with the order-one repeated-root condition). The
independent five-distinct-roots theorem of Laterveer--Ounaies gives the
stronger necessary bound min_roots=5, leaving 276 profiles.

The exact p=5 reduction has three residue roots of multiplicities 5, 10, 5.
The original multiplicity parts must therefore partition into bins of those
three sums. This leaves 236 profiles.

This module only enumerates integer partitions and residue-cluster sums. It
does not encode derivative-witness assignments and is not a CA proof.
"""

from __future__ import annotations

from collections import Counter
from typing import Iterator


def multiplicity_profiles(
    degree: int = 20, max_multiplicity: int = 6, min_roots: int = 4
) -> Iterator[tuple[int, ...]]:
    """Yield nonincreasing profiles with a repeated root and given bounds."""
    if degree < 1:
        raise ValueError("degree must be positive")
    if max_multiplicity < 1:
        raise ValueError("max_multiplicity must be positive")
    if min_roots < 1:
        raise ValueError("min_roots must be positive")

    def extend(
        remaining: int, largest: int, prefix: tuple[int, ...]
    ) -> Iterator[tuple[int, ...]]:
        if remaining == 0:
            if len(prefix) >= min_roots and prefix[0] >= 2:
                yield prefix
            return
        for part in range(min(largest, max_multiplicity, remaining), 0, -1):
            if len(prefix) + remaining < min_roots:
                return
            yield from extend(remaining - part, part, prefix + (part,))

    yield from extend(degree, max_multiplicity, ())


def profile_counts_by_maximum(
    degree: int = 20, max_multiplicity: int = 6, min_roots: int = 4
) -> dict[int, int]:
    """Count profiles, grouped by their largest part."""
    return dict(
        sorted(
            Counter(
                profile[0]
                for profile in multiplicity_profiles(
                    degree, max_multiplicity, min_roots
                )
            ).items()
        )
    )


def count_5_10_5_residue_partitions(profile: tuple[int, ...]) -> int:
    """Count unordered root-level partitions into residue masses 5,10,5.

    The two mass-5 residue classes are interchangeable. Dynamic programming
    counts assignments of each distinct root to the first mass-5 class, the
    second mass-5 class, or the remaining mass-10 class. It divides by two
    to forget the order of the two mass-5 classes. Equal multiplicities at
    different tuple positions still represent distinct roots.
    """
    if sum(profile) != 20:
        return 0
    states = {(0, 0): 1}
    for multiplicity in profile:
        next_states = dict(states)
        for (first, second), count in states.items():
            if first + multiplicity <= 5:
                key = (first + multiplicity, second)
                next_states[key] = next_states.get(key, 0) + count
            if second + multiplicity <= 5:
                key = (first, second + multiplicity)
                next_states[key] = next_states.get(key, 0) + count
        states = next_states
    return states.get((5, 5), 0) // 2


def has_5_10_5_residue_partition(profile: tuple[int, ...]) -> bool:
    """Whether the profile admits at least one 5/10/5 residue partition."""
    return count_5_10_5_residue_partitions(profile) > 0


def p5_residue_compatible_profiles() -> tuple[tuple[int, ...], ...]:
    """Degree-20 profiles satisfying both root bounds and the p=5 cluster rule."""
    return tuple(
        profile
        for profile in multiplicity_profiles(min_roots=5)
        if has_5_10_5_residue_partition(profile)
    )


def p5_profile_counts_by_maximum() -> dict[int, int]:
    """Count p=5-compatible profiles, grouped by their largest part."""
    return dict(
        sorted(
            Counter(
                profile[0] for profile in p5_residue_compatible_profiles()
            ).items()
        )
    )


def p5_residue_partition_counts() -> dict[tuple[int, ...], int]:
    """Count unmarked p=5 cluster partitions for every compatible profile."""
    return {
        profile: count_5_10_5_residue_partitions(profile)
        for profile in p5_residue_compatible_profiles()
    }


if __name__ == "__main__":
    weak = list(multiplicity_profiles())
    five_root = list(multiplicity_profiles(min_roots=5))
    p5 = p5_residue_compatible_profiles()
    print(f"profiles (four-root lower bound): {len(weak)}")
    print(f"profiles (five-root theorem): {len(five_root)}")
    print(f"profiles (p=5 residue clusters 5,10,5): {len(p5)}")
    print(f"by maximum multiplicity: {p5_profile_counts_by_maximum()}")
    print(f"unmarked p=5 cluster partitions: {sum(p5_residue_partition_counts().values())}")
