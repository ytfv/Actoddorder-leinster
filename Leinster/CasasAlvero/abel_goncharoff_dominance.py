#!/usr/bin/env python3
"""Exact Abel--Goncharoff projective-Jacobian experiment.

For a normalized word j=(1,j_2,...,j_n), this computes

    Delta_j = det[r, d r/d alpha_2, ..., d r/d alpha_n]

at alpha_1=1, alpha_2=0, alpha_k=k-1 (k>=3). All arithmetic is integer
arithmetic. The iterated-integral recurrence has exact divisions, which are
asserted, and the determinant is evaluated by Bareiss elimination.

This is a finite-degree experiment, not a proof of the all-n nonvanishing
conjecture. See GHOSH_V2_PROJECTIVE_DOMINANCE.md for the mathematical scope.
"""

from __future__ import annotations

import argparse
import itertools
import math
from typing import Iterable, Sequence


def bareiss_det(matrix: Sequence[Sequence[int]]) -> int:
    """Exact determinant by fraction-free Bareiss elimination."""
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    if n == 0:
        return 1
    if any(len(row) != n for row in a):
        raise ValueError("matrix must be square")
    if n == 1:
        return a[0][0]

    sign = 1
    previous_pivot = 1
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k] != 0), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign

        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                quotient, remainder = divmod(numerator, previous_pivot)
                assert remainder == 0, "Bareiss division must be exact"
                a[i][j] = quotient
            a[i][k] = 0
        previous_pivot = pivot

    return sign * a[n - 1][n - 1]


def projective_jacobian_determinant(n: int, word: Sequence[int]) -> int:
    """Compute Delta_word at alpha=(1,0,2,...,n-1), exactly."""
    if n < 2 or len(word) != n or word[0] != 1:
        raise ValueError("expected n>=2 and a length-n word beginning with 1")
    if any(label < 1 or label > n for label in word):
        raise ValueError("word labels must lie in {1,...,n}")

    m = n - 1
    alpha = [None, 1, 0] + [k - 1 for k in range(3, n + 1)]

    f_coeff = [math.factorial(n + 1)]
    f_grad = [[0] * m]
    for i in range(n, -1, -1):
        gamma = 0 if i == 0 else alpha[word[i - 1]]
        dgamma = [0] * m
        if i > 0 and word[i - 1] >= 2:
            dgamma[word[i - 1] - 2] = 1

        new_coeff = [0] * (len(f_coeff) + 1)
        new_grad = [[0] * m for _ in range(len(f_coeff) + 1)]
        for k, coefficient in enumerate(f_coeff):
            denominator = k + 1
            assert coefficient % denominator == 0
            new_coeff[k + 1] = coefficient // denominator

            constant_numerator = coefficient * gamma ** (k + 1)
            assert constant_numerator % denominator == 0
            new_coeff[0] -= constant_numerator // denominator

            for j in range(m):
                derivative_coefficient = f_grad[k][j]
                assert derivative_coefficient % denominator == 0
                new_grad[k + 1][j] = derivative_coefficient // denominator

                derivative_constant_numerator = (
                    derivative_coefficient * gamma ** (k + 1)
                )
                assert derivative_constant_numerator % denominator == 0
                new_grad[0][j] -= (
                    derivative_constant_numerator // denominator
                    + coefficient * gamma**k * dgamma[j]
                )

        f_coeff, f_grad = new_coeff, new_grad

    p_coeff = [1]
    p_grad = [[0] * m]
    for k in range(1, n + 1):
        a = alpha[k]
        da = [0] * m
        if k >= 2:
            da[k - 2] = 1

        new_coeff = [0] * (len(p_coeff) + 1)
        new_grad = [[0] * m for _ in range(len(p_coeff) + 1)]
        for j, coefficient in enumerate(p_coeff):
            new_coeff[j] -= a * coefficient
            new_coeff[j + 1] += coefficient
            for r in range(m):
                new_grad[j][r] += -da[r] * coefficient - a * p_grad[j][r]
                new_grad[j + 1][r] += p_grad[j][r]
        p_coeff, p_grad = new_coeff, new_grad

    matrix = []
    for degree in range(n):
        row = [f_coeff[degree + 1] - p_coeff[degree]]
        row.extend(
            f_grad[degree + 1][j] - p_grad[degree][j]
            for j in range(m)
        )
        matrix.append(row)
    return bareiss_det(matrix)


def conjectured_lower_bound(n: int) -> int:
    """C_n=(n-1)! * product_{k=1}^{n-3} k!."""
    result = math.factorial(n - 1)
    for k in range(1, n - 2):
        result *= math.factorial(k)
    return result


def decode_word_code(n: int, code: int) -> tuple[int, ...]:
    """Decode the base-n code used by the modular certificate program."""
    if code < 0 or code >= n ** (n - 1):
        raise ValueError("word code is outside the degree-n range")
    word = [1]
    for _ in range(n - 1):
        word.append(code % n + 1)
        code //= n
    return tuple(word)


def enumerate_words(n: int, limit: int | None = None) -> Iterable[tuple[int, ...]]:
    total = n ** (n - 1)
    count = total if limit is None else min(limit, total)
    for tail in itertools.islice(
        itertools.product(range(1, n + 1), repeat=n - 1), count
    ):
        yield (1,) + tail


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int, help="degree / word length")
    parser.add_argument("--limit", type=int, default=None,
                        help="test only the first LIMIT words (default: exhaustive)")
    parser.add_argument("--codes", type=int, nargs="*", default=None,
                        help="evaluate these base-n word codes exactly, instead of enumerating")
    args = parser.parse_args()
    n = args.n
    if n < 2:
        parser.error("n must be at least 2")
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")

    if args.codes is not None:
        for code in args.codes:
            word = decode_word_code(n, code)
            determinant = projective_jacobian_determinant(n, word)
            print(f"code={code} word={''.join(map(str, word))} Delta={determinant}")
        return

    total = n ** (n - 1)
    tested = zeros = positive = negative = 0
    min_abs: int | None = None
    min_words: list[tuple[int, ...]] = []
    for word in enumerate_words(n, args.limit):
        determinant = projective_jacobian_determinant(n, word)
        tested += 1
        if determinant == 0:
            zeros += 1
        elif determinant > 0:
            positive += 1
        else:
            negative += 1
        magnitude = abs(determinant)
        if min_abs is None or magnitude < min_abs:
            min_abs = magnitude
            min_words = [word]
        elif magnitude == min_abs:
            min_words.append(word)

    bound = conjectured_lower_bound(n)
    exhaustive = tested == total
    print(f"n={n} tested={tested} total={total} exhaustive={exhaustive}")
    print(f"zeros={zeros} positive={positive} negative={negative}")
    print(f"min_abs={min_abs} conjectured_bound={bound} matches={min_abs == bound}")
    print("minimizing_words=" + ", ".join("(" + ",".join(map(str, w)) + ")" for w in min_words))


if __name__ == "__main__":
    main()
