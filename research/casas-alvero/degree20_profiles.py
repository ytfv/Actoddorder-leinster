"""Exact multiplicity partitions for the degree-20 Casas--Alvero case.

A profile is a nonincreasing tuple of positive root multiplicities summing
to 20. Jandhyala's December 2026 preprint, Theorem B, proves that every root
of a hypothetical degree-20 counterexample has multiplicity at most 6.

The default min_roots=4 records the lower bound forced by that multiplicity
bound alone (together with the order-one repeated-root condition). The
independent five-distinct-roots theorem of Laterveer--Ounaies gives the
stronger necessary bound min_roots=5, leaving 276 profiles.

This module only enumerates integer partitions. It does not encode
derivative-witness assignments and is not a Casas--Alvero proof.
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
            # A CA polynomial in characteristic zero has gcd(f, f') != 1,
            # so at least one root multiplicity must be >= 2.
            if len(prefix) >= min_roots and prefix[0] >= 2:
                yield prefix
            return
        for part in range(min(largest, max_multiplicity, remaining), 0, -1):
            # Even filling all remaining slots with 1s cannot reach min_roots.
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


if __name__ == "__main__":
    profiles = list(multiplicity_profiles())
    print(f"profiles (four-root lower bound): {len(profiles)}")
    print(f"profiles (five-root theorem): {len(list(multiplicity_profiles(min_roots=5)))}")
    print(f"by maximum multiplicity: {profile_counts_by_maximum()}")
