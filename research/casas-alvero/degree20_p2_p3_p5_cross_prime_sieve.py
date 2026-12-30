#!/usr/bin/env python3
"""Exact cross-prime residue/witness compatibility check in degree 20.

This is a finite necessary-condition sieve. It assumes the six-root
multiplicity profile (1,1,2,5,5,6), the existing p=5 quartic reductions,
and the p=3 centroid block patterns recorded in
research/casas-alvero/Degree20P3CentroidSieve.lean.

Only the Python standard library is used. The script does not prove the
p-adic normalization lemmas or the upstream p=17/p=3/p=5 results.
"""
from __future__ import annotations

from itertools import combinations, product
from math import comb

DEGREE = 20
ROOT_MULTIPLICITIES = (1, 1, 2, 5, 5, 6)
CENTROID_LABEL = 0


def set_partitions(items: tuple[int, ...]):
    """Generate every set partition once, with canonical block ordering."""
    if not items:
        yield ()
        return
    first, *tail = items
    for tail_partition in set_partitions(tuple(tail)):
        yield ((first,),) + tail_partition
        for j in range(len(tail_partition)):
            blocks = [tuple(block) for block in tail_partition]
            blocks[j] = tuple(sorted((first,) + blocks[j]))
            yield tuple(sorted(blocks, key=lambda block: block[0]))


def polynomial_from_roots(
    roots: tuple[int, ...], multiplicities: tuple[int, ...], prime: int
) -> tuple[int, ...]:
    """Coefficients, low degree first, of product (X-r)^m over F_prime."""
    coeffs = [1]
    for root, multiplicity in zip(roots, multiplicities, strict=True):
        factor = [(-root) % prime, 1]
        for _ in range(multiplicity):
            out = [0] * (len(coeffs) + 1)
            for i, left in enumerate(coeffs):
                out[i] = (out[i] + left * factor[0]) % prime
                out[i + 1] = (out[i + 1] + left) % prime
            coeffs = out
    return tuple(coeffs)


def hasse_derivative_value(
    coeffs: tuple[int, ...], order: int, point: int, prime: int
) -> int:
    """Evaluate the order-'order' Hasse derivative at 'point' in F_prime."""
    return sum(
        coeffs[j] * comb(j, order) * pow(point, j - order, prime)
        for j in range(order, len(coeffs))
    ) % prime


def witness_residues(
    roots: tuple[int, ...],
    multiplicities: tuple[int, ...],
    prime: int,
    max_order: int,
) -> dict[int, tuple[int, ...]]:
    """Return the root residues witnessing each Hasse derivative order."""
    coeffs = polynomial_from_roots(roots, multiplicities, prime)
    return {
        order: tuple(
            root for root in roots
            if hasse_derivative_value(coeffs, order, root, prime) == 0
        )
        for order in range(1, max_order + 1)
    }


def labelled_root_assignments(
    target_masses: tuple[int, ...], residues: tuple[int, ...]
) -> tuple[tuple[int, ...], ...]:
    """Assign six labelled roots to residue classes with given masses.

    The distinguished centroid root is required to reduce to residue zero.
    """
    if len(target_masses) != len(residues):
        raise ValueError("one target mass is required for each residue")
    out = []
    for assignment in product(residues, repeat=len(ROOT_MULTIPLICITIES)):
        if assignment[CENTROID_LABEL] != 0:
            continue
        actual = tuple(
            sum(
                multiplicity
                for multiplicity, assigned_residue
                in zip(ROOT_MULTIPLICITIES, assignment, strict=True)
                if assigned_residue == residue
            )
            for residue in residues
        )
        if actual == target_masses:
            out.append(assignment)
    return tuple(out)


