"""Exact enumeration of Ghosh's reduced coefficient grid for Casas--Alvero.

For a normalized word j=(j_1,...,j_{n-1}) with j_1=1 and unused
label n, Corollary 7.2 of Ghosh (arXiv:2501.09272v3) says that the
uniform-isolation test may be restricted to the disjoint sets F_nu with
nu-1 in B_j. This module enumerates those centres exactly.

Grid indices are zero-based, in component order i=2,...,n-1. The
coefficient in component i at index k is (n+1-i)/(k+1).
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import factorial
from typing import Iterator, Sequence


def _validate_word(n: int, word: Sequence[int]) -> tuple[int, ...]:
    if n < 4:
        raise ValueError("degree must be at least 4")
    w = tuple(word)
    if len(w) != n - 1:
        raise ValueError("word must have length n-1")
    if w[0] != 1:
        raise ValueError("normalisation requires j_1=1")
    if any(label < 1 or label >= n for label in w):
        raise ValueError("word labels must lie in 1,...,n-1; label n is unused")
    return w


def restricted_growth_words(n: int) -> Iterator[tuple[int, ...]]:
    """Canonical normalized words, one per set-partition pattern.

    The first label is 1 and each new label is introduced in increasing
    order. This enumerates set partitions of n-1 positions.
    """
    if n < 4:
        raise ValueError("degree must be at least 4")

    def extend(prefix: list[int], largest: int) -> Iterator[tuple[int, ...]]:
        if len(prefix) == n - 1:
            yield tuple(prefix)
            return
        for label in range(1, min(largest + 1, n - 1) + 1):
            prefix.append(label)
            yield from extend(prefix, max(largest, label))
            prefix.pop()

    yield from extend([1], 1)


def first_change_positions(n: int, word: Sequence[int]) -> tuple[int, ...]:
    """Return B_j={h: j_(n-h-1) is absent from j_(n-h),...,j_(n-1)}."""
    w = _validate_word(n, word)
    q = n - 2
    return tuple(
        h
        for h in range(1, q)
        if w[n - h - 2] not in w[n - h - 1 : n - 1]
    )


def distinguished_grid_indices(
    n: int, word: Sequence[int]
) -> Iterator[tuple[int, tuple[int, ...]]]:
    """Yield (nu, zero-based grid-index tuple) for every centre in F_nu.

    The coordinate i=n-h is fixed to the choice r=nu-h whenever
    1 <= h < nu. All other grid coordinates retain all their choices.
    """
    w = _validate_word(n, word)
    q = n - 2
    changes = set(first_change_positions(n, w))

    for nu in range(2, q + 1):
        if nu - 1 not in changes:
            continue

        coordinate_choices: list[tuple[int, ...]] = []
        for i in range(2, n):
            h = n - i
            if 1 <= h < nu:
                r = nu - h
                if not 1 <= r <= i - 1:
                    raise AssertionError("distinguished grid choice is out of range")
                coordinate_choices.append((r - 1,))
            else:
                coordinate_choices.append(tuple(range(i - 1)))

        for indices in product(*coordinate_choices):
            yield nu, tuple(indices)


def grid_coefficients(n: int, indices: Sequence[int]) -> tuple[Fraction, ...]:
    """Convert a zero-based grid-index tuple to its exact rational point."""
    if n < 4:
        raise ValueError("degree must be at least 4")
    idx = tuple(indices)
    if len(idx) != n - 2:
        raise ValueError("grid-index must have n-2 entries")

    values = []
    for i, k in zip(range(2, n), idx):
        if not 0 <= k < i - 1:
            raise ValueError(f"grid index out of range for component i={i}")
        values.append(Fraction(n + 1 - i, k + 1))
    return tuple(values)


def distinguished_centres(
    n: int, word: Sequence[int]
) -> Iterator[tuple[int, tuple[int, ...], tuple[Fraction, ...]]]:
    """Yield (nu, indices, exact coefficient point) for the reduced grid."""
    for nu, indices in distinguished_grid_indices(n, word):
        yield nu, indices, grid_coefficients(n, indices)


def predicted_centre_count(n: int, word: Sequence[int]) -> int:
    """Return sum_{nu-1 in B_j} (q-nu+1)! from Corollary 7.2."""
    changes = set(first_change_positions(n, word))
    return sum(
        factorial((n - 2) - nu + 1)
        for nu in range(2, n - 1)
        if nu - 1 in changes
    )
