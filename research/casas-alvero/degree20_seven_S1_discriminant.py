#!/usr/bin/env python3
"""Exact residue-field audit for the S1 cluster-polynomial discriminant.

The preceding S1 bridge constructs Fbar(Z)=Z^17+lambda*Z+C in
characteristic 19. Its first-order recurrence data actually force lambda=1.
This file checks the resulting repeated-root criterion and the residue-degree
restriction using only the Python standard library.
"""
from __future__ import annotations

from math import gcd

P = 19


def mod_inverse(a: int, p: int = P) -> int:
    a %= p
    if a == 0:
        raise ZeroDivisionError("zero has no inverse")
    return pow(a, -1, p)


def verify_lambda_normalization() -> int:
    """Read the constant terms of h_2/19 and h_3/19 from the bridge checker."""
    from degree20_seven_S1_root_cluster_bridge import (
        hasse_value_divided_by_19,
        reconstruct_coefficients,
    )

    coefficients = reconstruct_coefficients()
    h2 = hasse_value_divided_by_19(coefficients, 2)
    h3 = hasse_value_divided_by_19(coefficients, 3)
    assert h2[0] == 0, h2
    assert h3[0] == 1, h3

    # c_1 = h_3 - h_2 and pi^16 = 19, so lambda = c_1/19 mod pi.
    lam = (h3[0] - h2[0]) % P
    assert lam == 1
    return lam


def verify_discriminant_criterion() -> dict[str, int]:
    """Check F=Z^17+Z+C has a repeated root iff C^16=15 in char 19."""
    lam = verify_lambda_normalization()
    assert lam == 1

    # F'(z)=17*z^16+1=0 gives z^16=10.
    z16 = (-mod_inverse(17)) % P
    assert z16 == 10

    # F(z)=0 then gives C=-11*z=8*z.
    c_factor = (-11) % P
    assert c_factor == 8
    c16 = (pow(c_factor, 16, P) * z16) % P
    assert c16 == 15

    # Conversely, C^16=15 and z=8^(-1)C give z^16=10.
    z_from_c_factor = mod_inverse(c_factor)
    assert z_from_c_factor == 12
    converse_z16 = (
        pow(z_from_c_factor, 16, P) * c16
    ) % P
    assert converse_z16 == 10

    # The repeated root is exactly double: F''(z)=17*16*z^15=6*z^15.
    second_derivative_factor = (17 * 16) % P
    assert second_derivative_factor == 6
    assert second_derivative_factor != 0

    # The repeated root is unique because C=8*z determines z.
    # Consequently all other 15 roots (counted without multiplicity) are simple.
    return {
        "lambda": lam,
        "z_to_16": z16,
        "C_to_16": c16,
        "z_as_multiple_of_C": z_from_c_factor,
        "second_derivative_factor": second_derivative_factor,
    }


def verify_residue_degree_obstruction() -> dict[str, int]:
    """A repeated root forces the residue degree f to be divisible by 8."""
    # 10 has exact multiplicative order 18 in F_19^*.
    assert pow(10, 9, P) == P - 1
    assert pow(10, 6, P) == 11
    assert pow(10, 3, P) == 12

    # If z^16=10 and d=ord(z), then d/gcd(d,16)=18.
    # Among g|16, only g=16 satisfies gcd(18*g,16)=g; hence d=288.
    candidates = [g for g in (1, 2, 4, 8, 16) if gcd(18 * g, 16) == g]
    assert candidates == [16]
    root_order = 18 * candidates[0]
    assert root_order == 288

    # The multiplicative order of 19 modulo 288 is exactly 8.
    residues = [pow(P, k, root_order) for k in range(1, 9)]
    assert residues == [19, 73, 235, 145, 163, 217, 91, 1]
    assert next(k for k, value in enumerate(residues, start=1) if value == 1) == 8

    # 15 is a nonsquare in F_19, so C^16=15 has no solution C in F_19.
    assert pow(15, 9, P) == P - 1

    return {
        "root_multiplicative_order": root_order,
        "order_of_19_mod_288": 8,
        "nonsquare_euler_power": P - 1,
    }


def main() -> None:
    discriminant = verify_discriminant_criterion()
    degree = verify_residue_degree_obstruction()
    print("S1 residual discriminant audit: PASS")
    print("repeated-root criterion: C^16 = 15 in characteristic 19")
    print("the exceptional root is exactly double and unique")
    print("the exceptional residue field degree is divisible by 8")
    print("checked data:", {**discriminant, **degree})


if __name__ == "__main__":
    main()
