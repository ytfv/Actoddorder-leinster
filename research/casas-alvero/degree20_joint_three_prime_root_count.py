"""Exact integer optimization for degree-20 p=2,5,19 residue fibres.

The p=2 and p=5 marginals are from the exact Hasse-CA reductions. The p=19
reduction has one simple centroid root and nineteen roots in the other fibre.
This script minimizes the number of distinct roots forced by every compatible
2x3 matrix and every possible cell containing that centroid root.
"""
P2 = {"V0": (4, 16), "V1": (16, 4)}
P5 = {"U1": (5, 10, 5), "U2": (5, 5, 10), "U3": (10, 5, 5)}
EXPECTED = {2: 11, 3: 8, 4: 7, 5: 5, 6: 5}

def ceil_div(a, b):
    return (a + b - 1) // b

def allowed_p2(M):
    return {name: rows for name, rows in P2.items() if rows[0] >= M}

def allowed_p5(M):
    return {name: cols for name, cols in P5.items() if cols[0] >= M}

def matrices(row0, cols, M):
    for x0 in range(M, cols[0] + 1):
        for x1 in range(cols[1] + 1):
            x2 = row0 - x0 - x1
            if 0 <= x2 <= cols[2]:
                top = (x0, x1, x2)
                bottom = tuple(c - x for c, x in zip(cols, top))
                yield top + bottom

def root_lower_bound(cells, centroid_cell, M):
    total = 0
    for i, q in enumerate(cells):
        if q == 0:
            continue
        if i == centroid_cell:
            # One of the roots in this cell is the simple centroid root.
            total += 1 + ceil_div(q - 1, M)
        else:
            total += ceil_div(q, M)
    return total

for M, expected in EXPECTED.items():
    candidates = []
    for p2_name, rows in allowed_p2(M).items():
        for p5_name, cols in allowed_p5(M).items():
            for cells in matrices(rows[0], cols, M):
                for centroid_cell, q in enumerate(cells):
                    if q == 0:
                        continue
                    # The chosen multiplicity-M root and the simple centroid
                    # are distinct, even if they occupy the same residue cell.
                    if centroid_cell == 0 and q < M + 1:
                        continue
                    bound = root_lower_bound(cells, centroid_cell, M)
                    candidates.append((bound, p2_name, p5_name,
                                       cells[:3], cells[3:], centroid_cell))
    assert candidates, M
    best = min(x[0] for x in candidates)
    assert best == expected, (M, best, expected)
    witness = next(x for x in candidates if x[0] == best)
    print(f"M={M}: at least {best} distinct roots; attaining data {witness[1:]}")
print("All three-prime joint-fibre root-count bounds verified exhaustively.")
