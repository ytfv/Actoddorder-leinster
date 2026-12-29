"""Exact integer optimization for the degree-20 p=2/p=5 residue fibres.

The residue classifications are proved separately in the accompanying note.
This script enumerates all 2x3 nonnegative integer matrices with the allowed
marginals and the chosen maximum-multiplicity root in the (0,0) cell.
"""
P2 = {
    "V0": (4, 16),
    "V1": (16, 4),
}
P5 = {
    "U1": (5, 10, 5),
    "U2": (5, 5, 10),
    "U3": (10, 5, 5),
}

def ceil_div(a, b):
    return (a + b - 1) // b

def allowed_p2(M):
    return {k:v for k,v in P2.items() if v[0] >= M}

def allowed_p5(M):
    return {k:v for k,v in P5.items() if v[0] >= M}

def matrices(row0, cols, M):
    out = []
    for x0 in range(M, cols[0] + 1):
        for x1 in range(cols[1] + 1):
            x2 = row0 - x0 - x1
            if not 0 <= x2 <= cols[2]:
                continue
            top = (x0, x1, x2)
            bottom = tuple(c - x for c, x in zip(cols, top))
            out.append((top, bottom))
    return out

def root_lower_bound(matrix, M):
    return sum(ceil_div(x, M) for row in matrix for x in row if x)

EXPECTED = {2: 11, 3: 8, 4: 7, 5: 5, 6: 4}

for M, expected in EXPECTED.items():
    candidates = []
    for p2_name, rows in allowed_p2(M).items():
        for p5_name, cols in allowed_p5(M).items():
            for top, bottom in matrices(rows[0], cols, M):
                matrix = (top, bottom)
                candidates.append((root_lower_bound(matrix, M),
                                   p2_name, p5_name, matrix))
    assert candidates, M
    best = min(x[0] for x in candidates)
    assert best == expected, (M, best, expected)
    witness = next(x for x in candidates if x[0] == best)
    print(f"M={M}: at least {best} distinct roots; attaining matrix {witness[1:]}")
print("All joint-fibre root-count bounds verified by exhaustive integer enumeration.")
