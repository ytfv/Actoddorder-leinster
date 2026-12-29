#!/usr/bin/env python3
"""Run the exact local-fibre screen only on Ghosh's first-change grid slices.

The reduction is from Theorem 7.1 and Corollary 7.2 of Ghosh's v3 preprint.
This script combines that exact combinatorial reduction with the existing
SymPy/QQ global zero-dimensionality filter. Positive-dimensional global
fibres remain inconclusive; they are not treated as local obstructions.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction

from grid_reduction import distinguished_centres, restricted_growth_words
from local_grid_fibres import inspect_fibre


def run_reduced_degree(degree: int) -> dict[str, object]:
    """Check the premise fibres and only the reduced grid centres."""
    words = list(restricted_growth_words(degree))
    one = tuple(Fraction(1) for _ in range(degree - 2))

    premise_results = [
        inspect_fibre(degree, word, one)
        for word in words
    ]

    reduced_results = []
    expected_centres = 0
    for word in words:
        centres = list(distinguished_centres(degree, word))
        expected_centres += len(centres)
        for _nu, _indices, coefficients in centres:
            reduced_results.append(
                inspect_fibre(degree, word, coefficients)
            )

    inconclusive = [
        {
            "word": list(result.word),
            "coefficients": [str(value) for value in result.coefficients],
            "basis_size": result.groebner_basis_size,
        }
        for result in reduced_results
        if not result.global_zero_dimensional
    ]

    return {
        "degree": degree,
        "symmetry_representatives": len(words),
        "premise_c1_zero_dimensional": sum(
            result.global_zero_dimensional for result in premise_results
        ),
        "premise_c1_total": len(premise_results),
        "reduced_grid_zero_dimensional": sum(
            result.global_zero_dimensional for result in reduced_results
        ),
        "reduced_grid_total": len(reduced_results),
        "reduced_grid_inconclusive": inconclusive,
        "interpretation": (
            "All premise fibres and all first-change grid fibres are globally "
            "zero-dimensional; hence the origin is isolated in every tested "
            "fibre."
            if all(
                result.global_zero_dimensional
                for result in premise_results + reduced_results
            )
            else
            "At least one global fibre is positive-dimensional. This is "
            "inconclusive for local isolation and requires a local calculation."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "degree", type=int, choices=(5,),
        help="degree to scan (currently the degree-five regression case)",
    )
    args = parser.parse_args()
    print(json.dumps(run_reduced_degree(args.degree), indent=2))


if __name__ == "__main__":
    main()
