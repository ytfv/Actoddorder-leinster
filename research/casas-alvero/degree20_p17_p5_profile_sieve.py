#!/usr/bin/env python3
"""Exact p=5/p=17 sieve deriving the seven degree-20 six-root profiles.

Assumptions: degree 20, exactly six distinct roots in this stratum, a simple
centroid root, the external multiplicity cap M <= 6, and the p=5/p=17
integral-reduction lemmas used elsewhere in this repository.

The program enumerates every labelled partition of the six original roots.
It does not search only over F_17-points: the centroid equation is solved
algebraically over the algebraic closure, and the exhaustive census proves
that every admissible case has one of three forced residue models.
"""
from __future__ import annotations

from math import comb

DEGREE = 20
ROOT_COUNT = 6
P17 = 17
P5_BLOCK_MASSES = (5, 5, 10)
EXPECTED_P17_ALLOWED_MASSES = (1, 2, 3, 17, 18, 19, 20)

EXPECTED_SURVIVORS = (
    (1, 1, 2, 5, 5, 6),
    (1, 2, 2, 4, 5, 6),
    (1, 2, 2, 5, 5, 5),
    (1, 2, 3, 3, 5, 6),
    (1, 2, 3, 4, 4, 6),
    (1, 2, 3, 4, 5, 5),
    (1, 2, 4, 4, 4, 5),
)

P17_ALLOWED_MASSES = tuple(
    mass for mass in range(1, DEGREE + 1)
    if comb(DEGREE, mass) % P17 != 0
)


def integer_partitions_nonincreasing(total: int, slots: int, max_part: int):
    """Yield nonincreasing positive integer partitions of fixed length."""
    if slots == 0:
        if total == 0:
            yield ()
        return
    upper = min(max_part, total - slots + 1)
    for first in range(upper, 0, -1):
        for tail in integer_partitions_nonincreasing(
            total - first, slots - 1, first
        ):
            yield (first,) + tail


def six_root_profiles() -> tuple[tuple[int, ...], ...]:
    """All sorted six-root profiles with M <= 6 and at least one 1."""
    profiles = (
        tuple(sorted(profile))
        for profile in integer_partitions_nonincreasing(DEGREE, ROOT_COUNT, 6)
        if 1 in profile
    )
    return tuple(sorted(profiles))


def labelled_profile(profile: tuple[int, ...]) -> tuple[int, ...]:
    """Choose one simple root C as label 0; equal-multiplicity labels are symmetric."""
    if len(profile) != ROOT_COUNT or sum(profile) != DEGREE or 1 not in profile:
        raise ValueError("expected a six-part degree-20 profile containing 1")
    index = profile.index(1)
    return (1,) + profile[:index] + profile[index + 1:]


def all_set_partitions(items: tuple[int, ...]):
    """Generate every set partition once, in deterministic block order."""
    if not items:
        yield ()
        return
    first, *tail = items
    for partition in all_set_partitions(tuple(tail)):
        yield ((first,),) + partition
        for index in range(len(partition)):
            yield (
                partition[:index]
                + ((first,) + partition[index],)
                + partition[index + 1:]
            )


LABEL_PARTITIONS = tuple(all_set_partitions(tuple(range(ROOT_COUNT))))


def block_mass(block: tuple[int, ...], multiplicities: tuple[int, ...]) -> int:
    return sum(multiplicities[index] for index in block)


def p5_compatible_partitions(multiplicities: tuple[int, ...]):
    """Partitions into the three p=5 residue blocks of total masses 5, 5, 10."""
    result = []
    for partition in LABEL_PARTITIONS:
        if len(partition) != 3:
            continue
        masses = tuple(sorted(block_mass(block, multiplicities) for block in partition))
        if masses == P5_BLOCK_MASSES:
            # The selected simple centroid root C (label 0) lies in one block.
            centroid_block = next(block for block in partition if 0 in block)
            result.append((partition, centroid_block))
    return tuple(result)


def p17_admissible_partition(
    partition: tuple[tuple[int, ...], ...],
    multiplicities: tuple[int, ...],
) -> bool:
    """Lucas coefficient-vanishing condition for each positive residue-block mass."""
    if len(partition) < 2:
        return False
    return all(
        block_mass(block, multiplicities) in P17_ALLOWED_MASSES
        for block in partition
    )


