#!/usr/bin/env python3
"""Exact GF(19^20) audit of the degree-20 six-support case C with d=0,e!=0.

Under the case-C initial-form equations in degree20_m6_lifting_checkpoint.md,
normalize e=1 and set d=0. The nonzero scaled witness residues a,b,c must
then be roots of R(z)=6*z^17+5*z^2+8, while the first-order centroid equation
is 4*a+17*b+18*c=0. This script exhausts those assignments in GF(19^20).

The conclusion is conditional on the stated Newton-polygon/initial-form
reduction. The finite-field calculation itself is exact and uses only the
Python standard library.
"""

from __future__ import annotations

from itertools import product
import random

P = 19
DEGREE = 20
FIELD_SIZE = P**DEGREE
# Ascending coefficients of the irreducible polynomial
# X^20 + 14X^19 + 8X^18 + 6X^17 + 9X^16 + 15X^15 + 6X^14
# + 9X^13 + 13X^12 + 4X^11 + X^10 + 17X^9 + 12X^8
# + 4X^6 + 3X^5 + 5X^4 + X^3 + 6X^2 + 18X + 9.
MODULUS = (9, 18, 6, 1, 5, 3, 4, 0, 12, 17, 1, 4, 13, 9, 6, 15, 9, 6, 8, 14, 1)
ZERO = (0,) * DEGREE
ONE = (1,) + (0,) * (DEGREE - 1)


