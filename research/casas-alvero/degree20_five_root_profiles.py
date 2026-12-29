#!/usr/bin/env python3
"""Exact five-root multiplicity profiles allowed by the p=2,5,19 fibres.

Inputs:
* p=2 reductions: row margins (4,16) or (16,4);
* p=5 reductions: column margins (5,10,5), (5,5,10), or (10,5,5);
* the chosen root of maximum multiplicity M is at joint cell (0,0);
* the p=19 reduction has a distinct simple centroid root in one joint cell;
* every characteristic-zero root has multiplicity at most six.

The script exhausts all sorted five-part multiplicity profiles and all
assignments of the five distinct roots to the six joint cells. It is an exact
necessary-condition sieve, not a characteristic-zero CA proof.
"""

from itertools import combinations_with_replacement, product

P2 = {
    "V0": (4, 16),
    "V1": (16, 4),
}
P5 = {
    "U1": (5, 10, 5),
    "U2": (5, 5, 10),
    "U3": (10, 5, 5),
}

# Sorted positive five-part profiles summing to twenty, with the simple
# centroid root included as one of the five entries.
PROFILES = [
    profile
    for profile in combinations_with_replacement(range(1, 7), 5)
    if sum(profile) == 20 and 1 in profile
]
EXPECTED_PROFILES = {
    (1, 4, 5, 5, 5),
    (1, 3, 5, 5, 6),
    (1, 4, 4, 5, 6),
}


def margins(cells):
    rows = (sum(cells[:3]), sum(cells[3:]))
    columns = tuple(cells[j] + cells[j + 3] for j in range(3))
    return rows, columns


def compatible_tables(profile):
    """Return all distinct 2x3 matrices compatible with this profile."""
    maximum = max(profile)

    # The chosen maximum-multiplicity root is translated to zero at both
    # p=2 and p=5, so its joint cell is (row 0, column 0).
    allowed_rows = {
        name: row_sums
        for name, row_sums in P2.items()
        if row_sums[0] >= maximum
    }
    allowed_columns = {
        name: col_sums
        for name, col_sums in P5.items()
        if col_sums[0] >= maximum
    }

    # Index 0 is a distinguished simple centroid root. The maximum root must
    # be a different root, because maximum >= 5.
    maximum_indices = [
        i for i, value in enumerate(profile)
        if value == maximum and i != 0
    ]
    tables = set()

    for maximum_index in maximum_indices:
        # Each root belongs to exactly one of the six joint residue cells.
        for assignment in product(range(6), repeat=5):
            if assignment[maximum_index] != 0:
                continue

            cells = [0] * 6
            for multiplicity, cell in zip(profile, assignment):
                cells[cell] += multiplicity

            if not all(sum(cells[i:i + 3]) > 0 for i in (0, 3)):
                continue

            row_sums, col_sums = margins(cells)
            if row_sums not in allowed_rows.values():
                continue
            if col_sums not in allowed_columns.values():
                continue

            # All three p=5 columns and both p=2 rows are positive, and the
            # unequal row/column totals force at least four occupied cells.
            assert sum(value > 0 for value in cells) >= 4
            tables.add((tuple(cells[:3]), tuple(cells[3:])))

    return tables


def main():
    assert PROFILES == [
        (1, 1, 6, 6, 6),
        (1, 2, 5, 6, 6),
        (1, 3, 4, 6, 6),
        (1, 3, 5, 5, 6),
        (1, 4, 4, 5, 6),
        (1, 4, 5, 5, 5),
    ]

    surviving = {}
    for profile in PROFILES:
        tables = compatible_tables(profile)
        if tables:
            surviving[profile] = sorted(tables)

    assert set(surviving) == EXPECTED_PROFILES, surviving

    # The maximum-multiplicity strata are now explicit.
    assert {
        profile for profile in surviving if max(profile) == 5
    } == {(1, 4, 5, 5, 5)}
    assert {
        profile for profile in surviving if max(profile) == 6
    } == {
        (1, 3, 5, 5, 6),
        (1, 4, 4, 5, 6),
    }

    for profile, tables in sorted(surviving.items()):
        print(f"profile {profile}: {len(tables)} compatible table(s)")
        for top, bottom in tables:
            print(f"  top={top}, bottom={bottom}")

    print("Exactly three five-root multiplicity profiles survive the")
    print("combined p=2, p=5, p=19 marginal constraints.")
    print("These are necessary residue-fibre conditions, not CA examples.")


if __name__ == "__main__":
    main()