def p17_centroid_model(
    partition: tuple[tuple[int, ...], ...],
    multiplicities: tuple[int, ...],
):
    """Classify centroid-solvable p=17 partitions in the p=5-filtered family.

    Put the simple centroid label C at residue 0. All other residue blocks
    have distinct nonzero coordinates beta_i and satisfy
        sum_i mass_i * beta_i = 0 in characteristic 17.

    A single nonzero coefficient is impossible. Two nonzero coefficients
    are feasible exactly when they do not sum to zero; the equation then
    fixes their ratio. The exhaustive p=5-filtered census has no free
    zero-coefficient block alongside those two active blocks, and no case
    with three or more active coefficients. Those potential extension-field
    families cause an explicit assertion failure rather than being skipped.
    """
    if not p17_admissible_partition(partition, multiplicities):
        return None

    centroid_block = next(block for block in partition if 0 in block)
    centroid_mass = block_mass(centroid_block, multiplicities)
    other_blocks = tuple(block for block in partition if block != centroid_block)
    other_masses = tuple(block_mass(block, multiplicities) for block in other_blocks)
    active = tuple(mass % P17 for mass in other_masses)
    nonzero = tuple(value for value in active if value != 0)

    if len(nonzero) == 1:
        return None

    if len(nonzero) == 0:
        # Since each positive zero coefficient mass is 17 and the total is 20,
        # there can be exactly one non-centroid block, of mass 17.
        if len(other_blocks) != 1 or other_masses != (17,) or centroid_mass != 3:
            raise AssertionError("unexpected all-zero p=17 centroid fibre")
        return "two_block_3_17"

    if len(nonzero) == 2:
        # If the two coefficients sum to zero, their distinct nonzero
        # residue positions would be forced equal.
        if sum(nonzero) % P17 == 0:
            return None
        if len(other_blocks) != 2 or len(active) != 2:
            raise AssertionError("unexpected free p=17 zero-coefficient block")

        other_sorted = tuple(sorted(other_masses))
        if centroid_mass == 17 and other_sorted == (1, 2):
            return "three_block_1_2_17"
        if centroid_mass == 1 and other_sorted == (1, 18):
            return "three_block_1_1_18"
        raise AssertionError(
            f"unclassified p=17 centroid model: "
            f"centroid={centroid_mass}, other={other_masses}"
        )

    if len(nonzero) >= 3:
        raise AssertionError("unexpected >=3-active p=17 centroid family")
    return None


def model_root_multiplicities(model: str):
    """Forced residue roots and block masses for the three possible models."""
    if model == "two_block_3_17":
        return ((0, 3), (1, 17))
    if model == "three_block_1_2_17":
        return ((0, 17), (15, 1), (1, 2))
    if model == "three_block_1_1_18":
        return ((0, 1), (1, 18), (16, 1))
    raise ValueError(f"unknown p=17 model: {model}")


def residue_polynomial(root_masses, prime: int = P17) -> tuple[int, ...]:
    """Low-to-high coefficients of product (X-r)^m over F_prime."""
    coefficients = [1]
    for root, multiplicity in root_masses:
        for _ in range(multiplicity):
            new = [0] * (len(coefficients) + 1)
            for index, coefficient in enumerate(coefficients):
                new[index] = (new[index] - root * coefficient) % prime
                new[index + 1] = (new[index + 1] + coefficient) % prime
            coefficients = new
    return tuple(coefficients)


def hasse_value(coefficients, order: int, root: int, prime: int = P17) -> int:
    """Evaluate [T^order] f(root+T), exactly in F_prime."""
    return sum(
        comb(index, order)
        * coefficients[index]
        * pow(root, index - order, prime)
        for index in range(order, len(coefficients))
    ) % prime


def missing_hasse_orders(model: str) -> tuple[int, ...]:
    """Orders whose Hasse derivative has no root among the residue roots."""
    root_masses = model_root_multiplicities(model)
    coefficients = residue_polynomial(root_masses)
    roots = tuple(root for root, _ in root_masses)
    return tuple(
        order
        for order in range(1, DEGREE)
        if not any(
            hasse_value(coefficients, order, root) == 0
            for root in roots
        )
    )


