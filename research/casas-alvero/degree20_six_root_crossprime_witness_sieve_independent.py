#!/usr/bin/env python3
"""Independent finite-field residue-label checker using Taylor-shift Horner evaluation.

This deliberately does not import the primary binomial-form witness sieve.
It constructs each residue polynomial from its root blocks, then computes
all Hasse values as coefficients of f(r+T) by Horner's rule.  This gives an
independent implementation of the p=2,3,5,17,19 label intersections used
by the six-root cross-prime reduction.
"""
from __future__ import annotations

from math import comb

MULT = {"C": 1, "A": 1, "B": 2, "D": 5, "E": 5, "F": 6}
LABELS = frozenset(MULT)

P2 = [(0, ["D", "E", "F"]), (1, ["C", "A", "B"])]
P5 = [(0, ["C", "A", "B", "F"]), (1, ["D"]), (4, ["E"])]
P19 = [(0, ["A", "B", "D", "E", "F"]), (1, ["C"])]
P3_REJECTED = [(0, ["C", "D", "E"]), (1, ["A", "B", "F"])]
P3_A = [(0, ["C", "A"]), (1, ["B", "D", "E", "F"])]
P3_B = [(0, ["C", "B", "F"]), (1, ["A"]), (2, ["D", "E"])]
P17_REJECTED = [(0, ["C"]), (1, ["A"]), (16, ["B", "D", "E", "F"])]
P17_A = [(0, ["C", "B"]), (1, ["A", "D", "E", "F"])]
P17_B = [(0, ["C", "D", "E", "F"]), (1, ["B"]), (15, ["A"])]

ALLOWED_MODELS = (
    (2, P2), (5, P5), (19, P19), (3, P3_A), (3, P3_B),
    (17, P17_A), (17, P17_B),
)


def multiply_mod(left: list[int], right: list[int], prime: int) -> list[int]:
    """Multiply ascending coefficient lists in F_prime[X]."""
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] = (out[i + j] + a * b) % prime
    return out


def reduced_coefficients(blocks, prime: int) -> list[int]:
    """Construct the residue polynomial from (root, original-label block) data."""
    flattened = [label for _, labels in blocks for label in labels]
    if len(flattened) != len(LABELS) or set(flattened) != LABELS:
        raise ValueError("blocks must partition the six original root labels")
    if len(flattened) != len(set(flattened)):
        raise ValueError("an original root label occurs in more than one block")

    coefficients = [1]
    for root, labels in blocks:
        weight = sum(MULT[label] for label in labels)
        root %= prime
        # Ascending coefficients of (X-root)^weight.
        factor = [
            comb(weight, j) * pow((-root) % prime, weight - j, prime) % prime
            for j in range(weight + 1)
        ]
        coefficients = multiply_mod(coefficients, factor, prime)
    if len(coefficients) != 21 or coefficients[-1] != 1:
        raise AssertionError("the reduced polynomial must remain monic of degree 20")
    return coefficients


def taylor_coefficients_at(
    coefficients: list[int], root: int, prime: int
) -> list[int]:
    """Return coefficients of f(root+T), using Horner shift (not binomial sums).

    If q(T) is the Taylor-shifted polynomial for the already processed
    high-degree tail, the next Horner step is q(T)(T+root)+c.  The resulting
    coefficient of T^k is exactly H^[k]f(root).
    """
    if not coefficients:
        raise ValueError("a polynomial needs at least one coefficient")
    root %= prime
    shifted = [coefficients[-1] % prime]
    for coefficient in reversed(coefficients[:-1]):
        next_shifted = [0] * (len(shifted) + 1)
        next_shifted[0] = (coefficient + root * shifted[0]) % prime
        for degree in range(1, len(shifted)):
            next_shifted[degree] = (
                shifted[degree - 1] + root * shifted[degree]
            ) % prime
        next_shifted[-1] = shifted[-1] % prime
        shifted = next_shifted
    return shifted


def witness_labels(prime: int, blocks) -> dict[int, set[str]]:
    """Original labels whose residue blocks are roots of each Hasse derivative."""
    coefficients = reduced_coefficients(blocks, prime)
    result: dict[int, set[str]] = {}
    for order in range(1, 20):
        labels: set[str] = set()
        for root, block in blocks:
            shifted = taylor_coefficients_at(coefficients, root, prime)
            if shifted[order] == 0:
                labels.update(block)
        result[order] = labels
    return result


