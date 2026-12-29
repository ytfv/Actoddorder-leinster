#!/usr/bin/env python3
"""Independent degree-25 Macaulay rank certificate for seven-support B.

This verifies the final five-distinct-residue branch for support
[3,5,6,10,13,16,19].  The six polynomials are reconstructed from the
centroid relation, the two Frobenius moment constraints, and the four
divided differences of L*X^17 + 4*X + q.

If the constant row lies in the span of all degree-25 Macaulay multiples,
the generated ideal is the unit ideal over F_19, so the residue system has
no solution even over the algebraic closure.

Dependencies: numpy and numba.  All arithmetic in the certificate is exact
modulo 19; floating-point arithmetic is never used.
"""
from __future__ import annotations

from collections import defaultdict
from math import comb
from typing import TypeAlias

import numpy as np
from numba import njit, prange

P = 19
EXP: TypeAlias = tuple[int, int, int]
Poly: TypeAlias = dict[EXP, int]
ZERO_EXP: EXP = (0, 0, 0)
ONE: Poly = {ZERO_EXP: 1}


def clean(poly: Poly) -> Poly:
    return {e: c % P for e, c in poly.items() if c % P}


def add(a: Poly, b: Poly, scale: int = 1) -> Poly:
    out = dict(a)
    for e, c in b.items():
        out[e] = (out.get(e, 0) + scale * c) % P
    return clean(out)


def scale(poly: Poly, scalar: int) -> Poly:
    return clean({e: scalar * c for e, c in poly.items()})


def multiply(a: Poly, b: Poly) -> Poly:
    out: defaultdict[EXP, int] = defaultdict(int)
    for e, c in a.items():
        for f, d in b.items():
            out[tuple(e[i] + f[i] for i in range(3))] += c * d
    return clean(dict(out))


def power(poly: Poly, exponent: int) -> Poly:
    result = ONE
    base = poly
    n = exponent
    while n:
        if n & 1:
            result = multiply(result, base)
        base = multiply(base, base)
        n >>= 1
    return result


def dot(coefficients: list[int], vectors: list[Poly]) -> Poly:
    keys = set().union(*(v.keys() for v in vectors))
    return clean({
        e: sum(coefficients[i] * vectors[i].get(e, 0)
               for i in range(len(vectors)))
        for e in keys
    })


def complete_homogeneous(variables: list[Poly], degree: int) -> Poly:
    """Return h_degree(variables), using its generating-function recurrence."""
    hs: list[Poly] = [ONE] + [{} for _ in range(degree)]
    for variable in variables:
        for d in range(1, degree + 1):
            hs[d] = add(hs[d], multiply(variable, hs[d - 1]))
    return hs[degree]


def build_generators() -> list[Poly]:
    z: Poly = {(1, 0, 0): 1}
    w: Poly = {(0, 1, 0): 1}
    v: Poly = {(0, 0, 1): 1}
    # Centroid: 11 + 8z + 5w + v + 13r_5 = 0.
    r5 = scale(add(add(add(scale(ONE, 11), scale(z, 8)),
                           scale(w, 5)), v), -pow(13, -1, P))
    roots = [ONE, z, w, v, r5]
    E = [11, 8, 5, 1, 13]
    F = [9, 15, 4, 5, 12]

    q = dot(F, roots)
    L = add(scale(ONE, -4), scale(q, -1))

    # Multiplying L*r^17 + 4*r + q = 0 by r^2 gives
    # T_i = -(4*r_i^3 + q*r_i^2).
    T = [
        scale(add(scale(power(r, 3), 4), multiply(q, power(r, 2))), -1)
        for r in roots
    ]
    FT = dot(F, T)
    TT = [
        scale(add(scale(power(t, 3), 4), multiply(FT, power(t, 2))), -1)
        for t in T
    ]

    generators = [
        dot(E, T),
        dot(E, TT),
        add(multiply(L, complete_homogeneous([ONE, z], 16)),
            scale(ONE, 4)),
        complete_homogeneous([ONE, z, w], 15),
        complete_homogeneous([ONE, z, w, v], 14),
        complete_homogeneous([ONE, z, w, v, r5], 13),
    ]
    return generators


