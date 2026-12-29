#!/usr/bin/env python3
"""Exact rational screen for the local grid fibres in Ghosh's Hypothesis L.

For a fixed (n, j, u), this constructs the specialised Q_{i,u,c} equations.
It computes a Groebner basis over QQ and tests whether the *whole affine
fibre* is zero-dimensional. A zero-dimensional result is a valid certificate
that the origin is isolated. A positive-dimensional result is deliberately
reported as inconclusive: its positive-dimensional components may all lie
away from the origin, so a local standard-basis calculation is then needed.

The script is intentionally a conservative first-stage filter, not a
substitute for local dimension at the origin.
"""

from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass
from fractions import Fraction
from typing import Sequence

import sympy as sp


@dataclass(frozen=True)
class FibreResult:
    degree: int
    word: tuple[int, ...]
    coefficients: tuple[Fraction, ...]
    global_zero_dimensional: bool
    groebner_basis_size: int

    @property
    def status(self) -> str:
        return "origin_isolated" if self.global_zero_dimensional else "local_analysis_required"


def restricted_growth_words(degree: int) -> list[tuple[int, ...]]:
    """Represent all words up to relabelling, with j_1=1 and unused u=n.

    A word of length n-1 chooses selected labels from {1,...,n-1}; the unused
    label is n. Permuting labels 2,...,n-1 acts by permuting the free
    coordinates, so restricted-growth strings give one representative of
    every orbit. The number of representatives is Bell(n-1).
    """
    if degree < 3:
        raise ValueError("degree must be at least 3")
    words: list[tuple[int, ...]] = []

    def extend(prefix: list[int], largest: int) -> None:
        if len(prefix) == degree - 2:
            words.append((1, *prefix))
            return
        for label in range(1, largest + 2):
            extend(prefix + [label], max(largest, label))

    extend([], 1)
    return words


def coefficient_grid(degree: int) -> list[tuple[Fraction, ...]]:
    """Return G_n = product_{i=2}^{n-1} {(n+1-i)/r : 1<=r<i}."""
    if degree < 3:
        raise ValueError("degree must be at least 3")
    coordinates = [
        [Fraction(degree + 1 - i, r) for r in range(1, i)]
        for i in range(2, degree)
    ]
    return list(itertools.product(*coordinates))


def _elementary_symmetric(values: Sequence[sp.Expr], degree: int) -> sp.Expr:
    """Compute e_degree(values) by the standard coefficient recurrence."""
    if degree < 0 or degree > len(values):
        return sp.Integer(0)
    coeffs = [sp.Integer(1)] + [sp.Integer(0)] * degree
    for value in values:
        for k in range(degree, 0, -1):
            coeffs[k] = sp.expand(coeffs[k] + value * coeffs[k - 1])
    return sp.expand(coeffs[degree])


def q_system(
    degree: int,
    word: Sequence[int],
    coefficients: Sequence[Fraction],
) -> tuple[tuple[sp.Symbol, ...], tuple[sp.Expr, ...]]:
    """Construct the specialised Q_{i,u,c}(y) over exact rationals."""
    if len(word) != degree - 1 or word[0] != 1:
        raise ValueError("word must have length n-1 and begin with 1")
    if any(label < 1 or label >= degree for label in word):
        raise ValueError("the unused label is n; selected labels must be < n")
    if len(coefficients) != degree - 2:
        raise ValueError("coefficient vector must have length n-2")

    q = degree - 2
    ys = sp.symbols(f"y1:{q + 1}")
    # Labels 1 and n are fixed at zero; labels 2,...,n-1 are y1,...,yq.
    z = (sp.Integer(0), *ys, sp.Integer(0))
    equations: list[sp.Expr] = []
    for i in range(2, degree):
        alpha = z[word[i - 1] - 1]
        translated = tuple(value - alpha for value in z)
        fi = _elementary_symmetric(translated, degree - i)
        gi = _elementary_symmetric(translated, degree + 1 - i)
        ci = sp.Rational(coefficients[i - 2].numerator,
                         coefficients[i - 2].denominator)
        equations.append(sp.expand((1 - ci * alpha) * fi + ci * gi))
    return tuple(ys), tuple(equations)


def inspect_fibre(
    degree: int,
    word: Sequence[int],
    coefficients: Sequence[Fraction],
) -> FibreResult:
    ys, equations = q_system(degree, word, coefficients)
    basis = sp.groebner(equations, *ys, order="grevlex", domain=sp.QQ)
    return FibreResult(
        degree=degree,
        word=tuple(word),
        coefficients=tuple(coefficients),
        global_zero_dimensional=bool(basis.is_zero_dimensional),
        groebner_basis_size=len(basis.polys),
    )


def run_degree(degree: int) -> dict[str, object]:
    words = restricted_growth_words(degree)
    grid = coefficient_grid(degree)
    one = tuple(Fraction(1) for _ in range(degree - 2))
    premise_results = [inspect_fibre(degree, word, one) for word in words]
    grid_results = [
        inspect_fibre(degree, word, point)
        for word in words
        for point in grid
    ]
    return {
        "degree": degree,
        "symmetry_representatives": len(words),
        "grid_size": len(grid),
        "premise_c1_zero_dimensional": sum(r.global_zero_dimensional for r in premise_results),
        "premise_c1_total": len(premise_results),
        "grid_zero_dimensional": sum(r.global_zero_dimensional for r in grid_results),
        "grid_total": len(grid_results),
        "grid_inconclusive": [
            {
                "word": list(r.word),
                "coefficients": [str(x) for x in r.coefficients],
                "basis_size": r.groebner_basis_size,
            }
            for r in grid_results
            if not r.global_zero_dimensional
        ],
        "interpretation": (
            "Every listed fibre is globally zero-dimensional, hence the origin is isolated."
            if all(r.global_zero_dimensional for r in premise_results + grid_results)
            else "Positive-dimensional global fibres are inconclusive; local analysis at the origin is required."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("degree", type=int, choices=(5,), help="degree to scan (currently 5 only)")
    args = parser.parse_args()
    print(json.dumps(run_degree(args.degree), indent=2))


if __name__ == "__main__":
    main()
