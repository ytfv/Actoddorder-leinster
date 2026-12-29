#!/usr/bin/env python3
"""Exact F_19 audit of the S1 residual-polynomial discriminant."""
from __future__ import annotations

from math import gcd

P = 19


def mod_inverse(a: int, p: int = P) -> int:
    a %= p
    if a == 0:
        raise ZeroDivisionError("zero has no inverse")
    return pow(a, -1, p)


def verify_lambda_normalization() -> int:
    """The first-order recurrence data force lambda = 1."""
    from degree20_seven_S1_root_cluster_bridge import (
        hasse_value_divided_by_19,
        reconstruct_coefficients,
    )

    coefficients = reconstruct_coefficients()
    h2 = hasse_value_divided_by_19(coefficients, 2)
    h3 = hasse_value_divided_by_19(coefficients, 3)
    assert h2[0] == 0, h2
    assert h3[0] == 1, h3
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
    converse_z16 = (pow(z_from_c_factor, 16, P) * c16) % P
    assert converse_z16 == 10

    # The repeated root is exactly double: F''(z)=17*16*z^15=6*z^15.
    second_derivative_factor = (17 * 16) % P
    assert second_derivative_factor == 6
    assert second_derivative_factor != 0

    return {
        "lambda": lam,
        "z_to_16": z16,
        "C_to_16": c16,
        "z_as_multiple_of_C": z_from_c_factor,
        "second_derivative_factor": second_derivative_factor,
    }


def poly_trim(coefficients: list[int]) -> list[int]:
    result = [value % P for value in coefficients] or [0]
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def poly_add(a: list[int], b: list[int]) -> list[int]:
    out = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        out[i] = (out[i] + value) % P
    for i, value in enumerate(b):
        out[i] = (out[i] + value) % P
    return poly_trim(out)


def poly_sub(a: list[int], b: list[int]) -> list[int]:
    return poly_add(a, [(-value) % P for value in b])


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return poly_trim(out)


def poly_divmod(a: list[int], b: list[int]) -> tuple[list[int], list[int]]:
    remainder = poly_trim(a)
    divisor = poly_trim(b)
    if divisor == [0]:
        raise ZeroDivisionError("zero polynomial divisor")
    inverse_leading = mod_inverse(divisor[-1])
    quotient = [0] * max(1, len(remainder) - len(divisor) + 1)
    while remainder != [0] and len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        coefficient = remainder[-1] * inverse_leading % P
        quotient[shift] = coefficient
        for i, value in enumerate(divisor):
            remainder[i + shift] = (
                remainder[i + shift] - coefficient * value
            ) % P
        remainder = poly_trim(remainder)
    return poly_trim(quotient), remainder


def poly_mod(a: list[int], modulus: list[int]) -> list[int]:
    return poly_divmod(a, modulus)[1]


def poly_powmod(a: list[int], exponent: int, modulus: list[int]) -> list[int]:
    result = [1]
    base = poly_mod(a, modulus)
    while exponent:
        if exponent & 1:
            result = poly_mod(poly_mul(result, base), modulus)
        exponent //= 2
        if exponent:
            base = poly_mod(poly_mul(base, base), modulus)
    return result


def poly_gcd(a: list[int], b: list[int]) -> list[int]:
    left, right = poly_trim(a), poly_trim(b)
    while right != [0]:
        left, right = right, poly_divmod(left, right)[1]
    if left == [0]:
        return [0]
    inverse_leading = mod_inverse(left[-1])
    return poly_trim([inverse_leading * value for value in left])


def verify_scaled_residual_factorization() -> dict[str, int]:
    """Factor the exceptional residual polynomial after scaling by its double root."""
    # In the repeated-root case C=8*t and t^16=10. With Z=t*W,
    # (Z^17+Z+C)/t = 10*W^17+W+8 over F_19.
    factors = [
        ([9, 1], 1),
        ([18, 1], 2),
        ([13, 3, 1], 1),
        ([17, 14, 1], 1),
        ([12, 0, 13, 7, 1, 1], 1),
        ([4, 18, 7, 2, 13, 1], 1),
    ]
    product = [1]
    for factor, multiplicity in factors:
        for _ in range(multiplicity):
            product = poly_mul(product, factor)
    target = [8, 1] + [0] * 15 + [10]
    scaled_product = poly_trim([10 * value for value in product])
    assert scaled_product == target, (scaled_product, target)

    # Each quadratic has discriminant 14, a nonsquare modulo 19.
    for factor, _multiplicity in factors:
        if len(factor) == 3:
            _constant, linear, leading = factor
            discriminant = (linear * linear - 4 * leading * _constant) % P
            assert discriminant == 14
            assert pow(discriminant, 9, P) == P - 1

    # Frobenius irreducibility criterion for each degree-five factor:
    # gcd(Q, X^19-X)=1 and X^(19^5)=X mod Q.
    x = [0, 1]
    quintics = [factor for factor, _ in factors if len(factor) == 6]
    assert len(quintics) == 2
    for factor in quintics:
        x19 = poly_powmod(x, 19, factor)
        assert poly_gcd(factor, poly_sub(x19, x)) == [1]
        assert poly_powmod(x, 19**5, factor) == x

    return {
        "quadratic_factor_degree": 2,
        "quintic_factor_degree": 5,
        "residual_splitting_degree_multiple": 10,
    }


def verify_residue_degree_obstruction() -> dict[str, int]:
    """A repeated root forces the local residue degree to be divisible by 40."""
    # 10 has exact multiplicative order 18 in F_19^*.
    assert pow(10, 9, P) == P - 1
    assert pow(10, 6, P) == 11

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

    factorization = verify_scaled_residual_factorization()
    return {
        "root_multiplicative_order": root_order,
        "order_of_19_mod_288": 8,
        "nonsquare_euler_power": P - 1,
        **factorization,
        "exceptional_residue_degree_multiple": 40,
    }


def main() -> None:
    discriminant = verify_discriminant_criterion()
    degree = verify_residue_degree_obstruction()
    print("S1 residual discriminant audit: PASS")
    print("repeated-root criterion: C^16 = 15 in characteristic 19")
    print("the exceptional root is exactly double and unique")
    print("the scaled residual polynomial has irreducible factors of degrees 2 and 5")
    print("the exceptional residue field degree is divisible by 40")
    print("checked data:", {**discriminant, **degree})


if __name__ == "__main__":
    main()
