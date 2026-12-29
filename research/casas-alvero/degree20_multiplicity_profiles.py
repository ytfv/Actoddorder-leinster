"""Enumerate degree-20 root-multiplicity profiles left by the bound M <= 6.

Profiles are nonincreasing positive integer tuples summing to 20, with
largest part at most 6. This is combinatorial bookkeeping, not a proof
that any profile is or is not realised by a Casas-Alvero polynomial.
"""
from __future__ import annotations


def multiplicity_partitions(total: int = 20, max_part: int = 6) -> list[tuple[int, ...]]:
    if total < 0 or max_part < 1:
        raise ValueError("total must be nonnegative and max_part positive")

    def extend(remaining: int, ceiling: int) -> list[tuple[int, ...]]:
        if remaining == 0:
            return [()]
        out: list[tuple[int, ...]] = []
        for part in range(min(remaining, ceiling), 0, -1):
            out.extend((part,) + tail for tail in extend(remaining - part, part))
        return out

    return extend(total, max_part)


def four_root_profiles() -> list[tuple[int, ...]]:
    return [p for p in multiplicity_partitions() if len(p) == 4]


def profile_counts() -> dict[int, int]:
    profiles = multiplicity_partitions()
    return {r: sum(len(p) == r for p in profiles) for r in range(4, 21)}


if __name__ == "__main__":
    profiles = multiplicity_partitions()
    four = four_root_profiles()
    assert len(profiles) == 282
    assert four == [
        (6, 6, 6, 2),
        (6, 6, 5, 3),
        (6, 6, 4, 4),
        (6, 5, 5, 4),
        (5, 5, 5, 5),
    ]
    print("profiles:", len(profiles))
    print("counts by number of distinct roots:", profile_counts())
    print("four-root profiles:", four)
    print("PASS")
