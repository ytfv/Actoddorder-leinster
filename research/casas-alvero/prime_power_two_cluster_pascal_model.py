#!/usr/bin/env python3
"""Exact audit of the n=12 two-prime cluster/Pascal-budget model."""
from math import prod

ROOTS = (3, 9, 0, 4, 10, -44)
MULTS = (7, 1, 1, 1, 1, 1)
N = sum(MULTS)
DELTA = N - max(MULTS)
KAPPA = (1, 1, 2, 1, 0, 0)
ASSIGNMENT = (2, 3, 4, 1, 5)  # labels: u,w,c,c,alpha by zero-based index below
WITNESS_LABELS = (2, 1, 3, 2, 0)  # k=1,...,5 -> c,u,w,c,alpha


def vp(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("valuation of zero is infinite")
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def coeffs_for_i(i: int, max_k: int = DELTA) -> list[int]:
    """Return [T^k] product_{j != i}(1+(a_i-a_j)T)^m_j."""
    out = [1] + [0] * max_k
    for j, (a_j, m_j) in enumerate(zip(ROOTS, MULTS)):
        if i == j:
            continue
        c = ROOTS[i] - a_j
        factor = [0] * (max_k + 1)
        for s in range(min(m_j, max_k) + 1):
            # Binomial coefficients are generated exactly by Python integers.
            from math import comb
            factor[s] = comb(m_j, s) * c**s
        nxt = [0] * (max_k + 1)
        for r, ar in enumerate(out):
            for s, bs in enumerate(factor[: max_k - r + 1]):
                nxt[r + s] += ar * bs
        out = nxt
    return out


def main() -> None:
    assert N == 12 and DELTA == 5
    assert sum(m * a for m, a in zip(MULTS, ROOTS)) == 0

    # Exact two-block cluster masses and cross-block unit differences.
    A2 = {0, 1}
    B2 = {2, 3, 4, 5}
    A3 = {0, 1, 2}
    B3 = {3, 4, 5}
    assert sum(MULTS[i] for i in A2) == 8
    assert sum(MULTS[i] for i in B2) == 4
    assert sum(MULTS[i] for i in A3) == 9
    assert sum(MULTS[i] for i in B3) == 3
    assert all((ROOTS[i] - ROOTS[j]) % 2 == 0 for S in (A2, B2) for i in S for j in S)
    assert all((ROOTS[i] - ROOTS[j]) % 2 == 1 for i in A2 for j in B2)
    assert all((ROOTS[i] - ROOTS[j]) % 3 == 0 for S in (A3, B3) for i in S for j in S)
    assert all((ROOTS[i] - ROOTS[j]) % 3 != 0 for i in A3 for j in B3)

    # Every selected witness is an interior label; q=3 and q=4
    # witnesses lie in the corresponding small block.
    interior = {0, 1, 2, 3}
    assert all(i in interior for i in WITNESS_LABELS)
    assert WITNESS_LABELS[2] in B3  # k=q=3
    assert WITNESS_LABELS[3] in B2  # k=q=4

    loads = [m + k for m, k in zip(MULTS, KAPPA)]
    assert sum(KAPPA) == DELTA
    assert all(loads[i] + loads[j] <= N
               for i in range(len(loads)) for j in range(i + 1, len(loads)))

    all_coeffs = [coeffs_for_i(i) for i in range(len(ROOTS))]
    rows = {k: [all_coeffs[i][k] for i in range(len(ROOTS))] for k in range(1, DELTA + 1)}
    Ys = {k: prod(rows[k]) for k in range(1, DELTA + 1)}

    # Verify the stated residue signatures.
    assert all(rows[4][i] % 2 == 1 for i in A2)
    assert all(rows[4][i] % 2 == 0 for i in B2)
    assert all(rows[3][i] % 3 == 2 for i in A3)
    assert all(rows[3][i] % 3 == 0 for i in B3)

    assert Ys[1] == 0
    assert all(Ys[k] != 0 for k in range(2, DELTA + 1))

    print("centroid and degree:", 0, N)
    print("p=2 blocks:", sorted(A2), sorted(B2), "weights:", 8, 4)
    print("p=3 blocks:", sorted(A3), sorted(B3), "weights:", 9, 3)
    print("witness counts:", KAPPA, "loads:", loads)
    print("g_1:", rows[1])
    print("g_3:", rows[3])
    print("g_4:", rows[4])
    print("Y_1..Y_5:", [Ys[k] for k in range(1, DELTA + 1)])
    print("all exact model checks passed")
