"""Exact residue-fibre test for degree-20 CA polynomials with five roots.

Inputs: p=2 and p=5 residue-class multiplicities from the exact Hasse-CA
classifications, the p=19 simple centroid root, and the global root-multiplicity
cap M<=6. The script checks all five-root multiplicity partitions and all
assignments of the five actual roots to the six joint (p=2,p=5) residue cells.
"""
from itertools import product

P2 = {"V1": (16, 4)}  # M=5 or 6 forces the zero fibre to have size 16.
P5_BY_M = {
    5: {"U1": (5, 10, 5), "U2": (5, 5, 10), "U3": (10, 5, 5)},
    6: {"U3": (10, 5, 5)},
}
EXPECTED = {
    (1, 1, 6, 6, 6): False,
    (1, 2, 5, 6, 6): False,
    (1, 3, 4, 6, 6): False,
    (1, 3, 5, 5, 6): True,
    (1, 4, 4, 5, 6): True,
    (1, 4, 5, 5, 5): True,
}

def partitions(total, slots, max_part, minimum=1):
    if slots == 0:
        if total == 0:
            yield ()
        return
    for x in range(minimum, min(max_part, total) + 1):
        for tail in partitions(total - x, slots - 1, max_part, x):
            yield (x,) + tail

def root_patterns(M):
    return [(1,) + p for p in partitions(19, 4, M) if p[-1] == M]

def compatible(pattern):
    M = max(pattern)
    found = []
    for chosen_idx, multiplicity in enumerate(pattern):
        if multiplicity != M:
            continue
        for centroid_idx, multiplicity in enumerate(pattern):
            if centroid_idx == chosen_idx or multiplicity != 1:
                continue
            other = [pattern[i] for i in range(5)
                     if i not in (chosen_idx, centroid_idx)]
            for p2_name, rows in P2.items():
                for p5_name, cols in P5_BY_M[M].items():
                    for other_cells in product(range(6), repeat=3):
                        base = [0] * 6
                        base[0] = M  # chosen maximum-multiplicity root is (0,0)
                        for mult, cell in zip(other, other_cells):
                            base[cell] += mult
                        for centroid_cell in range(6):
                            cells = base.copy()
                            cells[centroid_cell] += 1  # simple p=19 centroid
                            row_sums = (sum(cells[:3]), sum(cells[3:]))
                            col_sums = tuple(cells[j] + cells[j+3]
                                             for j in range(3))
                            if row_sums == rows and col_sums == cols:
                                found.append((p2_name, p5_name, chosen_idx,
                                              centroid_idx, other_cells,
                                              centroid_cell, tuple(cells)))
    return found

all_patterns = []
for M in (5, 6):
    all_patterns.extend(root_patterns(M))
assert set(all_patterns) == set(EXPECTED)

for pattern in sorted(all_patterns):
    found = compatible(pattern)
    assert bool(found) == EXPECTED[pattern], (pattern, len(found))
    print(f"{pattern}: {'compatible' if found else 'excluded'}; assignments={len(found)}")
    if found:
        print("  example:", found[0])
print("All five-root multiplicity patterns checked against the joint residue fibres.")