def census():
    """Run the complete exact p=5/p=17 profile census."""
    if len(LABEL_PARTITIONS) != 203 or len(set(LABEL_PARTITIONS)) != 203:
        raise AssertionError("expected all 203 distinct set partitions of six labels")
    if P17_ALLOWED_MASSES != EXPECTED_P17_ALLOWED_MASSES:
        raise AssertionError(f"unexpected Lucas-allowed masses: {P17_ALLOWED_MASSES}")

    profiles = six_root_profiles()
    if len(profiles) != 19:
        raise AssertionError(f"expected 19 simple-centroid profiles, got {len(profiles)}")

    p5_profiles = []
    model_rows = []
    for profile in profiles:
        multiplicities = labelled_profile(profile)
        if not p5_compatible_partitions(multiplicities):
            continue
        p5_profiles.append(profile)

        # The p=5 and p=17 reductions use different p-adic places. Their
        # residue partitions may differ, but they act on the same six labels.
        for partition in LABEL_PARTITIONS:
            if not p17_admissible_partition(partition, multiplicities):
                continue
            model = p17_centroid_model(partition, multiplicities)
            if model is not None:
                model_rows.append((profile, model))

    model_names = (
        "two_block_3_17",
        "three_block_1_2_17",
        "three_block_1_1_18",
    )
    model_profiles = {
        name: tuple(sorted(profile for profile, kind in model_rows if kind == name))
        for name in model_names
    }
    missing = {name: missing_hasse_orders(name) for name in model_names}
    ca_models = {name for name, absent in missing.items() if not absent}
    survivors = tuple(sorted({
        profile for profile, kind in model_rows if kind in ca_models
    }))

    if len(p5_profiles) != 13:
        raise AssertionError(f"expected 13 p=5-compatible profiles, got {len(p5_profiles)}")
    if len(model_rows) != 15:
        raise AssertionError(f"expected 15 p=17 centroid models, got {len(model_rows)}")
    if {name: len(items) for name, items in model_profiles.items()} != {
        "two_block_3_17": 9,
        "three_block_1_2_17": 1,
        "three_block_1_1_18": 5,
    }:
        raise AssertionError("unexpected counts of forced p=17 residue models")
    if missing != {
        "two_block_3_17": (),
        "three_block_1_2_17": (),
        "three_block_1_1_18": (18,),
    }:
        raise AssertionError(f"unexpected Hasse-CA model check: {missing}")
    if survivors != EXPECTED_SURVIVORS:
        raise AssertionError(f"the p=17 survivor list changed: {survivors}")

    return {
        "profiles": profiles,
        "p5_profiles": tuple(sorted(p5_profiles)),
        "model_rows": tuple(model_rows),
        "model_profiles": model_profiles,
        "missing_hasse_orders": missing,
        "survivors": survivors,
    }


def main() -> None:
    result = census()
    counts = {name: len(items) for name, items in result["model_profiles"].items()}
    print("PASS: enumerated all 203 distinct labelled partitions of six roots.")
    print("PASS: exactly 19 six-root multiplicity profiles have M<=6 and a simple root.")
    print(f"PASS: the p=5 (5,5,10) residue partition retains {len(result['p5_profiles'])} profiles.")
    print(f"PASS: the p=17 centroid equation leaves {len(result['model_rows'])} forced labelled models.")
    for name in (
        "two_block_3_17",
        "three_block_1_2_17",
        "three_block_1_1_18",
    ):
        print(
            f"  {name}: {counts[name]} models; "
            f"missing Hasse orders={result['missing_hasse_orders'][name]}"
        )
    print("PASS: the (1,1,18) model fails exactly at Hasse order 18.")
    print("PASS: the resulting p=17 Hasse-CA profile list is exactly:")
    for profile in result["survivors"]:
        print(f"  {profile}")
    print("PASS: this reproduces p17SixRootProfiles used by the p=3 Lean sieve.")


if __name__ == "__main__":
    main()
