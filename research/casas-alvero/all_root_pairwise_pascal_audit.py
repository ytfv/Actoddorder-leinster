#!/usr/bin/env python3
"""Exact regression for all_root_pairwise_pascal_obstruction.md.

For every degree n <= max_degree, this enumerates all multiplicity parameters
(M,u) and all disjoint assignments K_b,K_R of the high derivative indices.
K_a is their complement. Whenever the contradiction hypothesis could have
enough root-multiplicity rows (d + |K_R| + 1 <= M), it constructs the
corresponding Pascal minor and verifies its determinant is a positive integer.

Only Python's standard library is used. Bareiss elimination keeps every
intermediate calculation integral. This finite audit checks the indexing;
the Lindstrom--Gessel--Viennot argument in the companion note proves the
Pascal-minor lemma for every size.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb
from typing import Sequence


def determinant_bareiss(matrix: Sequence[Sequence[int]]) -> int:
    """Exact determinant by fraction-free Bareiss elimination.

    The audited matrices are strictly totally positive, so all leading
    principal pivots are nonzero and no row pivoting is needed.
    """
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("Bareiss determinant requires a square matrix")
    if n == 0:
        return 1

    previous = 1
    sign = 1
    for k in range(n - 1):
        pivot = a[k][k]
        if pivot == 0:
            raise ArithmeticError("unexpected zero pivot in a positive Pascal minor")
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                quotient, remainder = divmod(numerator, previous)
                if remainder:
                    raise ArithmeticError("Bareiss division was not exact")
                a[i][j] = quotient
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot

    return sign * a[-1][-1]


def enumerate_pascal_shapes(max_degree: int = 12) -> tuple[int, int, tuple]:
    """Return number checked, minimum determinant, and its first witness shape."""
    checked = 0
    minimum: int | None = None
    minimum_shape: tuple | None = None

    for n in range(2, max_degree + 1):
        for maximum in range(1, n):
            deficiency = n - maximum
            for first_multiplicity in range(1, maximum + 1):
                d = maximum - first_multiplicity

                # The two masks select K_b and K_R. They must be disjoint;
                # K_a is the complement in {1,...,deficiency}.
                for mask_b in range(1 << deficiency):
                    for mask_rest in range(1 << deficiency):
                        if mask_b & mask_rest:
                            continue

                        k_b = [
                            k for k in range(1, deficiency + 1)
                            if mask_b & (1 << (k - 1))
                        ]
                        k_rest = [
                            k for k in range(1, deficiency + 1)
                            if mask_rest & (1 << (k - 1))
                        ]
                        s = len(k_rest)

                        # Failure of the theorem would require
                        # v >= d+s+1 while v <= maximum.
                        if d + s + 1 > maximum:
                            continue

                        q_b = sorted(n - k for k in k_b)
                        q_rest = sorted(n - k for k in k_rest)
                        q_all = sorted(q_b + q_rest)

                        rows = list(range(d + s + 1)) + q_b
                        columns = (
                            list(range(first_multiplicity, maximum))
                            + q_all
                            + [n]
                        )

                        if len(rows) != len(columns):
                            raise AssertionError(
                                ("non-square minor", n, maximum,
                                 first_multiplicity, k_b, k_rest)
                            )
                        if rows != sorted(set(rows)):
                            raise AssertionError(("rows not strictly increasing", rows))
                        if columns != sorted(set(columns)):
                            raise AssertionError(("columns not strictly increasing", columns))
                        if any(row > col for row, col in zip(rows, columns)):
                            raise AssertionError(
                                ("Pascal index condition failed", rows, columns)
                            )

                        matrix = [
                            [comb(col, row) if row <= col else 0
                             for col in columns]
                            for row in rows
                        ]
                        determinant = determinant_bareiss(matrix)
                        if determinant <= 0:
                            raise AssertionError(
                                ("nonpositive determinant", n, maximum,
                                 first_multiplicity, k_b, k_rest,
                                 rows, columns, determinant)
                            )

                        checked += 1
                        if minimum is None or determinant < minimum:
                            minimum = determinant
                            minimum_shape = (
                                n, maximum, first_multiplicity,
                                tuple(k_b), tuple(k_rest),
                                tuple(rows), tuple(columns),
                            )

    return checked, (minimum if minimum is not None else 1), minimum_shape


def verify_centroid_combinatorial_model() -> dict[str, object]:
    """Verify the exact rational model showing pairwise inequalities are feasible."""
    multiplicities = (4, 4, 3, 3, 2)
    roots = (
        Fraction(-1), Fraction(1), Fraction(0),
        Fraction(-2, 5), Fraction(3, 5),
    )
    witness_counts = (0, 0, 5, 3, 4)

    degree = sum(multiplicities)
    maximum = max(multiplicities)
    deficiency = degree - maximum
    weighted_centroid = sum(
        m * root for m, root in zip(multiplicities, roots)
    )
    augmented = tuple(
        m + k for m, k in zip(multiplicities, witness_counts)
    )

    assert degree == 16
    assert deficiency == 12
    assert weighted_centroid == 0
    assert sum(witness_counts) == deficiency
    assert min(roots) < 0 < max(roots)
    assert all(
        -1 < root < 1
        for root in (roots[2], roots[3], roots[4])
    )
    assert all(
        augmented[i] + augmented[j] <= degree
        for i in range(len(augmented))
        for j in range(i + 1, len(augmented))
    )
    # The unique order-(n-1) derivative witness is the centroid: assign k=1
    # to the multiplicity-3 root at zero.
    assert witness_counts[2] >= 1

    return {
        "degree": degree,
        "multiplicities": multiplicities,
        "roots": tuple(str(root) for root in roots),
        "witness_counts": witness_counts,
        "m_i_plus_k_i": augmented,
        "weighted_centroid": str(weighted_centroid),
        "maximum_pair_sum": max(
            augmented[i] + augmented[j]
            for i in range(len(augmented))
            for j in range(i + 1, len(augmented))
        ),
        "warning": "combinatorial model only; not a Casas-Alvero polynomial",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-degree",
        type=int,
        default=12,
        help="audit all minor shapes through this degree (default: 12)",
    )
    args = parser.parse_args()
    if args.max_degree < 2:
        parser.error("--max-degree must be at least 2")

    count, minimum, shape = enumerate_pascal_shapes(args.max_degree)
    model = verify_centroid_combinatorial_model()
    print(f"positive Pascal minors checked: {count}")
    print(f"minimum determinant: {minimum}")
    print(f"first minimum-determinant shape: {shape}")
    print(f"centroid combinatorial model: {model}")


if __name__ == "__main__":
    main()
