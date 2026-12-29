#!/usr/bin/env python3
"""Exhaustive p=17 residue-partition audit for the (1,1,2,5,5,6) profile.

This checker enumerates all set partitions of the six labelled roots,
filters them by the Lucas coefficient-vanishing condition, and then uses
the centroid equation to classify all possible distinct nonzero residue
positions. The argument is over an algebraic closure: it does not assume
that residue coordinates initially lie in F_17.

It then independently reconstructs the three remaining residue polynomials
and checks their Hasse-witness sets. Two are retained and the (1,1,18)
model fails at order 18.
"""
from __future__ import annotations

from math import comb

P = 17
LABELS = ("C", "A", "B", "D", "E", "F")
MULT = (1, 1, 2, 5, 5, 6)
ALLOWED_MASSES = {m for m in range(1, 21) if comb(20, m) % P != 0}


def set_partitions(items: tuple[int, ...]):
    """Yield every set partition once, with deterministic block order."""
    if not items:
        yield ()
        return
    first, *rest = items
    for part in set_partitions(tuple(rest)):
        yield ((first,),) + part
        for i in range(len(part)):
            yield part[:i] + ((first,) + part[i],) + part[i + 1 :]


def block_mass(block: tuple[int, ...]) -> int:
    return sum(MULT[i] for i in block)


def canon(part):
    return tuple(sorted((tuple(sorted(block)) for block in part)))


def classify_centroid_partition(part):
    """Classify centroid-compatible block positions over Fbar_17.

    C's block is at 0. Every other block has a distinct nonzero position.
    The centroid equation is sum(mass(block) * position(block)) = 0.
    """
    cblock = next(block for block in part if 0 in block)
    other = [block for block in part if block != cblock]
    residues = [block_mass(block) % P for block in other]
    active = [(block, mass) for block, mass in zip(other, residues) if mass]
    inactive = [(block, mass) for block, mass in zip(other, residues) if not mass]

    if len(active) == 0:
        # The only such admissible partition must have one non-centroid
        # block; its unique nonzero position can be scaled to 1.
        assert len(inactive) == 1, (
            "a zero-coefficient centroid equation would leave multiple "
            "free non-centroid residue positions"
        )
        return {cblock: 0, inactive[0][0]: 1}

    if len(active) == 1:
        # A single nonzero coefficient times a nonzero residue cannot sum
        # to zero, independently of the residue field extension.
        return None

    if len(active) == 2:
        (b1, a), (b2, b) = active
        if (a + b) % P == 0:
            # a*x+b*y=0 then forces x=y, contrary to distinct blocks.
            return None
        # Normalize the second active block to 1. The first coordinate is
        # forced to -b/a, which lies in F_17. Inactive blocks, if any, would
        # still be free; the exhaustive census asserts none occur here.
        assert not inactive, (
            "a two-coefficient centroid equation plus a zero-coefficient "
            "block would leave an additional free residue position"
        )
        return {cblock: 0, b1: (-b * pow(a, -1, P)) % P, b2: 1}

    # Three or more active coefficients would leave extension-field
    # solutions not captured by an F_17 point search. The exhaustive
    # labelled partition census below asserts this case never occurs.
    raise AssertionError("unexpected partition with >=3 nonzero non-centroid masses")


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return out


def residue_polynomial(block_positions):
    out = [1]
    for block, root in block_positions.items():
        mass = block_mass(block)
        factor = [comb(mass, j) * pow(-root, mass - j, P) % P
                  for j in range(mass + 1)]
        out = poly_mul(out, factor)
    return out


def hasse_value(poly, order, root):
    return sum(
        comb(j, order) * poly[j] * pow(root, j - order, P)
        for j in range(order, len(poly))
    ) % P


def witness_labels(positions):
    poly = residue_polynomial(positions)
    return {
        k: set(
            LABELS[i]
            for block, root in positions.items()
            if hasse_value(poly, k, root) == 0
            for i in block
        )
        for k in range(1, 20)
    }


