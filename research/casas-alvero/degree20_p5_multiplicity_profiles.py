#!/usr/bin/env python3
"""Enumerate degree-20 root-multiplicity profiles compatible with p=5.

This is a necessary-condition enumerator, not a characteristic-zero proof.
It uses only the Python standard library.
"""
from __future__ import annotations

from dataclasses import dataclass

ROOT_MULTIPLICITY_CAP = 6
# The centroid is simple and Jandhyala's degree-20 theorem gives M <= 6.
# If there were <=4 distinct roots, the degree would be <= 1 + 3*6 = 19.
# See degree20_p19_simple_root.md and its five-distinct-roots consequence.
MIN_DISTINCT_ROOTS = 5
CHOSEN_ROOT_MULTIPLICITY = 1


@dataclass(frozen=True)
class Reduction:
    name: str
    roots: tuple[int, ...]
    multiplicities: tuple[int, ...]
    # Common-root residues of Hasse derivatives H_1, H_2, H_3.
    # These correspond to original derivative orders 5, 10, 15.
    witness_residues: tuple[tuple[int, ...], ...]


REDUCTIONS = (
    Reduction("U1", (0, 1, 2), (1, 2, 1), ((1,), (0, 2), (1,))),
    Reduction("U2", (0, 1, 3), (1, 1, 2), ((3,), (0, 1), (3,))),
    Reduction("U3", (0, 1, 4), (2, 1, 1), ((0,), (1, 4), (0,))),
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
    """Enumerate the unordered residue-cluster profiles for a chosen simple root.

    C_r is the sorted multiset of multiplicities of characteristic-zero roots
    reducing to residue r. Each residue class has total multiplicity equal to
    five times the multiplicity of that root in U. The selected simple root
    reduces to residue 0, so C0 contains a 1. Equal-multiplicity roots within
    a residue class are deliberately treated as indistinguishable.
    """
    if len(reduction.roots) != 3 or reduction.roots[0] != 0:
        raise ValueError("each reduction must have three roots, beginning with 0")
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
        if CHOSEN_ROOT_MULTIPLICITY not in origin_split:
            continue
        for second_split in clusters[1]:
            for third_split in clusters[2]:
                all_multiplicities = origin_split + second_split + third_split
                if len(all_multiplicities) < MIN_DISTINCT_ROOTS:
                    continue
                profiles.add(
                    (
                        CHOSEN_ROOT_MULTIPLICITY,
                        origin_split,
                        second_split,
                        third_split,
                    )
                )
    return tuple(sorted(profiles))


def validate() -> None:
    assert len(integer_partitions(5)) == 7
    assert len(integer_partitions(10)) == 35
    expected_counts = {"U1": 1225, "U2": 1225, "U3": 1274}
    for reduction in REDUCTIONS:
        assert tuple(sorted(reduction.roots)) == reduction.roots
        assert all(
            witness and set(witness) <= set(reduction.roots)
            for witness in reduction.witness_residues
        )
        assert len(reduction.witness_residues) == 3
        assert sum(5 * m for m in reduction.multiplicities) == 20
        profiles = compatible_profiles(reduction)
        assert len(profiles) == expected_counts[reduction.name]
        for chosen, c0, c1, c2 in profiles:
            all_multiplicities = c0 + c1 + c2
            assert chosen == CHOSEN_ROOT_MULTIPLICITY == 1
            assert chosen in c0
            assert sum(c0) == 5 * reduction.multiplicities[0]
            assert sum(c1) == 5 * reduction.multiplicities[1]
            assert sum(c2) == 5 * reduction.multiplicities[2]
            assert all(1 <= m <= ROOT_MULTIPLICITY_CAP for m in all_multiplicities)
            assert len(all_multiplicities) >= MIN_DISTINCT_ROOTS


def main() -> None:
    validate()
    print("Degree-20 p=5 simple-root multiplicity-profile filter")
    print("Assumptions: root multiplicities <= 6; at least 5 distinct roots;")
    print("the selected residue-zero root is simple.\n")
    total = 0
    for reduction in REDUCTIONS:
        profiles = compatible_profiles(reduction)
        cluster_masses = tuple(5 * m for m in reduction.multiplicities)
        total += len(profiles)
        print(f"{reduction.name}: roots mod 5 = {reduction.roots}")
        print(f"  U-root multiplicities = {reduction.multiplicities}")
        print(f"  characteristic-zero cluster masses = {cluster_masses}")
        print(
            "  witnesses for derivative orders 5, 10, 15 = "
            f"{reduction.witness_residues}"
        )
        print(f"  compatible unordered profiles = {len(profiles)}")
    print(f"\nTotal unordered profiles = {total}")
    print("All satisfy the stated necessary constraints; none is claimed to lift.")


if __name__ == "__main__":
    main()
