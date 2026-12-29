#!/usr/bin/env python3
"""Exact p=2, p=5, p=19 residue-fibre census for six distinct roots.

Inputs:
* a simple centroid root from the characteristic-19 degree-20 reduction;
* the p=2 row margins (4,16) or (16,4);
* the p=5 column margins (5,10,5), (5,5,10), or (10,5,5);
* maximum root multiplicity at most six;
* the distinguished maximum-multiplicity root is in the zero row/column
  after translating it to zero for the p=2 and p=5 reductions.

The three-prime root-count bound already excludes six-root configurations
with maximum multiplicity at most four. Hence only maximum multiplicities
five and six need to be checked here. Since the distinguished root has
multiplicity at least five, its p=2 zero fibre must have size 16. For
multiplicity six, its p=5 zero fibre must have size 10 as well.

The centroid normalization is different from the p=2/p=5 maximum-root
normalization. The simple centroid root is therefore allowed in any of the
six joint cells; this script does not impose an unsupported cell restriction.

This file exhausts all sorted six-part profiles and all assignments of the
six roots to the six joint cells. It certifies only a necessary-condition
census. It neither constructs a Casas-Alvero polynomial nor excludes any
of the profiles that survive.
"""

from itertools import combinations_with_replacement, product

P2_ROWS = {(16, 4)}
P5_COLUMNS_BY_MAX = {
    5: {(5, 10, 5), (5, 5, 10), (10, 5, 5)},
    6: {(10, 5, 5)},
}

ALL_PROFILES = [
    profile
    for profile in combinations_with_replacement(range(1, 7), 6)
    if sum(profile) == 20 and 1 in profile and max(profile) in (5, 6)
]

EXPECTED = {
    (1, 1, 2, 5, 5, 6): 1,
    (1, 1, 3, 4, 5, 6): 5,
    (1, 1, 3, 5, 5, 5): 7,
    (1, 1, 4, 4, 4, 6): 3,
    (1, 1, 4, 4, 5, 5): 7,
    (1, 2, 2, 4, 5, 6): 3,
    (1, 2, 2, 5, 5, 5): 7,
    (1, 2, 3, 3, 5, 6): 3,
    (1, 2, 3, 4, 4, 6): 5,
    (1, 2, 3, 4, 5, 5): 17,
    (1, 2, 4, 4, 4, 5): 4,
    (1, 3, 3, 3, 5, 5): 2,
    (1, 3, 3, 4, 4, 5): 6,
}


def cell_margins(cells):
    """Return the two p=2 row sums and three p=5 column sums."""
    rows = (sum(cells[:3]), sum(cells[3:]))
    columns = tuple(cells[j] + cells[j + 3] for j in range(3))
    return rows, columns


def compatible_tables(profile):
    """Enumerate joint-cell tables, pinning one maximum root to cell (0,0)."""
    maximum = max(profile)
    allowed_columns = P5_COLUMNS_BY_MAX[maximum]
    tables = set()

    # The maximum root may occupy any one of the equal maximum parts.
    # All other five distinct roots are then assigned independently to one
    # of the six joint p=2/p=5 residue cells.
    for maximum_index, multiplicity in enumerate(profile):
        if multiplicity != maximum:
            continue

        other_indices = [
            index for index in range(6) if index != maximum_index
        ]
        for assignment in product(range(6), repeat=5):
            cells = [0] * 6
            cells[0] = maximum
            for index, cell in zip(other_indices, assignment):
                cells[cell] += profile[index]

            rows, columns = cell_margins(cells)
            if rows in P2_ROWS and columns in allowed_columns:
                tables.add((tuple(cells[:3]), tuple(cells[3:])))

    return tables


def main():
    assert len(ALL_PROFILES) == 18
    surviving = {
        profile: compatible_tables(profile)
        for profile in ALL_PROFILES
    }
    surviving = {
        profile: tables for profile, tables in surviving.items() if tables
    }

    assert {
        profile: len(tables) for profile, tables in surviving.items()
    } == EXPECTED

    # Sanity checks: the p=5 zero column has size at least the selected
    # maximum multiplicity; the p=2 zero row has size 16.
    for profile, tables in surviving.items():
        maximum = max(profile)
        assert maximum in (5, 6)
        for top, bottom in tables:
            assert sum(top) == 16 and sum(bottom) == 4
            columns = tuple(top[j] + bottom[j] for j in range(3))
            assert columns in P5_COLUMNS_BY_MAX[maximum]
            assert top[0] >= maximum

    print(f"Checked {len(ALL_PROFILES)} sorted six-root multiplicity profiles.")
    print(f"{len(surviving)} profiles satisfy all three-prime marginal constraints.")
    for profile, tables in sorted(surviving.items()):
        print(f"{profile}: {len(tables)} compatible joint-cell table(s)")
        for top, bottom in sorted(tables):
            print(f"  p2 rows={top}, {bottom}; p5 columns="
                  f"{tuple(top[j] + bottom[j] for j in range(3))}")
    print("These are necessary fibre patterns only; none is asserted realizable.")


if __name__ == "__main__":
    main()
