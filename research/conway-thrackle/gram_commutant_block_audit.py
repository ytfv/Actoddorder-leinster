#!/usr/bin/env python3
"""Dependency-free exact audit of the mixed Gram commutant identities.

This checks block algebra for all symmetric idempotent matrices of size <= 5
and every contiguous three-block partition.  It is not a figure-eight
crossing-order search.
"""

def transpose(a):
    if not a:
        return []
    return [list(col) for col in zip(*a)]


def mm(a, b):
    if not a:
        return []
    if not b:
        return [[] for _ in a]
    rows, inner, cols = len(a), len(b), len(b[0])
    assert len(a[0]) == inner
    return [
        [sum(a[i][k] * b[k][j] for k in range(inner)) & 1
         for j in range(cols)]
        for i in range(rows)
    ]


def xor(a, b):
    assert len(a) == len(b)
    return [[x ^ y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def zero(rows, cols):
    return [[0] * cols for _ in range(rows)]


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def symmetric_matrix(n, mask):
    a = zero(n, n)
    bit = 0
    for i in range(n):
        for j in range(i, n):
            value = (mask >> bit) & 1
            bit += 1
            a[i][j] = value
            a[j][i] = value
    return a


def block(a, row_start, row_end, col_start, col_end):
    return [row[col_start:col_end] for row in a[row_start:row_end]]


def audit_partition(b, r, s, t):
    n = r + s + t
    X = block(b, 0, r, 0, r)
    Y = block(b, r, r + s, r, r + s)
    U = block(b, 0, r, r + s, n)
    V = block(b, r, r + s, r + s, n)
    L = block(b, r + s, n, r + s, n)

    Ut, Vt = transpose(U), transpose(V)
    assert xor(mm(X, X), mm(U, Ut)) == X
    assert xor(mm(Y, Y), mm(V, Vt)) == Y
    assert mm(U, Vt) == zero(r, s)
    assert xor(mm(X, U), mm(U, L)) == U
    assert xor(mm(Y, V), mm(V, L)) == V

    G = mm(Ut, U)
    H = mm(Vt, V)
    F = xor(mm(L, L), L)
    assert xor(xor(G, H), mm(L, L)) == L
    assert mm(G, L) == mm(L, G)
    assert mm(H, L) == mm(L, H)
    assert mm(G, H) == zero(t, t)
    assert mm(G, G) == mm(G, F)
    assert mm(H, H) == mm(H, F)

    # Check the compressed symmetric identities used in the proof.
    Il = xor(ident(t), L)
    lhs_a = mm(mm(Ut, X), U)
    lhs_b = mm(mm(Vt, Y), V)
    assert lhs_a == mm(G, Il)
    assert lhs_b == mm(H, Il)
    assert xor(lhs_a, lhs_b) == xor(mm(mm(L, L), L), L)


def self_test(max_n=5):
    for n in range(3, max_n + 1):
        partition_instances = 0
        zero_ab_instances = 0
        idempotents = 0
        for mask in range(1 << (n * (n + 1) // 2)):
            b = symmetric_matrix(n, mask)
            if mm(b, b) != b:
                continue
            idempotents += 1
            for r in range(1, n - 1):
                for s in range(1, n - r):
                    t = n - r - s
                    partition_instances += 1
                    # The required self-A / self-B off-diagonal block is zero.
                    if any(b[i][j] for i in range(r)
                           for j in range(r, r + s)):
                        continue
                    zero_ab_instances += 1
                    audit_partition(b, r, s, t)
        print(
            f"n={n}: symmetric idempotents={idempotents}, "
            f"partition instances={partition_instances}, "
            f"zero-AB instances={zero_ab_instances}"
        )


if __name__ == "__main__":
    self_test()