def add(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def neg(a):
    return tuple((-x) % P for x in a)


def sub(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def scalar_mul(k, a):
    return tuple((k * x) % P for x in a)


def mul(a, b):
    product_coefficients = [0] * (2 * DEGREE - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                product_coefficients[i + j] = (
                    product_coefficients[i + j] + x * y
                ) % P
    for degree in range(2 * DEGREE - 2, DEGREE - 1, -1):
        coefficient = product_coefficients[degree]
        if coefficient:
            for j in range(DEGREE):
                product_coefficients[degree - DEGREE + j] = (
                    product_coefficients[degree - DEGREE + j]
                    - coefficient * MODULUS[j]
                ) % P
    return tuple(product_coefficients[:DEGREE])


def power(a, exponent):
    result = ONE
    while exponent:
        if exponent & 1:
            result = mul(result, a)
        a = mul(a, a)
        exponent >>= 1
    return result


def inverse(a):
    if a == ZERO:
        raise ZeroDivisionError
    return power(a, FIELD_SIZE - 2)


def constant(value):
    return (value % P,) + (0,) * (DEGREE - 1)


def trim(poly):
    while poly and poly[-1] == ZERO:
        poly.pop()
    return poly


def poly_add(a, b):
    out = [ZERO] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = add(
            a[i] if i < len(a) else ZERO,
            b[i] if i < len(b) else ZERO,
        )
    return trim(out)


def poly_neg(a):
    return trim([neg(x) for x in a])


def poly_sub(a, b):
    return poly_add(a, poly_neg(b))


def poly_mul(a, b):
    if not a or not b:
        return []
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x != ZERO:
            for j, y in enumerate(b):
                if y != ZERO:
                    out[i + j] = add(out[i + j], mul(x, y))
    return trim(out)


def poly_divmod(a, b):
    remainder = a[:]
    divisor = trim(b[:])
    if not divisor:
        raise ZeroDivisionError
    quotient = [ZERO] * max(0, len(remainder) - len(divisor) + 1)
    inverse_lead = inverse(divisor[-1])
    while len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        coefficient = mul(remainder[-1], inverse_lead)
        quotient[shift] = coefficient
        for j, value in enumerate(divisor):
            remainder[j + shift] = sub(
                remainder[j + shift], mul(coefficient, value)
            )
        trim(remainder)
    return trim(quotient), remainder


def poly_gcd(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b:
        _, remainder = poly_divmod(a, b)
        a, b = b, remainder
    if not a:
        return []
    inverse_lead = inverse(a[-1])
    return [mul(x, inverse_lead) for x in a]


def poly_powmod(base, exponent, modulus):
    result = [ONE]
    base = poly_divmod(base, modulus)[1]
    while exponent:
        if exponent & 1:
            result = poly_divmod(poly_mul(result, base), modulus)[1]
        base = poly_divmod(poly_mul(base, base), modulus)[1]
        exponent >>= 1
    return trim(result)


def random_poly(degree_bound, rng):
    return trim([
        tuple(rng.randrange(P) for _ in range(DEGREE))
        for _ in range(degree_bound)
    ])


def split_completely(poly, rng):
    """Cantor-Zassenhaus splitting of a squarefree polynomial over GF(q)."""
    poly = [mul(x, inverse(poly[-1])) for x in poly]
    if len(poly) <= 1:
        return []
    if len(poly) == 2:
        return [neg(mul(poly[0], inverse(poly[1])))]

    for _ in range(1000):
        h = random_poly(len(poly) - 1, rng)
        factor = poly_gcd(poly, h)
        if 1 < len(factor) < len(poly):
            quotient, remainder = poly_divmod(poly, factor)
            assert not remainder
            return split_completely(factor, rng) + split_completely(quotient, rng)

        character = poly_powmod(h, (FIELD_SIZE - 1) // 2, poly)
        factor = poly_gcd(poly, poly_sub(character, [ONE]))
        if 1 < len(factor) < len(poly):
            quotient, remainder = poly_divmod(poly, factor)
            assert not remainder
            return split_completely(factor, rng) + split_completely(quotient, rng)

        factor = poly_gcd(poly, poly_add(character, [ONE]))
        if 1 < len(factor) < len(poly):
            quotient, remainder = poly_divmod(poly, factor)
            assert not remainder
            return split_completely(factor, rng) + split_completely(quotient, rng)

    raise RuntimeError("Cantor-Zassenhaus failed to split the polynomial")


def evaluate(poly, value):
    result = ZERO
    for coefficient in reversed(poly):
        result = add(mul(result, value), coefficient)
    return result


def verify_field_modulus():
    """Rabin irreducibility criterion for the degree-20 field modulus."""
    modulus = [constant(x) for x in MODULUS]
    x = [ZERO, ONE]
    assert poly_powmod(x, FIELD_SIZE, modulus) == poly_divmod(x, modulus)[1]
    for prime_divisor in (2, 5):
        test = poly_sub(
            poly_powmod(x, P ** (DEGREE // prime_divisor), modulus), x
        )
        assert len(poly_gcd(modulus, test)) == 1


def main():
    verify_field_modulus()

    # R(z) = 6*z^17 + 5*z^2 + 8.
    residue_polynomial = (
        [constant(8), ZERO, constant(5)]
        + [ZERO] * 14
        + [constant(6)]
    )
    derivative = trim([
        scalar_mul(i, residue_polynomial[i])
        for i in range(1, len(residue_polynomial))
    ])
    assert len(poly_gcd(residue_polynomial, derivative)) == 1
    assert evaluate(residue_polynomial, ONE) == ZERO

    rng = random.Random(20261229)
    roots = sorted(split_completely(residue_polynomial, rng))
    assert len(roots) == 17
    assert len(set(roots)) == 17
    assert all(evaluate(residue_polynomial, root) == ZERO for root in roots)

    choices = [ZERO] + roots
    solutions = []
    for a, b, c in product(choices, repeat=3):
        centroid = add(
            add(scalar_mul(4, a), scalar_mul(17, b)),
            scalar_mul(18, c),
        )
        if centroid == ZERO:
            solutions.append((a, b, c))

    # The only solution is (a,b,c)=(0,0,0). With d=0 and e=1, the
    # five scaled deviations have only one distinct nonzero value, contrary
    # to the independently certified size-six two-value exclusion.
    assert solutions == [(ZERO, ZERO, ZERO)]
    deviations = (solutions[0][0], solutions[0][1], solutions[0][2], ZERO, ONE)
    distinct_nonzero = {value for value in deviations if value != ZERO}
    assert distinct_nonzero == {ONE}

    print("GF(19^20) modulus irreducible by Rabin criterion.")
    print("R(z)=6*z^17+5*z^2+8 is squarefree and has 17 distinct roots.")
    print("Exhaustive assignments (a,b,c) in ({0} union Roots(R))^3: 1.")
    print("Unique assignment: (0,0,0), with only one distinct nonzero deviation.")
    print("This contradicts the size-six two-value exclusion.")
    print("Case C, branch d=0 and e!=0, is excluded conditionally on the")
    print("documented Newton-polygon/initial-form reduction.")


if __name__ == "__main__":
    main()