def main():
    all_parts = list(set_partitions(tuple(range(6))))
    assert len(all_parts) == 203 and len(set(all_parts)) == 203
    assert ALLOWED_MASSES == {1, 2, 3, 17, 18, 19, 20}

    # Lucas' theorem: only block masses with binom(20,m) != 0 mod 17
    # can occur in an admissible reduction.
    admissible = [
        canon(part)
        for part in all_parts
        if len(part) > 1
        and all(block_mass(block) in ALLOWED_MASSES for block in part)
    ]
    assert len(admissible) == 9

    classified = {}
    for part in admissible:
        cblock = next(block for block in part if 0 in block)
        other = [block for block in part if block != cblock]
        nonzero_count = sum(block_mass(block) % P != 0 for block in other)
        assert nonzero_count <= 2
        zero_count = len(other) - nonzero_count
        assert not (nonzero_count == 0 and zero_count != 1)
        assert not (nonzero_count == 2 and zero_count != 0)
        positions = classify_centroid_partition(part)
        if positions is not None:
            classified[part] = positions

    models = list(classified.items())
    assert len(models) == 3

    by_profile = {}
    for part, positions in models:
        masses = tuple(sorted(block_mass(block) for block in part))
        by_profile[masses] = (part, positions)
        block_at_zero = next(block for block in part if 0 in block)
        assert positions[block_at_zero] == 0
        assert len(set(positions.values())) == len(positions)
        assert all(root != 0 for block, root in positions.items()
                   if block != block_at_zero)
        assert sum(block_mass(block) * root
                   for block, root in positions.items()) % P == 0
    assert set(by_profile) == {(3, 17), (1, 1, 18), (1, 2, 17)}

    # Canonical positional representatives for the three survivors.
    p17a = by_profile[(3, 17)]
    p17b = by_profile[(1, 2, 17)]
    p17bad = by_profile[(1, 1, 18)]

    def assert_model(model, expected_roots, missing):
        part, positions = model
        actual = {}
        for block, root in positions.items():
            for i in block:
                actual[LABELS[i]] = root
        assert actual == expected_roots, (actual, expected_roots)
        witnesses = witness_labels(positions)
        absent = [k for k in range(1, 20) if not witnesses[k]]
        assert absent == missing, absent
        return witnesses

    a = assert_model(p17a,
                     {"C": 0, "B": 0, "A": 1, "D": 1, "E": 1, "F": 1},
                     [])
    b = assert_model(p17b,
                     {"C": 0, "D": 0, "E": 0, "F": 0,
                      "A": 15, "B": 1},
                     [])
    # This is a scalar multiple of the repository's convention
    # A=1, B=D=E=F=16; the Hasse-witness labels are affine-invariant.
    bad = assert_model(p17bad,
                       {"C": 0, "A": 16, "B": 1,
                        "D": 1, "E": 1, "F": 1},
                       [18])

    # Recheck the high-order witness labels which feed the cross-prime
    # intersection.
    assert a[18] == {"C", "B"} and a[17] == {"C", "B"}
    assert b[18] == {"B"} and b[17] == {"A", "B"}
    assert bad[18] == set()

    print("PASS: enumerated all 203 labelled set partitions.")
    print(f"PASS: {len(admissible)} nontrivial partitions satisfy Lucas' block-mass condition.")
    print("PASS: all admissible partitions have at most two non-centroid masses nonzero mod 17.")
    print("PASS: exactly three centroid-compatible models remain: (3,17), (1,2,17), (1,1,18).")
    print("PASS: every surviving coordinate is forced into F_17 after affine normalisation;")
    print("      no assumption that the residue field equals F_17 was used.")
    print("PASS: the first two models are Hasse-compatible; the (1,1,18) model fails at order 18.")


if __name__ == "__main__":
    main()
