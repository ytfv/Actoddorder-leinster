#!/usr/bin/env python3
"""Exact exploratory test of the projective Jacobian in Ghosh's v2 argument.

For a word j=(1,j_2,...,j_n), fix
    alpha_1 = 1, alpha_2 = 0, alpha_k = k-1 (3 <= k <= n).
Let gamma_0=0 and gamma_i=alpha_{j_i}. Construct the Abel--Goncharoff
polynomial by
    F_{n+1}(X)=(n+1)!,
    F_i(X)=integral_{gamma_i}^X F_{i+1}(t) dt.
Put P(X)=X*prod_k(X-alpha_k), and let r be the coefficient vector of
F_0(X)/X - P(X)/X (degree at most n-1).

The determinant computed below is
    det [ r, d r/d alpha_2, ..., d r/d alpha_n ].
If it is nonzero, the projective direction map alpha -> [r(alpha)] has
full differential rank n-1 at this point, hence is dominant.

All arithmetic is exact (Fractions). A nonzero determinant is evidence for
the missing dominance step in the old topological argument; this finite
search is not a proof for arbitrary n and does not prove Casas--Alvero.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
from math import factorial
from time import perf_counter


def determinant(matrix: list[list[Fraction]]) -> Fraction:
    """Exact determinant by Gaussian elimination."""
    a = [list(map(Fraction, row)) for row in matrix]
    n = len(a)
    det = Fraction(1)
    for k in range(n):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            det = -det
        p = a[k][k]
        det *= p
        for i in range(k + 1, n):
            if a[i][k]:
                factor = a[i][k] / p
                for j in range(k + 1, n):
                    a[i][j] -= factor * a[k][j]
                a[i][k] = Fraction(0)
    return det


def projective_jacobian_determinant(n: int, word: tuple[int, ...]) -> Fraction:
    """Compute det[r, dr/dalpha_2, ..., dr/dalpha_n] exactly."""
    if len(word) != n or word[0] != 1 or any(not 1 <= j <= n for j in word):
        raise ValueError("word must be (1, j_2, ..., j_n) with every j_i in [1,n]")

    m = n - 1
    alpha = [None, Fraction(1), Fraction(0)]
    alpha.extend(Fraction(k - 1) for k in range(3, n + 1))

    def d_alpha(k: int) -> list[Fraction]:
        grad = [Fraction(0)] * m
        if k >= 2:
            grad[k - 2] = Fraction(1)
        return grad

    # Coefficients, low degree first, of the iterated-integral polynomial F_0.
    f_coeff = [Fraction(factorial(n + 1))]
    f_grad = [[Fraction(0)] * m]
    for i in range(n, -1, -1):
        if i == 0:
            gamma, dgamma = Fraction(0), [Fraction(0)] * m
        else:
            gamma = alpha[word[i - 1]]
            dgamma = d_alpha(word[i - 1])

        new_coeff = [Fraction(0)] * (len(f_coeff) + 1)
        new_grad = [[Fraction(0)] * m for _ in new_coeff]
        for k, c in enumerate(f_coeff):
            new_coeff[k + 1] = c / (k + 1)
            new_grad[k + 1] = [v / (k + 1) for v in f_grad[k]]
            new_coeff[0] -= c * gamma ** (k + 1) / (k + 1)
            for j in range(m):
                new_grad[0][j] -= (
                    f_grad[k][j] * gamma ** (k + 1) / (k + 1)
                    + c * gamma**k * dgamma[j]
                )
        f_coeff, f_grad = new_coeff, new_grad

    # Coefficients and gradients of P(X)/X = prod_k (X-alpha_k).
    p_coeff = [Fraction(1)]
    p_grad = [[Fraction(0)] * m]
    for k in range(1, n + 1):
        a, da = alpha[k], d_alpha(k)
        new_coeff = [Fraction(0)] * (len(p_coeff) + 1)
        new_grad = [[Fraction(0)] * m for _ in new_coeff]
        for j, c in enumerate(p_coeff):
            new_coeff[j] -= a * c
            new_coeff[j + 1] += c
            for r in range(m):
                new_grad[j][r] += -da[r] * c - a * p_grad[j][r]
                new_grad[j + 1][r] += p_grad[j][r]
        p_coeff, p_grad = new_coeff, new_grad

    # r_i is the coefficient of X^i in F_0(X)/X - P(X)/X.
    matrix = []
    for i in range(n):
        matrix.append(
            [f_coeff[i + 1] - p_coeff[i]]
            + [f_grad[i + 1][j] - p_grad[i][j] for j in range(m)]
        )
    return determinant(matrix)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("degree", type=int, help="degree parameter n (n >= 2)")
    parser.add_argument("--limit", type=int, default=None,
                        help="test only the first this many words (lexicographic order)")
    args = parser.parse_args()
    n = args.degree
    if n < 2:
        parser.error("degree must be at least 2")

    start = perf_counter()
    tested = zeros = positive = negative = 0
    min_abs: Fraction | None = None
    zero_words: list[tuple[int, ...]] = []

    for tail in product(range(1, n + 1), repeat=n - 1):
        word = (1,) + tail
        det = projective_jacobian_determinant(n, word)
        tested += 1
        if det == 0:
            zeros += 1
            zero_words.append(word)
        else:
            positive += det > 0
            negative += det < 0
            a = abs(det)
            if min_abs is None or a < min_abs:
                min_abs = a
        if args.limit is not None and tested >= args.limit:
            break

    print(f"degree parameter n={n}")
    print(f"tested words: {tested}")
    print(f"zero determinants: {zeros}")
    print(f"positive / negative: {positive} / {negative}")
    print(f"minimum nonzero absolute determinant: {min_abs}")
    print(f"zero words: {zero_words}")
    print(f"elapsed seconds: {perf_counter() - start:.3f}")


if __name__ == "__main__":
    main()
