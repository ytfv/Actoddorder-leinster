#!/usr/bin/env python3
"""Exhaustive five-prime residue-partition audit for degree-20 profile (1,1,2,5,5,6).

For p=3,17,19, every block mass is restricted by the binomial-normal-form
integrality lemma and Lucas' theorem; the centroid equation is then solved
over an algebraic closure. For p=2,5, the Frobenius quotient U(X^Q) is
Hasse-Casas--Alvero and its low-degree root multiplicities are classified.
All polynomial calculations below use exact modular integer arithmetic.
"""
from __future__ import annotations

from math import comb

LABELS = ("C", "A", "B", "D", "E", "F")
MULT = (1, 1, 2, 5, 5, 6)
DEGREE = sum(MULT)


def set_partitions(items: tuple[int, ...]):
    """Yield all set partitions once."""
    if not items:
        yield ()
        return
    first, *rest = items
    for part in set_partitions(tuple(rest)):
        yield ((first,),) + part
        for i in range(len(part)):
            yield part[:i] + ((first,) + part[i],) + part[i + 1:]


def canon(part):
    return tuple(sorted(tuple(sorted(block)) for block in part))


def mass(block) -> int:
    return sum(MULT[i] for i in block)


def poly_mul(left: list[int], right: list[int], prime: int) -> list[int]:
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] = (out[i + j] + a * b) % prime
    return out


def polynomial_from_weights(weighted_roots, prime: int):
    out = [1]
    for root, exponent in weighted_roots:
        factor = [
            comb(exponent, j) * pow((-root) % prime, exponent - j, prime) % prime
            for j in range(exponent + 1)
        ]
        out = poly_mul(out, factor, prime)
    return out