def minimum_candidate_hitting_sets(
    eligible: dict[int, tuple[int, ...]]
) -> tuple[tuple[int, ...], ...]:
    """Smallest label subsets meeting every residue-eligibility set.

    This is only a combinatorial diagnostic. Eligibility is a necessary
    condition on an actual characteristic-zero witness, not a sufficient
    condition that the derivative vanishes at that root.
    """
    labels = range(len(ROOT_MULTIPLICITIES))
    for size in range(1, len(ROOT_MULTIPLICITIES) + 1):
        covers = tuple(
            subset
            for subset in combinations(labels, size)
            if all(set(subset).intersection(witnesses)
                   for witnesses in eligible.values())
        )
        if covers:
            return covers
    return ()


def p2_centroid_partition():
    """Use Lucas' theorem to find all p=2 cluster-mass partitions."""
    allowed = tuple(
        mass for mass in range(1, DEGREE + 1)
        if comb(DEGREE, mass) % 2 == 1
    )
    valid = []
    for partition in set_partitions(tuple(range(len(ROOT_MULTIPLICITIES)))):
        masses = tuple(
            sum(ROOT_MULTIPLICITIES[i] for i in block)
            for block in partition
        )
        if len(partition) >= 2 and all(mass in allowed for mass in masses):
            valid.append((partition, masses))
    return allowed, tuple(valid)


P5_REDUCTIONS = {
    "U1": ((0, 1, 2), (5, 10, 5)),
    "U2": ((0, 1, 3), (5, 5, 10)),
    "U3": ((0, 1, 4), (10, 5, 5)),
}

P3_REDUCTIONS = {
    "two_block_2_18": ((0, 1), (2, 18)),
    "three_block_9_1_10": ((0, 1, 2), (9, 1, 10)),
    "three_block_9_10_1": ((0, 1, 2), (9, 10, 1)),
}


