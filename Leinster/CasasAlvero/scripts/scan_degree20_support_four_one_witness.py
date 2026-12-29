#!/usr/bin/env python3
"""Exact degree-20 scan: support size four, one common nonzero witness.

After scaling the common witness to 1, the four Hasse equations determine
the four supported coefficients recursively. The polynomial value f(1)
must then vanish. This script checks all 3060 supports using exact integers.
No assumptions that the recursively determined coefficients are nonzero
are imposed, so the scan also covers a larger parameter set.
"""
from __future__ import annotations

from itertools import combinations
from math import comb

DEGREE = 20
SUPPORT_INDICES = range(2, DEGREE)


def coefficients_for_one_witness(support: tuple[int, ...]) -> dict[int, int]:
    """Solve D^[20-m] f(1)=0 recursively for each m in the support."""
    coefficients = {0: 1}
    for m in support:
        coefficients[m] = -sum(
            comb(DEGREE - j, m - j) * value
            for j, value in coefficients.items()
            if j < m
        )
    return coefficients


def scan() -> tuple[int, int, int, int]:
    support_count = 0
    minimum_value: int | None = None
    maximum_value: int | None = None
    nonpositive_count = 0

    for support in combinations(SUPPORT_INDICES, 4):
        coeffs = coefficients_for_one_witness(support)
        # f(1) = 1 + sum of the reverse-indexed coefficients.
        value = sum(coeffs.values())
        support_count += 1
        minimum_value = value if minimum_value is None else min(minimum_value, value)
        maximum_value = value if maximum_value is None else max(maximum_value, value)
        if value <= 0:
            nonpositive_count += 1
            raise AssertionError(
                f"unexpected nonpositive f(1)={value} for support={support}"
            )

    if support_count != 3060:
        raise AssertionError(f"checked {support_count} supports, expected 3060")
    if minimum_value != 3876:
        raise AssertionError(f"unexpected minimum f(1): {minimum_value}")
    if maximum_value != 288294050521:
        raise AssertionError(f"unexpected maximum f(1): {maximum_value}")
    if nonpositive_count:
        raise AssertionError(f"{nonpositive_count} supports have f(1) <= 0")

    return support_count, minimum_value, maximum_value, nonpositive_count


if __name__ == "__main__":
    count, minimum, maximum, bad = scan()
    print("degree 20, support size 4, exactly one distinct nonzero witness")
    print(f"support quadruples: {count}")
    print(f"minimum f(1): {minimum}")
    print(f"maximum f(1): {maximum}")
    print(f"nonpositive values: {bad}")
    print("PASS: the common witness cannot be a root of f")