def monomials_upto(degree: int) -> list[EXP]:
    # Graded lexicographic order, highest total degree first.
    return [
        (i, j, degree_sum - i - j)
        for degree_sum in range(degree, -1, -1)
        for i in range(degree_sum, -1, -1)
        for j in range(degree_sum - i, -1, -1)
    ]


def macaulay_matrix(generators: list[Poly], degree: int) -> np.ndarray:
    monomials = monomials_upto(degree)
    columns = {e: i for i, e in enumerate(monomials)}
    generator_degrees = [max(sum(e) for e in g) for g in generators]
    row_count = sum(comb(degree - d + 3, 3) for d in generator_degrees)
    matrix = np.zeros((row_count, len(monomials)), dtype=np.uint8)

    row = 0
    for generator, generator_degree in zip(generators, generator_degrees):
        multiplier_degree = degree - generator_degree
        for multiplier in monomials_upto(multiplier_degree):
            for exponent, coefficient in generator.items():
                shifted = tuple(exponent[i] + multiplier[i] for i in range(3))
                matrix[row, columns[shifted]] = coefficient
            row += 1

    assert row == row_count
    return matrix


@njit(parallel=True)
def rank_mod_prime(matrix: np.ndarray, mul_table: np.ndarray,
                   sub_table: np.ndarray, inverse_table: np.ndarray) -> int:
    """Exact row rank over F_19; mutates matrix in place."""
    rows, columns = matrix.shape
    rank = 0
    for column in range(columns):
        pivot = -1
        for candidate in range(rank, rows):
            if matrix[candidate, column] != 0:
                pivot = candidate
                break
        if pivot < 0:
            continue

        if pivot != rank:
            for j in range(column, columns):
                tmp = matrix[rank, j]
                matrix[rank, j] = matrix[pivot, j]
                matrix[pivot, j] = tmp

        inverse = inverse_table[matrix[rank, column]]
        for j in range(column, columns):
            matrix[rank, j] = mul_table[inverse, matrix[rank, j]]

        for r in prange(rank + 1, rows):
            factor = matrix[r, column]
            if factor != 0:
                for j in range(column + 1, columns):
                    product = mul_table[factor, matrix[rank, j]]
                    matrix[r, j] = sub_table[matrix[r, j], product]
                matrix[r, column] = 0
        rank += 1
        if rank == rows:
            break
    return rank


def main() -> None:
    generators = build_generators()
    degrees = [max(sum(e) for e in g) for g in generators]
    term_counts = [len(g) for g in generators]
    assert degrees == [3, 9, 17, 15, 14, 13]
    assert term_counts == [18, 213, 52, 136, 680, 527]

    degree = 25
    matrix = macaulay_matrix(generators, degree)
    assert matrix.shape == (4539, 3276)

    # The constant polynomial is the final row in the augmented matrix.
    constant = np.zeros((1, matrix.shape[1]), dtype=np.uint8)
    constant[0, monomials_upto(degree).index(ZERO_EXP)] = 1
    augmented = np.vstack((matrix, constant))

    mul_table = np.fromfunction(
        lambda a, b: (a * b) % P, (P, P), dtype=int
    ).astype(np.uint8)
    sub_table = np.fromfunction(
        lambda a, b: (a - b) % P, (P, P), dtype=int
    ).astype(np.uint8)
    inverse_table = np.array(
        [0] + [pow(a, -1, P) for a in range(1, P)], dtype=np.uint8
    )

    original_rank = rank_mod_prime(matrix.copy(), mul_table,
                                   sub_table, inverse_table)
    augmented_rank = rank_mod_prime(augmented, mul_table,
                                    sub_table, inverse_table)

    print(f"Generator degrees: {degrees}")
    print(f"Generator term counts: {term_counts}")
    print(f"Degree-{degree} Macaulay matrix: {matrix.shape}")
    print(f"Rank without 1: {original_rank}")
    print(f"Rank after appending 1: {augmented_rank}")
    assert original_rank == 3273
    assert augmented_rank == original_rank
    print("PASS: the constant 1 lies in the degree-25 Macaulay row span.")
    print("Therefore the six-generator ideal is the unit ideal over F_19.")


if __name__ == "__main__":
    main()
