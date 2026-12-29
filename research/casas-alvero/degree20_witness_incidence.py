#!/usr/bin/env python3
"""Enumerate the marked witness incidences forced by the degree-20 p=5 and p=19 reductions.

This is an exact finite combinatorial check, not an exclusion of degree-20
Casas–Alvero counterexamples. It uses only the Python standard library.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from itertools import product
from typing import Iterator

MAX_ROOT_MULTIPLICITY = 6
MIN_DISTINCT_ROOTS = 5
MIN_WITNESS_ROOTS = 4
MARKED_ORDERS = (5, 10, 15, 19)


@dataclass(frozen=True)
class Reduction:
    """One p=5 quartic reduction and its allowed witness residue classes."""

    name: str
    residues: tuple[int, int, int]
    masses: tuple[int, int, int]
    forced_class: int
    order10_classes: tuple[int, int]


REDUCTIONS = (
    Reduction("U1", (0, 1, 2), (5, 10, 5), 1, (0, 2)),
    Reduction("U2", (0, 1, 3), (5, 5, 10), 2, (0, 1)),
    Reduction("U3", (0, 1, 4), (10, 5, 5), 0, (1, 2)),
)

EXPECTED_PROFILE_COUNTS = {
    "U1": 1225,
    "U2": 1225,
    "U3": 1274,
}

# Histogram keys are (number of distinct marked witness roots,
# number of p=5 residue classes touched by those roots).
EXPECTED_HISTOGRAMS = {
    "U1": {
        (2, 2): 6125,
        (3, 2): 43610,
        (3, 3): 17500,
        (4, 2): 69384,
        (4, 3): 82600,
    },
    "U2": {
        (2, 2): 6125,
        (3, 2): 43610,
        (3, 3): 17500,
        (4, 2): 69384,
        (4, 3): 82600,
    },
    "U3": {
        (2, 2): 7280,
        (3, 2): 100800,
        (4, 2): 143920,
    },
}

EXPECTED_TOTAL_HISTOGRAM = {
    (2, 2): 19530,
    (3, 2): 188020,
    (3, 3): 35000,
    (4, 2): 282688,
    (4, 3): 165200,
}

# Number of the marked orders 5, 10, and 15 whose witness is the centroid.
# In the centroid-centred p=19 normalisation, this is exactly the number
# of those witnesses with residue 0 (all other roots have residue 1).
EXPECTED_P19_CENTROID_COUNTS = {
    "U1": {0: 184184, 1: 35035},
    "U2": {0: 184184, 1: 35035},
    "U3": {0: 177520, 1: 67200, 2: 7280},
}
EXPECTED_TOTAL_P19_CENTROID_COUNTS = {
    0: 545888,
    1: 137270,
    2: 7280,
}

# Order 1 must be witnessed at a multiple root. The centroid is simple,
# so its witness must be a non-centroid root (multiplicity at least two).
EXPECTED_ORDER1_PROFILE_COUNTS = {"U1": 1224, "U2": 1224, "U3": 1273}
EXPECTED_ORDER1_WITNESS_CHOICES = {"U1": 5600, "U2": 5600, "U3": 5656}
EXPECTED_ORDER1_PARTIAL_ASSIGNMENTS = {
    "U1": 885354,
    "U2": 885354,
    "U3": 1002000,
}
EXPECTED_ORDER1_MULTIPLICITY_HISTOGRAMS = {
    "U1": {2: 507261, 3: 202811, 4: 113402, 5: 48083, 6: 13797},
    "U2": {2: 507261, 3: 202811, 4: 113402, 5: 48083, 6: 13797},
    "U3": {2: 546080, 3: 249800, 4: 114960, 5: 77160, 6: 14000},
}

Profile = tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]
RootToken = tuple[int, int]


def integer_partitions(
    total: int, max_part: int = MAX_ROOT_MULTIPLICITY
) -> tuple[tuple[int, ...], ...]:
    """Return nondecreasing partitions of total with parts at most max_part."""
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


def compatible_profiles(reduction: Reduction) -> Iterator[Profile]:
    """Yield p=5 cluster-multiplicity profiles allowed by the external bounds.

    Each class has the prescribed total multiplicity. Every part is a
    characteristic-zero root multiplicity, bounded by six. The residue-zero
    class contains the selected simple centroid, and there are at least five
    distinct roots in total.
    """
    partitions_by_class = tuple(integer_partitions(m) for m in reduction.masses)
    for class0, class1, class2 in product(*partitions_by_class):
        if 1 not in class0:
            continue
        if len(class0) + len(class1) + len(class2) < MIN_DISTINCT_ROOTS:
            continue
        yield (class0, class1, class2)


def analyse_reduction(
    reduction: Reduction,
) -> tuple[int, int, Counter[tuple[int, int]], Counter[int]]:
    """Count partial assignments to orders 5, 10, 15, and 19.

    The order-19 witness is the selected simple centroid. Orders 5 and 15
    use the forced residue class, while order 10 uses either allowed class.
    Witnesses are allowed to coincide; no injectivity assumption is made.
    """
    profile_count = 0
    assignment_count = 0
    histogram: Counter[tuple[int, int]] = Counter()
    p19_centroid_histogram: Counter[int] = Counter()

    for profile in compatible_profiles(reduction):
        profile_count += 1

        # RootToken=(residue-class index, root index within that class).
        # The partitions are nondecreasing, so class-zero root index 0 is
        # simple. Mark it as the centroid, i.e. the order-19 witness.
        class_tokens: tuple[tuple[RootToken, ...], ...] = tuple(
            tuple((class_id, root_id) for root_id in range(len(parts)))
            for class_id, parts in enumerate(profile)
        )
        assert profile[0][0] == 1
        centroid = class_tokens[0][0]

        forced_tokens = class_tokens[reduction.forced_class]
        order10_tokens = tuple(
            token
            for class_id in reduction.order10_classes
            for token in class_tokens[class_id]
        )

        # Ordered choices matter because these are witnesses for different
        # derivative orders. Repeated choices are intentionally retained.
        for witness5, witness10, witness15 in product(
            forced_tokens, order10_tokens, forced_tokens
        ):
            marked_witnesses = {centroid, witness5, witness10, witness15}
            distinct_roots = len(marked_witnesses)
            touched_classes = len({class_id for class_id, _ in marked_witnesses})
            histogram[(distinct_roots, touched_classes)] += 1
            centroid_witness_count = sum(
                witness == centroid for witness in (witness5, witness10, witness15)
            )
            p19_centroid_histogram[centroid_witness_count] += 1

            # Order 19 is the centroid (p=19 residue 0). At least one of
            # orders 5, 10, 15 is non-centroid (p=19 residue 1) in every
            # allowed p=5 reduction, so both p=19 residue classes occur.
            p19_residues = {
                0 if witness == centroid else 1
                for witness in (centroid, witness5, witness10, witness15)
            }
            assert p19_residues == {0, 1}
            assignment_count += 1

    return profile_count, assignment_count, histogram, p19_centroid_histogram


def analyse_order1_availability(
    reduction: Reduction,
) -> tuple[int, int, int, int, Counter[int]]:
    """Count profiles and marked choices compatible with the order-1 witness.

    Since the centroid is simple, an order-1 witness must be a non-centroid
    root of multiplicity at least two. For every such choice, independently
    choose the order-5 and order-15 witnesses from the forced p=5 class and
    the order-10 witness from either allowed class. Order 19 remains fixed
    at the centroid.
    """
    profile_count = 0
    eligible_profile_count = 0
    order1_witness_choices = 0
    partial_assignments = 0
    multiplicity_histogram: Counter[int] = Counter()

    for profile in compatible_profiles(reduction):
        profile_count += 1
        order1_multiplicities = [
            multiplicity
            for parts in profile
            for multiplicity in parts
            if multiplicity >= 2
        ]
        if not order1_multiplicities:
            continue

        eligible_profile_count += 1
        forced_count = len(profile[reduction.forced_class])
        order10_count = sum(
            len(profile[class_id]) for class_id in reduction.order10_classes
        )
        completions_per_order1_witness = forced_count * forced_count * order10_count
        order1_witness_choices += len(order1_multiplicities)
        partial_assignments += (
            len(order1_multiplicities) * completions_per_order1_witness
        )
        for multiplicity in order1_multiplicities:
            multiplicity_histogram[multiplicity] += completions_per_order1_witness

    return (
        profile_count,
        eligible_profile_count,
        order1_witness_choices,
        partial_assignments,
        multiplicity_histogram,
    )


def validate() -> tuple[int, int, Counter[tuple[int, int]], Counter[int]]:
    """Check all profile and marked-incidence counts against exact fixtures."""
    total_profiles = 0
    total_assignments = 0
    total_histogram: Counter[tuple[int, int]] = Counter()
    total_p19_centroid_histogram: Counter[int] = Counter()

    for reduction in REDUCTIONS:
        assert len(reduction.residues) == 3
        assert len(reduction.masses) == 3
        assert sum(reduction.masses) == 20
        assert 0 <= reduction.forced_class < 3
        assert len(reduction.order10_classes) == 2
        assert len(set(reduction.order10_classes)) == 2
        assert all(0 <= i < 3 for i in reduction.order10_classes)

        profiles, assignments, histogram, p19_centroid_histogram = (
            analyse_reduction(reduction)
        )
        assert profiles == EXPECTED_PROFILE_COUNTS[reduction.name]
        assert histogram == Counter(EXPECTED_HISTOGRAMS[reduction.name])
        assert p19_centroid_histogram == Counter(
            EXPECTED_P19_CENTROID_COUNTS[reduction.name]
        )
        assert assignments == sum(histogram.values())
        assert assignments == sum(p19_centroid_histogram.values())

        total_profiles += profiles
        total_assignments += assignments
        total_histogram.update(histogram)
        total_p19_centroid_histogram.update(p19_centroid_histogram)

    assert total_profiles == 3724
    assert total_assignments == 690438
    assert total_histogram == Counter(EXPECTED_TOTAL_HISTOGRAM)
    assert total_p19_centroid_histogram == Counter(
        EXPECTED_TOTAL_P19_CENTROID_COUNTS
    )
    return (
        total_profiles,
        total_assignments,
        total_histogram,
        total_p19_centroid_histogram,
    )


def main() -> None:
    (
        total_profiles,
        total_assignments,
        total_histogram,
        total_p19_centroid_histogram,
    ) = validate()

    print("Degree-20 partial witness-incidence enumeration")
    print(f"Marked derivative orders: {MARKED_ORDERS}")
    print(
        "Assumptions: p=5 cluster masses; root multiplicity <= 6; "
        "at least 5 distinct roots; the order-19 centroid is simple."
    )
    print("")

    for reduction in REDUCTIONS:
        profiles, assignments, histogram, p19_centroid_histogram = (
            analyse_reduction(reduction)
        )
        print(
            f"{reduction.name} (residues {reduction.residues}): "
            f"{profiles:,} profiles, {assignments:,} partial assignments"
        )
        for (distinct, touched), count in sorted(histogram.items()):
            print(
                f"  {distinct} distinct marked roots in {touched} residue "
                f"class(es): {count:,}"
            )
        print(
            "  marked orders 5, 10, 15 using the centroid "
            "(p=19 residue 0): "
            + ", ".join(
                f"{number} order(s): {count:,}"
                for number, count in sorted(p19_centroid_histogram.items())
            )
        )

    print("")
    print(f"Total: {total_profiles:,} profiles, {total_assignments:,} assignments")
    total_order1_profiles = 0
    total_order1_choices = 0
    total_order1_assignments = 0
    total_order1_histogram: Counter[int] = Counter()
    for reduction in REDUCTIONS:
        (
            profiles,
            eligible_profiles,
            witness_choices,
            partial_assignments,
            multiplicity_histogram,
        ) = analyse_order1_availability(reduction)
        assert profiles == EXPECTED_PROFILE_COUNTS[reduction.name]
        assert eligible_profiles == EXPECTED_ORDER1_PROFILE_COUNTS[reduction.name]
        assert witness_choices == EXPECTED_ORDER1_WITNESS_CHOICES[reduction.name]
        assert partial_assignments == EXPECTED_ORDER1_PARTIAL_ASSIGNMENTS[reduction.name]
        assert multiplicity_histogram == Counter(
            EXPECTED_ORDER1_MULTIPLICITY_HISTOGRAMS[reduction.name]
        )
        total_order1_profiles += eligible_profiles
        total_order1_choices += witness_choices
        total_order1_assignments += partial_assignments
        total_order1_histogram.update(multiplicity_histogram)
        print(
            f"  {reduction.name}: {eligible_profiles:,} profiles admit an "
            f"order-1 multiple-root witness; {witness_choices:,} such roots; "
            f"{partial_assignments:,} five-order partial assignments"
        )
    assert total_order1_profiles == 3721
    assert total_order1_choices == 16856
    assert total_order1_assignments == 2772708
    assert total_order1_histogram == Counter(
        {2: 1560602, 3: 655422, 4: 341764, 5: 173326, 6: 41594}
    )
    print(
        f"After the order-1 multiple-root condition: {total_order1_profiles:,} "
        f"profiles, {total_order1_choices:,} possible order-1 roots, "
        f"{total_order1_assignments:,} partial assignments for orders "
        "1, 5, 10, 15, 19."
    )
    print("  order-1 witness multiplicity histogram (partial assignments): "
        + ", ".join(
            f"m={multiplicity}: {count:,}"
            for multiplicity, count in sorted(total_order1_histogram.items())
        )
    )
    print(
        "Across all reductions, marked orders 5, 10, 15 using the centroid "
        "(p=19 residue 0): "
        + ", ".join(
            f"{number} order(s): {count:,}"
            for number, count in sorted(total_p19_centroid_histogram.items())
        )
    )
    for distinct in (2, 3, 4):
        count = sum(
            value
            for (number_of_roots, _), value in total_histogram.items()
            if number_of_roots == distinct
        )
        needed = max(0, MIN_WITNESS_ROOTS - distinct)
        print(
            f"  {count:,} assignments use {distinct} distinct marked roots; "
            f"the other 15 derivative orders must add at least {needed} "
            "new distinct witness root(s)"
        )

    print("")
    print(
        "No profile is excluded by this partial incidence count. "
        "The remaining 15 witness equations are not encoded here."
    )


if __name__ == "__main__":
    main()