def validate() -> tuple[list[dict[str, object]], dict[str, object]]:
    allowed_p2, p2_partitions = p2_centroid_partition()
    assert len(tuple(set_partitions(tuple(range(6))))) == 203
    assert allowed_p2 == (4, 16, 20)
    assert p2_partitions == (
        (((0, 1, 2), (3, 4, 5)), (4, 16)),
    )
    p2_assignment = (0, 0, 0, 1, 1, 1)

    # The p=2 residue polynomial is X^4 (X-1)^16 = X^20 + X^4.
    p2_witnesses = witness_residues((0, 1), (4, 16), 2, 19)
    assert p2_witnesses[4] == (1,)
    assert p2_witnesses[16] == (0,)
    assert all(p2_witnesses[k] for k in range(1, 20))

    # The p=3 (11,9) block pattern is impossible at order 11.
    rejected_p3_witnesses = witness_residues((0, 1), (11, 9), 3, 19)
    assert rejected_p3_witnesses[11] == ()

    p5_assignments: dict[str, tuple[tuple[int, ...], ...]] = {}
    p5_witnesses: dict[str, dict[int, tuple[int, ...]]] = {}
    for name, (roots, masses) in P5_REDUCTIONS.items():
        p5_assignments[name] = labelled_root_assignments(masses, roots)
        quartic_multiplicities = tuple(mass // 5 for mass in masses)
        p5_witnesses[name] = witness_residues(
            roots, quartic_multiplicities, 5, 3
        )
    assert p5_assignments == {
        "U1": (),
        "U2": (),
        "U3": ((0, 0, 0, 1, 4, 0), (0, 0, 0, 4, 1, 0)),
    }
    assert p5_witnesses["U3"] == {
        1: (0,), 2: (1, 4), 3: (0,)
    }

    p3_assignments = {}
    p3_witnesses = {}
    for name, (roots, masses) in P3_REDUCTIONS.items():
        p3_assignments[name] = labelled_root_assignments(masses, roots)
        p3_witnesses[name] = witness_residues(roots, masses, 3, 19)
    assert p3_assignments == {
        "two_block_2_18": ((0, 0, 1, 1, 1, 1),),
        "three_block_9_1_10": ((0, 1, 0, 2, 2, 0),),
        "three_block_9_10_1": ((0, 2, 0, 1, 1, 0),),
    }

    combinations_checked = 0
    survivors = []
    for p5_name, p5_assignments_for_name in p5_assignments.items():
        roots5, _ = P5_REDUCTIONS[p5_name]
        for p3_name, p3_assignments_for_name in p3_assignments.items():
            for assign5 in p5_assignments_for_name:
                for assign3 in p3_assignments_for_name:
                    combinations_checked += 1
                    eligible: dict[int, tuple[int, ...]] = {}
                    for order in range(1, 20):
                        allowed2 = set(p2_witnesses[order])
                        allowed3 = set(p3_witnesses[p3_name][order])
                        # Hasse order j on U corresponds to order 5j on U(X^5).
                        allowed5 = (
                            set(p5_witnesses[p5_name][order // 5])
                            if order in (5, 10, 15)
                            else set(roots5)
                        )
                        eligible[order] = tuple(
                            label for label in range(6)
                            if p2_assignment[label] in allowed2
                            and assign3[label] in allowed3
                            and assign5[label] in allowed5
                        )
                    if not all(eligible[order] for order in range(1, 20)):
                        continue
                    hitting_sets = minimum_candidate_hitting_sets(eligible)
                    survivors.append({
                        "p5": p5_name,
                        "p3": p3_name,
                        "p5_assignment": assign5,
                        "p3_assignment": assign3,
                        "eligible": eligible,
                        "minimum_candidate_hitting_sets": hitting_sets,
                    })

    assert combinations_checked == 6
    assert len(survivors) == 2
    assert all(
        row["p5"] == "U3" and row["p3"] == "two_block_2_18"
        for row in survivors
    )
    expected_hitting_sets = ((0, 3), (0, 4), (1, 3), (1, 4))
    assert all(
        row["minimum_candidate_hitting_sets"] == expected_hitting_sets
        for row in survivors
    )

    summary = {
        "p2_allowed_cluster_masses": allowed_p2,
        "p2_partition": p2_partitions[0],
        "p5_assignment_counts": {
            name: len(assignments) for name, assignments in p5_assignments.items()
        },
        "p3_assignment_counts": {
            name: len(assignments) for name, assignments in p3_assignments.items()
        },
        "joint_combinations_checked": combinations_checked,
        "joint_survivors": len(survivors),
    }
    return survivors, summary


def main() -> None:
    survivors, summary = validate()
    print("Degree-20 p=2/p=3/p=5 cross-prime centroid/witness sieve")
    print("Conditional profile: root multiplicities (1,1,2,5,5,6); label 0 is")
    print("the simple order-19 centroid root.\n")
    print(f"p=2 allowed cluster masses: {summary['p2_allowed_cluster_masses']}")
    print(f"p=2 unique partition: {summary['p2_partition']}")
    print(f"p=5 assignment counts: {summary['p5_assignment_counts']}")
    print(f"p=3 assignment counts: {summary['p3_assignment_counts']}")
    print(f"joint labelled assignments checked: {summary['joint_combinations_checked']}")
    print(f"joint residue-compatible configurations: {summary['joint_survivors']}\n")
    for number, row in enumerate(survivors, start=1):
        print(f"configuration {number}:")
        print(f"  p=5 reduction: {row['p5']}")
        print(f"  p=3 reduction: {row['p3']}")
        print(f"  p=5 root residues by label: {row['p5_assignment']}")
        print(f"  p=3 root residues by label: {row['p3_assignment']}")
        print(
            "  minimum candidate hitting sets (not actual recycling sets): "
            f"{row['minimum_candidate_hitting_sets']}"
        )
        for order in (2, 4, 5, 10, 11, 15, 16, 18, 19):
            print(f"  eligible labels for order {order}: {row['eligible'][order]}")
    print("\nPASS: all finite cross-prime compatibility assertions verified.")
    print(
        "Residue eligibility is necessary, not sufficient, for a root to be "
        "an actual characteristic-zero witness."
    )
    print("The two configurations remain open; this is a reduction, not a proof.")


if __name__ == "__main__":
    main()
