#!/usr/bin/env python3
"""Exact two-interior-witness-word gcd census for Casas--Alvero reductions.

Requires SymPy 1.14.0. All arithmetic is over Z/Q; no floating point is used.
"""

from __future__ import annotations

import argparse
from itertools import product
from math import comb

import sympy as sp

T = sp.Symbol("T")


def _trim(poly: list[int]) -> list[int]:
    """Trim a polynomial stored in increasing coefficient order."""
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def _add_shifted(dst: list[int], src: list[int], shift: int, scale: int) -> None:
    """Add scale * T**shift * src to dst (low-degree-first lists)."""
    needed = len(src) + shift
    if len(dst) < needed:
        dst.extend([0] * (needed - len(dst)))
    for i, coefficient in enumerate(src):
        dst[i + shift] += scale * coefficient


def _poly(coefficients: list[int]) -> sp.Poly:
    """Build a Q[T] polynomial from low-degree-first integer coefficients."""
    return sp.Poly.from_list(list(reversed(_trim(coefficients))), T, domain=sp.QQ)


def build_b(delta: int, word: tuple[int, ...]) -> list[list[int]]:
    r"""Build b_0,...,b_delta from the selected derivative witnesses.

    The first witness is the centroid, normalized to 1, so b_0=1 and
    b_1=-1. For k>=2, word[k-2]=0 selects witness 1 and =1 selects T.
    The recurrence is
        b_k = -sum_{j<k} binom(k,j) b_j w_k**(k-j).
    """
    if delta < 1 or len(word) != delta - 1:
        raise ValueError("word must have length delta - 1")
    b: list[list[int]] = [[1]]
    for k in range(1, delta + 1):
        use_T = k >= 2 and word[k - 2] == 1
        next_coefficient: list[int] = []
        for j in range(k):
            shift = k - j if use_T else 0
            _add_shifted(next_coefficient, b[j], shift, -comb(k, j))
        b.append(_trim(next_coefficient))
    return b


def root_condition_polynomials(
    delta: int, multiplicity: int, b: list[list[int]]
) -> tuple[sp.Poly, sp.Poly]:
    r"""Return Phi(1) and Phi(T), with
        Phi(X) = sum_{j=0}^delta binom(n,j) b_j X**(delta-j),
        n = multiplicity + delta.
    """
    n = multiplicity + delta
    at_one: list[int] = []
    at_T: list[int] = []
    for j in range(delta + 1):
        factor = comb(n, j)
        _add_shifted(at_one, b[j], 0, factor)
        _add_shifted(at_T, b[j], delta - j, factor)
    return _poly(at_one), _poly(at_T)


def verify_witness_word(delta: int, word: tuple[int, ...], b: list[list[int]]) -> None:
    """Check exactly that each recursive normalized derivative vanishes."""
    for k in range(1, delta + 1):
        use_T = k >= 2 and word[k - 2] == 1
        value: list[int] = []
        for j in range(k + 1):
            shift = k - j if use_T else 0
            _add_shifted(value, b[j], shift, comb(k, j))
        if _trim(value) != [0]:
            raise AssertionError(("bad witness recurrence", delta, word, k, value))


def run_census(
    min_delta: int, max_delta: int, min_multiplicity: int, max_multiplicity: int
) -> tuple[int, list[tuple[int, int]]]:
    if min_delta < 2 or max_delta < min_delta:
        raise ValueError("require 2 <= min_delta <= max_delta")
    if min_multiplicity < 2 or max_multiplicity < min_multiplicity:
        raise ValueError("require 2 <= min_multiplicity <= max_multiplicity")

    total = 0
    by_delta: list[tuple[int, int]] = []
    for delta in range(min_delta, max_delta + 1):
        count = 0
        for multiplicity in range(min_multiplicity, max_multiplicity + 1):
            for word in product((0, 1), repeat=delta - 1):
                b = build_b(delta, word)
                verify_witness_word(delta, word, b)
                phi_one, phi_T = root_condition_polynomials(delta, multiplicity, b)
                common = sp.gcd(phi_one, phi_T).monic()
                # A common complex zero is algebraic over Q, so it would
                # force this exact Q[T]-gcd to have positive degree.
                if common.is_zero or common.degree() != 0:
                    raise AssertionError(
                        {
                            "multiplicity": multiplicity,
                            "delta": delta,
                            "word": word,
                            "Phi(1)": phi_one.as_expr(),
                            "Phi(T)": phi_T.as_expr(),
                            "gcd": common.as_expr(),
                        }
                    )
                count += 1
        by_delta.append((delta, count))
        total += count
        print(f"delta={delta}: {count} exact words checked; every gcd is 1")
    print(f"TOTAL: {total} exact (M, delta, word) cases; no common complex parameter")
    return total, by_delta


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-delta", type=int, default=2)
    parser.add_argument("--max-delta", type=int, default=12)
    parser.add_argument("--min-multiplicity", type=int, default=2)
    parser.add_argument("--max-multiplicity", type=int, default=20)
    args = parser.parse_args()
    run_census(
        args.min_delta,
        args.max_delta,
        args.min_multiplicity,
        args.max_multiplicity,
    )


if __name__ == "__main__":
    main()
