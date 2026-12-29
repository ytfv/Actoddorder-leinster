#!/usr/bin/env python3
"""Exact four-strand check for four consecutive edges in one lobe.

Run:
    python3 four_edge_window_exact_check.py

The four strands are e0,e1,e2,e3 in cycle order. Their crossing
orders are restricted by the degree-2 endpoint gadgets:
  e1: e0,e3,e2
  e2: e1,e0,e3
  e0: either e2,e3,e1 or e3,e2,e1
  e3: either e2,e0,e1 or e2,e1,e0

Choose the three auxiliary degree-2 endpoint-gadget signs as negative
in the original cyclic strand orientations (bit 1 below). This is an
allowed independent choice at each degree-2 vertex: either sign for
the auxiliary crossing collapses to the same original valence-2 vertex.
The other three signs are exhaustively enumerated.

Planarity is checked by constructing the dart rotation system, computing
all face-boundary vectors over GF(2), and verifying that they span the
graph cycle space. The connected graph has E=16, V=14, and cycle rank 3.
"""
from itertools import product

PAIRS = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def face_boundary_h1_rank(orders, sign):
    n = 4
    pair_id = {pair: i for i, pair in enumerate(PAIRS)}
    dart_count = 4 * len(PAIRS) + 2 * n
    rotation = [None] * dart_count
    reverse = [None] * dart_count

    def plus(i, j):
        k = pair_id[tuple(sorted((i, j)))]
        return 4 * k + (0 if i < j else 1)

    def minus(i, j):
        k = pair_id[tuple(sorted((i, j)))]
        return 4 * k + (2 if i < j else 3)

    for i, j in PAIRS:
        k = pair_id[i, j]
        cyclic = [4 * k, 4 * k + 1, 4 * k + 2, 4 * k + 3]
        if (sign >> k) & 1:
            cyclic[1], cyclic[3] = cyclic[3], cyclic[1]
        for t, dart in enumerate(cyclic):
            rotation[dart] = cyclic[(t + 1) % 4]

    for strand in range(n):
        head = 4 * len(PAIRS) + 2 * strand
        tail = head + 1
        rotation[head] = head
        rotation[tail] = tail
        previous = tail
        for other in orders[strand]:
            incoming = minus(strand, other)
            reverse[previous] = incoming
            reverse[incoming] = previous
            previous = plus(strand, other)
        reverse[previous] = head
        reverse[head] = previous

    edge_of = {}
    edge_count = 0
    for dart in range(dart_count):
        if dart not in edge_of:
            other = reverse[dart]
            edge_of[dart] = edge_count
            edge_of[other] = edge_count
            edge_count += 1
    assert edge_count == 16
    assert all(x is not None for x in rotation)
    assert all(x is not None for x in reverse)

    visited = set()
    face_vectors = []
    for initial in range(dart_count):
        if initial in visited:
            continue
        dart = initial
        boundary = 0
        while dart not in visited:
            visited.add(dart)
            boundary ^= 1 << edge_of[dart]
            dart = rotation[reverse[dart]]
        assert dart == initial
        face_vectors.append(boundary)

    pivots = {}
    for vector in face_vectors:
        value = vector
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    face_rank = len(pivots)

    # For a connected closed orientable ribbon surface,
    # dim H1 = E - V + 1 - rank(face-boundary map).
    h1_rank = (edge_count - 14 + 1) - face_rank
    return h1_rank, len(face_vectors), face_rank


def main():
    fixed = {0: 1, 3: 1, 5: 1}
    expected = {
        ((2, 3, 1), (2, 0, 1)): {
            (1, 0, 1, 1, 0, 1),
            (1, 1, 0, 1, 1, 1),
        },
        ((2, 3, 1), (2, 1, 0)): {
            (1, 1, 1, 1, 0, 1),
            (1, 0, 0, 1, 1, 1),
        },
        ((3, 2, 1), (2, 0, 1)): {
            (1, 1, 0, 1, 0, 1),
            (1, 0, 1, 1, 1, 1),
        },
        ((3, 2, 1), (2, 1, 0)): set(),
    }

    found = {}
    for first in ((2, 3, 1), (3, 2, 1)):
        for last in ((2, 0, 1), (2, 1, 0)):
            orders = [first, (0, 3, 2), (1, 0, 3), last]
            good = set()
            for free_bits in product((0, 1), repeat=3):
                bits = [0] * 6
                for index, value in fixed.items():
                    bits[index] = value
                for index, value in zip((1, 2, 4), free_bits):
                    bits[index] = value
                sign = sum(value << i for i, value in enumerate(bits))
                h1, _, _ = face_boundary_h1_rank(orders, sign)
                if h1 == 0:
                    good.add(tuple(bits))
            found[first, last] = good

    assert found == expected, (found, expected)
    for (first, last), good in found.items():
        print(f"e0={first}, e3={last}: {len(good)} planar signings")
        for signing in sorted(good):
            print("  sign bits (01,02,03,12,13,23):", signing)
    print("PASS: all 32 admissible order/sign cases independently checked.")


if __name__ == "__main__":
    main()
