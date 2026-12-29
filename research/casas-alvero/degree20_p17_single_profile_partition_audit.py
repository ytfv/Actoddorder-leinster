#!/usr/bin/env python3
"""Exhaustive p=17 centroid/cluster audit for multiplicities (1,1,2,5,5,6).

This checks all 203 set partitions of the six *labelled* roots.  It is
independent of the cross-prime Hasse witness evaluators and uses only the
standard library.  The centroid equation is solved over an arbitrary
extension of F_17: the enumeration shows that at most two nonzero block
coefficients can occur, so every feasible residue ratio is forced into F_17.
"""
from __future__ import annotations

from math import comb

PRIME = 17
LABELS = ("C", "A", "B", "D", "E", "F")
MULTIPLICITIES = (1, 1, 2, 5, 5, 6)
ALLOWED_CLUSTER_MASSES = frozenset(
    mass for mass in range(1, 21) if comb(20, mass) % PRIME != 0
)


def set_partitions(items: tuple[int, ...]):
    """Generate each set partition exactly once."""
    if not items:
        yield ()
        return
    first, *rest = items
    for partition in set_partitions(tuple(rest)):
        yield ((first,),) + partition
        for index in range(len(partition)):
            enlarged = [tuple(block) for block in partition]
            enlarged[index] = (first,) + enlarged[index]
            yield tuple(enlarged)


def canonical_partition(partition) -> tuple[tuple[int, ...], ...]:
    return tuple(sorted(tuple(sorted(block)) for block in partition))


def block_mass(block: tuple[int, ...]) -> int:
    return sum(MULTIPLICITIES[index] for index in block)


def centroid_feasible(nonzero_coefficients: tuple[int, ...]) -> bool:
    """Existence of distinct nonzero block residues over an extension of F_17.

    The centroid equation is sum(a_i*x_i)=0.  For this profile the exhaustive
    partition census has at most two nonzero coefficients.  One coefficient
    cannot vanish against a nonzero residue.  For two coefficients a,b, a
    solution with distinct nonzero x,y exists exactly when a+b != 0:
    normalize x=1 and take y=-a/b.
    """
    if len(nonzero_coefficients) == 0:
        return True
    if len(nonzero_coefficients) == 1:
        return False
    if len(nonzero_coefficients) == 2:
        a, b = nonzero_coefficients
        return (a + b) % PRIME != 0
    raise AssertionError(
        "unexpected third nonzero coefficient; extension-field feasibility "
        "would need a separate analysis"
    )


def audit():
    partitions = list(set_partitions(tuple(range(len(LABELS)))))
    canonical = [canonical_partition(partition) for partition in partitions]
    assert len(partitions) == 203
    assert len(set(canonical)) == 203

    admissible = []
    raw = []
    for partition in canonical:
        if len(partition) < 2:
            continue
        masses = tuple(block_mass(block) for block in partition)
        if not all(mass in ALLOWED_CLUSTER_MASSES for mass in masses):
            continue

        centroid_block = next(block for block in partition if 0 in block)
        other_coefficients = tuple(
            mass % PRIME
            for block, mass in zip(partition, masses)
            if block != centroid_block and mass % PRIME != 0
        )
        assert len(other_coefficients) <= 2
        entry = (partition, masses, sum(MULTIPLICITIES[i] for i in centroid_block),
                 other_coefficients)
        admissible.append(entry)
        if centroid_feasible(other_coefficients):
            raw.append(entry)

    assert len(admissible) == 9
    assert len(raw) == 3

    expected = {
        # C,B coalesce in the mass-3 centroid block; all other labels are at 1.
        ((0, 2), (1, 3, 4, 5)): (
            "p17=(3,17)", (3, 17), 3, (), (0, 1, 0, 1, 1, 1)
        ),
        # C,D,E,F form the mass-17 centroid block; A=15, B=1.
        ((0, 3, 4, 5), (1,), (2,)): (
            "p17=(17,2,1)", (1, 2, 17), 17, (1, 2), (0, 15, 1, 0, 0, 0)
        ),
        # C is alone at 0; A=1 and the mass-18 block is at 16.
        ((0,), (1,), (2, 3, 4, 5)): (
            "p17=(1,1,18) rejected", (1, 1, 18), 1, (1, 1),
            (0, 1, 16, 16, 16, 16)
        ),
    }
    observed = {partition: (tuple(sorted(masses)), centroid_mass, coeffs)
                for partition, masses, centroid_mass, coeffs in raw}
    assert set(observed) == set(expected), (
        f"unexpected centroid-feasible p=17 partitions: {observed}"
    )
    for partition, (_, masses, centroid_mass, coeffs, _) in expected.items():
        assert observed[partition] == (masses, centroid_mass, coeffs)

    for partition, (name, _, _, _, residues) in expected.items():
        assert residues[0] == 0
        block_residues = []
        for block in partition:
            root_residue = residues[block[0]]
            assert all(residues[index] == root_residue for index in block)
            block_residues.append(root_residue)
        assert len(set(block_residues)) == len(partition)
        by_block = {block: residues[block[0]] for block in partition}
        assert sum(block_mass(block) * by_block[block] for block in partition) % PRIME == 0

    # Explicitly record the normalized two-variable equations.
    assert (1 + 2 * 15) % PRIME == 0       # A + 2B = 0, with B=1.
    assert (1 + 18 * 16) % PRIME == 0      # A + 18R = 0, with A=1.
    assert 17 % PRIME == 0                # The p17A non-centroid block has mass 17.

    return len(partitions), len(admissible), raw, expected


def main() -> None:
    total, raw_count, feasible, expected = audit()
    print(f"PASS: enumerated {total} distinct labelled set partitions.")
    print(f"PASS: exactly {raw_count} partitions have all cluster masses allowed by choose(20,s) mod 17.")
    print("PASS: exactly three satisfy the centroid equation with distinct block residues.")
    for partition, (name, _, _, _, residues) in expected.items():
        labels = tuple(tuple(LABELS[i] for i in block) for block in partition)
        print(f"  {name}: blocks={labels}, residues={residues}")
    print("PASS: every feasible normalized residue configuration is F_17-valued.")


if __name__ == "__main__":
    main()
