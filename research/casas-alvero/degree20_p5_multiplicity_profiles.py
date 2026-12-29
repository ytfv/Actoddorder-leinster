#!/usr/bin/env python3
"""Enumerate degree-20 root-multiplicity profiles compatible with p=5.

This is a necessary-condition enumerator, not a characteristic-zero proof.
It uses only the Python standard library.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

ROOT_MULTIPLICITY_CAP = 6
MIN_DISTINCT_ROOTS = 5
# Choose a root of minimum multiplicity. Since the degree is 20 and there
# are at least five distinct roots, this minimum is at most floor(20/5)=4.
CHOSEN_ROOT_CAP = 4


@dataclass(frozen=True)
class Reduction:
    name: str
    roots: tuple[int, ...]
    multiplicities: tuple[int, ...]
    # Common-root residues of Hasse derivatives H_1, H_2, H_3.
    # These correspond to original derivative orders 5, 10, 15.
    witness_residues: tuple[tuple[int, ...], ...]


REDUCTIONS = (
    Reduction(
        "U1",
        roots=(0, 1, 2),
        multiplicities=(1, 2, 1),
        witness_residues=((1,), (0, 2), (1,)),
    ),
    Reduction(
        "U2",
        roots=(0, 1, 3),
        multiplicities=(1, 1, 2),
        witness_residues=((3,), (0, 1), (3,)),
    ),
    Reduction(
        "U3",
        roots=(0, 1, 4),
        multiplicities=(2, 1, 1),
        witness_residues=((0,), (1, 4), (0,)),
    ),
)


def integer_partitions(
    total: int, max_part: int = ROOT_MULTIPLICITY_CAP
) -> tuple[tuple[int, ...], ...]:
    """Return nondecreasing partitions of total with every part <= max_part."""
    if total < 0 or max_part < 1:
        raise ValueError("total must be nonnegative and max_part must be positive")
    out: list[tuple[int, ...]] = []

    def visit(remaining: int, least: int, chosen: list[int]) -> None:
        if remaining == 0:
            out.append(tuple(chosen))
            return
        for part in range(least, min(max_part, remaining) + 1):
            chosen.append(part)
            visit(remaining - part, part, chosen)
            chosen.pop()

    visit(total, 1, [])
    return tuple(out)


def compatible_profiles(
    reduction: Reduction,
) -> tuple[tuple[int, tuple[int, ...], tuple[int, ...], tuple[int, ...]], ...]:
    """Enumerate (M, C0, C1, C2), with M the minimum-multiplicity root.

    C_r is the sorted multiset of multiplicities of characteristic-zero roots
    reducing to residue r. Each residue class has total multiplicity equal to
    five times the multiplicity of that root in U. The selected root reduces
    to residue 0; it is chosen to have globally minimum multiplicity, hence
    M <= floor(20 / 5) = 4.
    """
    if len(reduction.roots) != 3 or reduction.roots[0] != 0:
        raise ValueError("each recorded reduction must have three roots, beginning with 0")
    if len(set(reduction.roots)) != 3:
        raise ValueError("residue roots must be distinct")
    if len(reduction.multiplicities) != 3 or sum(
        m * 5 for m in reduction.multiplicities
    ) != 20:
        raise ValueError("residue multiplicities must account for degree 20")

    clusters = [
        integer_partitions(5 * multiplicity)
        for multiplicity in reduction.multiplicities
    ]
    profiles: set[
        tuple[int, tuple[int, ...], tuple[int, ...], tuple[int, ...]]
    ] = set()
    for origin_split in clusters[0]:
        for chosen_multiplicity in set(origin_split):
            if chosen_multiplicity > CHOSEN_ROOT_CAP:
                continue
            # The selected root is globally of minimum multiplicity.
            if any(
                m < chosen_multiplicity
                for m in origin_split + second_split + third_split
            ):
                continue
            for second_split in clusters[1]:
                for third_split in clusters[2]:
                    if any(
                        m < chosen_multiplicity
                        for m in origin_split + second_split + third_split
                    ):
                        continue
                    distinct_roots = (
                        len(origin_split) + len(second_split) + len(third_split)
                    )
                    if distinct_roots < MIN_DISTINCT_ROOTS:
                        continue
                    profiles.add(
                        (chosen_multiplicity, origin_split, second_split, third_split)
                    )
    return tuple(sorted(profiles))


def validate() -> None:
    assert len(integer_partitions(5)) == 7
    assert len(integer_partitions(10)) == 35
    expected_counts = {
        "U1": {1: 1225, 2: 735, 3: 490, 4: 245},
        "U2": {1: 1225, 2: 735, 3: 490, 4: 245},
        "U3": {1: 1274, 2: 980, 3: 686, 4: 538},
    }
    for reduction in REDUCTIONS:
        assert tuple(sorted(reduction.roots)) == reduction.roots
        assert all(
            witness and set(witness) <= set(reduction.roots)
            for witness in reduction.witness_residues
        )
        assert len(reduction.witness_residues) == 3
        assert sum(5 * m for m in reduction.multiplicities) == 20
        profiles = compatible_profiles(reduction)
        assert profiles, f"No profile generated for {reduction.name}"
        counts = Counter(profile[0] for profile in profiles)
        assert dict(sorted(counts.items())) == expected_counts[reduction.name]
        for chosen, c0, c1, c2 in profiles:
            all_multiplicities = c0 + c1 + c2
            assert chosen in c0 and chosen <= CHOSEN_ROOT_CAP
            assert chosen == min(all_multiplicities)
            assert sum(c0) == 5 * reduction.multiplicities[0]
            assert sum(c1) == 5 * reduction.multiplicities[1]
            assert sum(c2) == 5 * reduction.multiplicities[2]
            assert all(1 <= m <= ROOT_MULTIPLICITY_CAP for m in all_multiplicities)
            assert len(all_multiplicities) >= MIN_DISTINCT_ROOTS


def main() -> None:
    validate()
    print("Degree-20 p=5 minimum-root multiplicity-profile filter")
    print("Assumptions: root multiplicities <= 6; at least 5 distinct roots;")
    print("the selected residue-zero root has globally minimum multiplicity.\n")
    for reduction in REDUCTIONS:
        profiles = compatible_profiles(reduction)
        by_chosen_multiplicity = Counter(profile[0] for profile in profiles)
        cluster_masses = tuple(5 * m for m in reduction.multiplicities)
        print(f"{reduction.name}: roots mod 5 = {reduction.roots}")
        print(f"  U-root multiplicities = {reduction.multiplicities}")
        print(f"  characteristic-zero cluster masses = {cluster_masses}")
        print(
            "  witnesses for derivative orders 5, 10, 15 = "
            f"{reduction.witness_residues}"
        )
        print(f"  compatible marked profiles = {len(profiles)}")
        print(
            "  by minimum-root multiplicity = "
            f"{dict(sorted(by_chosen_multiplicity.items()))}"
        )
    print("\nAll generated profiles satisfy the stated necessary constraints.")
    print("No profile is asserted to lift to a characteristic-zero CA polynomial.")


if __name__ == "__main__":
    main()
