#!/usr/bin/env python3
"""Exact rational audit of the scale error in archimedean_witness_variance.md.

The polynomial has a maximum-multiplicity root at 0, has centroid 0,
and has a common root 1 with its tenth Hasse derivative. It is not claimed
to satisfy the full Casas--Alvero zero-cover.
"""
from fractions import Fraction as F


def main():
    n, M, delta = 13, 10, 3
    diameter_sq = F(111)
    centroid = F(0)
    witness = F(1)

    # Roots: 0 (multiplicity 10), 1, u, v with u+v=-1 and uv=-55/2.
    root_variance = F(1) + F(1) - 2 * F(-55, 2)
    assert root_variance == 57
    assert centroid == 0

    # f^[10] = 286 X^3 - (627/2) X + 55/2
    #        = (1/2)(X-1)(572 X^2 + 572 X - 55).
    h10_at_one = F(286) - F(627, 2) + F(55, 2)
    assert h10_at_one == 0

    # The three roots of f^[10] sum to 0. Their squared-modulus sum:
    # 1^2 + (r2+r3)^2 - 2*r2*r3, with r2+r3=-1, r2*r3=-55/572.
    derivative_variance = F(1) + F(1) - 2 * F(-55, 572)
    assert derivative_variance == F(57, 26)

    # The derivative-variance contraction is attained:
    contraction_rhs = F(delta * (delta - 1), n * (n - 1)) * root_variance
    assert contraction_rhs == derivative_variance

    # The bound currently printed as equation (5) in the variance note.
    published_rhs_sq = (
        F(delta, n) ** 2
        * F(delta - 1, n - 1)
        * (1 - F(delta + 1, 2 * n))
        * diameter_sq
    )
    actual_distance_sq = (witness - centroid) ** 2
    assert published_rhs_sq == F(3663, 4394)
    assert actual_distance_sq == 1
    assert actual_distance_sq > published_rhs_sq

    # Correct direct substitution has an extra factor n under the square root.
    direct_corrected_rhs_sq = n * published_rhs_sq
    assert direct_corrected_rhs_sq == F(3663, 338)

    # The zero-sum Cauchy refinement (equation (2) of the audit).
    cauchy_refined_rhs_sq = (
        published_rhs_sq * n * F(delta - 1, delta)
    )
    assert cauchy_refined_rhs_sq == F(1221, 169)
    assert actual_distance_sq <= cauchy_refined_rhs_sq

    print("centroid =", centroid)
    print("root diameter squared =", diameter_sq)
    print("V(f) =", root_variance)
    print("V(f^[10]) =", derivative_variance)
    print("published witness-distance RHS squared =", published_rhs_sq)
    print("actual witness-distance squared =", actual_distance_sq)
    print("corrected direct RHS squared =", direct_corrected_rhs_sq)
    print("Cauchy-refined RHS squared =", cauchy_refined_rhs_sq)
    print("PASS: exact scale-error and corrected-bound audit")


if __name__ == "__main__":
    main()