def missing_orders(prime: int, blocks) -> list[int]:
    labels = witness_labels(prime, blocks)
    return [order for order, eligible in labels.items() if not eligible]


def intersections(p3, p17, p5=P5) -> dict[int, set[str]]:
    """Intersect eligible labels across all five residue characteristics."""
    models = (
        (2, P2), (5, p5), (19, P19), (3, p3), (17, p17)
    )
    per_prime = [witness_labels(prime, blocks) for prime, blocks in models]
    return {
        order: set.intersection(*(labels[order] for labels in per_prime))
        for order in range(1, 20)
    }


def check_sieve() -> dict[tuple[str, str], tuple[dict[int, set[str]], list[int]]]:
    """Recompute rejected patterns and the complete 2x2 p=3/p=17 table."""
    if missing_orders(3, P3_REJECTED) != [11]:
        raise AssertionError("the p=3 (11,9) block pattern must fail at order 11")
    # The centroid relation fixes the weight-18 block at residue 16:
    # 1*0 + 1*1 + 18*16 = 289 = 0 (mod 17).
    centroid_sum = sum(
        root * sum(MULT[label] for label in labels)
        for root, labels in P17_REJECTED
    ) % 17
    if centroid_sum != 0:
        raise AssertionError("the p=17 rejected model violates the centroid equation")
    if missing_orders(17, P17_REJECTED) != [18]:
        raise AssertionError("the centroid-compatible p=17 (1,1,18) pattern must fail only at order 18")

    for prime, blocks in ALLOWED_MODELS:
        if missing_orders(prime, blocks):
            raise AssertionError(f"residue model is not Hasse-CA: p={prime}, blocks={blocks}")

    configurations = {
        ("p3=(2,18)", "p17=(3,17)"): (P3_A, P17_A),
        ("p3=(2,18)", "p17=(17,2,1)"): (P3_A, P17_B),
        ("p3=(9,1,10)", "p17=(3,17)"): (P3_B, P17_A),
        ("p3=(9,1,10)", "p17=(17,2,1)"): (P3_B, P17_B),
    }
    result = {}
    for name, (p3, p17) in configurations.items():
        table = intersections(p3, p17)
        missing = [order for order, labels in table.items() if not labels]
        result[name] = (table, missing)

    expected_missing = {
        ("p3=(2,18)", "p17=(3,17)"): [],
        ("p3=(2,18)", "p17=(17,2,1)"): [18],
        ("p3=(9,1,10)", "p17=(3,17)"): [10, 18],
        ("p3=(9,1,10)", "p17=(17,2,1)"): [10, 18],
    }
    observed_missing = {name: data[1] for name, data in result.items()}
    if observed_missing != expected_missing:
        raise AssertionError(f"unexpected p=3/p=17 combination table: {observed_missing}")

    surviving = result[("p3=(2,18)", "p17=(3,17)")][0]
    expected_witnesses = {
        18: {"C"},
        17: {"B", "C"},
        16: {"A", "B", "C"},
        15: {"A", "B", "C", "F"},
    }
    for order, expected in expected_witnesses.items():
        if surviving[order] != expected:
            raise AssertionError(
                f"unexpected witness labels at order {order}: {surviving[order]}"
            )

    p5_swapped = [(0, ["C", "A", "B", "F"]), (1, ["E"]), (4, ["D"])]
    for p3 in (P3_A, P3_B):
        for p17 in (P17_A, P17_B):
            ordinary = intersections(p3, p17, P5)
            swapped = intersections(p3, p17, p5_swapped)
            for order in range(1, 20):
                if ordinary[order] != swapped[order]:
                    raise AssertionError("swapping the equal-multiplicity p=5 roots changed labels")
    return result


def main() -> None:
    result = check_sieve()
    print("Independent Taylor-shift/Horner residue audit")
    for (p3, p17), (_, missing) in result.items():
        print(f"  {p3} with {p17}: missing orders {missing}")
    surviving = result[("p3=(2,18)", "p17=(3,17)")][0]
    print("Surviving witness labels for orders 18,17,16,15:")
    for order in (18, 17, 16, 15):
        print(f"  {order}: {''.join(sorted(surviving[order]))}")
    print("PASS: the independent five-prime label sieve leaves exactly 24 assignments.")


if __name__ == "__main__":
    main()