def polynomial_from_blocks(positions, prime: int, weight_scale: int = 1):
    weighted = []
    for block, root in positions.items():
        if mass(block) % weight_scale:
            raise AssertionError("block mass is not divisible by the Frobenius power")
        weighted.append((root, mass(block) // weight_scale))
    return polynomial_from_weights(weighted, prime)


def hasse_value(poly: list[int], order: int, root: int, prime: int) -> int:
    return sum(
        comb(j, order) * poly[j] * pow(root, j - order, prime)
        for j in range(order, len(poly))
    ) % prime


def missing_weight_orders(weighted_roots, prime: int, degree: int):
    poly = polynomial_from_weights(weighted_roots, prime)
    return [
        order for order in range(1, degree)
        if not any(hasse_value(poly, order, root, prime) == 0
                   for root, _ in weighted_roots)
    ]


def missing_block_orders(positions, prime: int, degree: int, weight_scale: int = 1):
    poly = polynomial_from_blocks(positions, prime, weight_scale)
    return [
        order for order in range(1, degree)
        if not any(hasse_value(poly, order, root, prime) == 0
                   for root in positions.values())
    ]


def classify_centroid_positions(part, prime: int):
    """Solve sum(block_mass * residue)=0 with C's block fixed at 0.

    The return value is a normalized F_p solution. None means there is no
    solution with distinct residue blocks. An assertion signals a case in
    which an extension-field parameter would need separate treatment.
    """
    cblock = next(block for block in part if 0 in block)
    others = [block for block in part if block != cblock]
    active = [block for block in others if mass(block) % prime]
    inactive = [block for block in others if mass(block) % prime == 0]
    positions = {cblock: 0}

    if not active:
        if len(inactive) != 1:
            raise AssertionError("zero centroid equation leaves free residue parameters")
        positions[inactive[0]] = 1
        return positions
    if len(active) == 1:
        return None
    if len(active) == 2:
        if inactive:
            raise AssertionError("two active blocks plus inactive blocks leave free parameters")
        first, second = active
        a, b = mass(first) % prime, mass(second) % prime
        if (a + b) % prime == 0:
            return None  # the equation forces equal residues, merging the blocks
        positions[first] = (-b * pow(a, -1, prime)) % prime
        positions[second] = 1
        if positions[first] in (0, 1):
            raise AssertionError("normalized active blocks are not distinct nonzero residues")
        return positions
    raise AssertionError("three or more active blocks require a separate extension-field analysis")


def audit_p2(all_parts):
    # binom(20,s) is odd exactly for s=4,16,20; equivalently 4 | s.
    assert {s for s in range(1, 21) if comb(20, s) % 2} == {4, 16, 20}
    candidates = [
        canon(part) for part in all_parts
        if len(part) > 1 and all(mass(block) % 4 == 0 for block in part)
    ]
    assert len(candidates) == 7
    profiles = [tuple(sorted(mass(block) // 4 for block in part)) for part in candidates]
    assert profiles.count((1, 4)) == 1 and profiles.count((2, 3)) == 6

    # U=(X-a)^2(X-b)^3 or U=(X-a)^3(X-b)^2 has
    # H^[3]U(a)=H^[3]U(b)=(a-b)^2 != 0 in characteristic 2.
    for left, right in ((2, 3), (3, 2)):
        poly = polynomial_from_weights([(0, left), (1, right)], 2)
        assert hasse_value(poly, 3, 0, 2) != 0
        assert hasse_value(poly, 3, 1, 2) != 0

    accepted = next(part for part in candidates
                    if tuple(sorted(mass(block) // 4 for block in part)) == (1, 4))
    cblock = next(block for block in accepted if 0 in block)
    other = next(block for block in accepted if block != cblock)
    assert mass(cblock) == 4 and mass(other) == 16
    positions = {cblock: 0, other: 1}
    assert missing_weight_orders([(0, 1), (1, 4)], 2, 5) == []
    assert missing_block_orders(positions, 2, 20) == []
    return accepted


def audit_p5(all_parts):
    # binom(20,s) is nonzero mod 5 exactly for s=5,10,15,20.
    assert {s for s in range(1, 21) if comb(20, s) % 5} == {5, 10, 15, 20}
    candidates = [
        canon(part) for part in all_parts
        if len(part) > 1 and all(mass(block) % 5 == 0 for block in part)
    ]
    assert len(candidates) == 4
    profiles = [tuple(sorted(mass(block) // 5 for block in part)) for part in candidates]
    assert profiles.count((1, 1, 2)) == 1
    assert profiles.count((2, 2)) == 1
    assert profiles.count((1, 3)) == 2

    # U with multiplicities (2,2) fails at order 2; (1,3) fails at order 3.
    assert 2 in missing_weight_orders([(0, 2), (1, 2)], 5, 4)
    assert 3 in missing_weight_orders([(0, 1), (1, 3)], 5, 4)

    # For U=X^2(X-a)(X-b), a,b != 0 and a != b:
    # H^[2]U(0)=ab, H^[2]U(a)=3a(a+b), H^[2]U(b)=3b(a+b).
    # The CA condition therefore forces a+b=0. Since the original roots
    # map by Frobenius x -> x^5, after normalizing one to 1 the other is
    # -1=4 in F_5. This is the unique labelled (2,1,1) partition.
    accepted = next(part for part in candidates
                    if tuple(sorted(mass(block) // 5 for block in part)) == (1, 1, 2))
    cblock = next(block for block in accepted if 0 in block)
    assert mass(cblock) == 10
    other = [block for block in accepted if block != cblock]
    assert sorted(mass(block) for block in other) == [5, 5]
    positions = {cblock: 0, other[0]: 1, other[1]: 4}
    assert missing_weight_orders([(0, 2), (1, 1), (4, 1)], 5, 4) == []
    assert missing_block_orders(positions, 5, 20) == []
    return accepted


def audit_centroid_prime(all_parts, prime: int, expected, rejected_orders=None):
    candidates = [
        canon(part) for part in all_parts
        if len(part) > 1
        and all(comb(DEGREE, mass(block)) % prime != 0 for block in part)
    ]
    classified = {}
    for part in candidates:
        positions = classify_centroid_positions(part, prime)
        if positions is not None:
            classified[part] = positions
    assert set(classified) == set(expected), (
        f"p={prime}: centroid-compatible partitions differ; "
        f"got={list(classified)}, expected={list(expected)}"
    )
    for part, positions in classified.items():
        assert len(set(positions.values())) == len(positions)
        assert sum(mass(block) * root for block, root in positions.items()) % prime == 0

    rejected_orders = rejected_orders or {}
    for part, missing in rejected_orders.items():
        assert part in classified
        assert missing_block_orders(classified[part], prime, 20) == missing
    for part in set(classified) - set(rejected_orders):
        assert missing_block_orders(classified[part], prime, 20) == []
    return classified


def main():
    all_parts = list(set_partitions(tuple(range(6))))
    assert len(all_parts) == 203 and len(set(all_parts)) == 203

    p2 = audit_p2(all_parts)
    p5 = audit_p5(all_parts)

    p3a = canon(((0, 1), (2, 3, 4, 5)))
    p3b = canon(((0, 2, 5), (1,), (3, 4)))
    p3bad = canon(((0, 3, 4), (1, 2, 5)))
    audit_centroid_prime(all_parts, 3, {p3a, p3b, p3bad}, {p3bad: [11]})

    p17a = canon(((0, 2), (1, 3, 4, 5)))
    p17b = canon(((0, 3, 4, 5), (1,), (2,)))
    p17bad = canon(((0,), (1,), (2, 3, 4, 5)))
    audit_centroid_prime(all_parts, 17, {p17a, p17b, p17bad}, {p17bad: [18]})

    p19a = canon(((0,), (1, 2, 3, 4, 5)))
    audit_centroid_prime(all_parts, 19, {p19a})

    print("PASS: all 203 labelled set partitions of multiplicities (1,1,2,5,5,6) enumerated.")
    print("p=2: seven admissible partitions reduce to one Hasse-CA model, with block masses (4,16).")
    print("p=3: two compatible models remain; the (11,9) model fails at Hasse order 11.")
    print("p=5: four admissible partitions reduce to one quotient profile (2,1,1); simple roots are opposite.")
    print("p=17: two compatible models remain; the (1,1,18) model fails at Hasse order 18.")
    print("p=19: the centroid block is forced to mass 1 and the other block to mass 19.")
    print("PASS: all surviving normalized residue coordinates lie in the prime fields;")
    print("      no finite-field point search was used to exclude extension-field configurations.")


if __name__ == "__main__":
    main()
