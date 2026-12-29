#!/usr/bin/env python3
"""Exact algebraic-closure census for the repeated-root S1 residual branch.

Suppose Fbar(Z)=Z^17+Z+C has a repeated root rho.  The recurrence and
centroid equations imply, after scaling by rho, that x=a/rho is a root of
R(T)=10*T^17+T-11, while y=c/rho, z=d/rho and w=e/rho are either zero
or roots of R.  The equations are y+z=2*x and w=11+9*x+8*y.

All roots of R lie in F_(19^10): its squarefree part has degree 16 and
splits in this field.  The script constructs that field, splits the
squarefree part exactly, and exhausts the 16*17 candidate (x,y) pairs.
It finds only (10,10,10,10).  No computer algebra system is used.
"""
from __future__ import annotations

from random import Random

P = 19
DEG = 10
Q = P ** DEG
# Ascending coefficients of the monic irreducible modulus:
# X^10 + 6X^9 + X^8 + 12X^6 + 17X^5 + 7X^4
#       + 11X^3 + 3X^2 + X + 15.
MOD = (15, 1, 3, 11, 7, 17, 12, 0, 1, 6)
ZERO = (0,) * DEG
ONE = (1,) + (0,) * (DEG - 1)


def add(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def neg(a):
    return tuple((-x) % P for x in a)


def sub(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def scale(a, n):
    return tuple((n * x) % P for x in a)


def mul(a, b):
    tmp = [0] * (2 * DEG - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    tmp[i + j] = (tmp[i + j] + x * y) % P
    for k in range(2 * DEG - 2, DEG - 1, -1):
        lead = tmp[k]
        if lead:
            for j, coeff in enumerate(MOD):
                tmp[k - DEG + j] = (tmp[k - DEG + j] - lead * coeff) % P
    return tuple(tmp[:DEG])


def power(a, n):
    out = ONE
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out


def inverse(a):
    if a == ZERO:
        raise ZeroDivisionError("zero has no inverse")
    return power(a, Q - 2)


def divide(a, b):
    return mul(a, inverse(b))


def const(n):
    return (n % P,) + (0,) * (DEG - 1)


def trim(poly):
    poly = list(poly)
    while poly and poly[-1] == ZERO:
        poly.pop()
    return poly


def poly_add(a, b):
    size = max(len(a), len(b))
    return trim([
        add(a[i] if i < len(a) else ZERO,
            b[i] if i < len(b) else ZERO)
        for i in range(size)
    ])


def poly_sub(a, b):
    return poly_add(a, [neg(x) for x in b])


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
    a, b = trim(a), trim(b)
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
    quotient = [ZERO] * max(0, len(a) - len(b) + 1)
    lead_inverse = inverse(b[-1])
    while len(a) >= len(b):
        shift = len(a) - len(b)
        factor = mul(a[-1], lead_inverse)
        quotient[shift] = factor
        for j, coeff in enumerate(b):
            a[j + shift] = sub(a[j + shift], mul(factor, coeff))
        a = trim(a)
    return trim(quotient), a


def poly_gcd(a, b):
    a, b = trim(a), trim(b)
    while b:
        _, remainder = poly_divmod(a, b)
        a, b = b, remainder
    if not a:
        return []
    return [mul(coeff, inverse(a[-1])) for coeff in a]


def poly_powmod(a, n, modulus):
    out = [ONE]
    a = poly_divmod(a, modulus)[1]
    while n:
        if n & 1:
            out = poly_divmod(poly_mul(out, a), modulus)[1]
        a = poly_divmod(poly_mul(a, a), modulus)[1]
        n >>= 1
    return trim(out)


def evaluate(poly, value):
    out = ZERO
    for coeff in reversed(poly):
        out = add(mul(out, value), coeff)
    return out


def derivative(poly):
    return trim([scale(poly[i], i) for i in range(1, len(poly))])


def random_poly(max_degree, rng):
    return trim([
        tuple(rng.randrange(P) for _ in range(DEG))
        for _ in range(max_degree)
    ])


def split_completely(poly, rng):
    """Cantor-Zassenhaus: split a squarefree polynomial over F_Q."""
    poly = trim(poly)
    if len(poly) == 2:
        return [neg(divide(poly[0], poly[1]))]
    for _ in range(1000):
        candidate = random_poly(len(poly) - 1, rng)
        factor = poly_gcd(poly, candidate)
        if 1 < len(factor) < len(poly):
            quotient, remainder = poly_divmod(poly, factor)
            assert remainder == []
            return split_completely(factor, rng) + split_completely(quotient, rng)
        character = poly_powmod(candidate, (Q - 1) // 2, poly)
        for test in (poly_sub(character, [ONE]),
                     poly_add(character, [ONE])):
            factor = poly_gcd(poly, test)
            if 1 < len(factor) < len(poly):
                quotient, remainder = poly_divmod(poly, factor)
                assert remainder == []
                return split_completely(factor, rng) + split_completely(quotient, rng)
    raise RuntimeError("Cantor-Zassenhaus did not split the polynomial")


def main():
    # Rabin's irreducibility test for the degree-10 field modulus.
    x_poly = [ZERO, ONE]
    modulus = [const(coeff) for coeff in MOD] + [ONE]
    assert poly_powmod(x_poly, Q, modulus) == poly_divmod(x_poly, modulus)[1]
    for prime_divisor in (2, 5):
        test = poly_sub(poly_powmod(x_poly, P ** (DEG // prime_divisor), modulus),
                        x_poly)
        assert len(poly_gcd(modulus, test)) == 1

    # R(T)=10*T^17+T-11.  Its derivative gcd is T-1, so its
    # squarefree part has degree 16.
    R = [const(-11), ONE] + [ZERO] * 15 + [const(10)]
    assert len(R) == 18
    assert poly_gcd(R, derivative(R)) == [const(-1), ONE]
    squarefree, remainder = poly_divmod(R, [const(-1), ONE])
    assert remainder == [] and len(squarefree) == 17
    assert poly_gcd(squarefree, derivative(squarefree)) == [ONE]

    roots = split_completely(squarefree, Random(20261229))
    assert len(roots) == 16 and len(set(roots)) == 16
    assert all(evaluate(R, root) == ZERO for root in roots)

    root_set = set(roots)
    allowed = root_set | {ZERO}
    solutions = []
    checked_pairs = 0
    for x in roots:
        for y in allowed:
            checked_pairs += 1
            z = sub(scale(x, 2), y)
            if z not in allowed:
                continue
            w = add(const(11), add(scale(x, 9), scale(y, 8)))
            if w in allowed:
                solutions.append((x, y, z, w))

    expected = (const(10),) * 4
    assert checked_pairs == 16 * 17 == 272
    assert solutions == [expected], solutions
    assert evaluate(R, const(10)) == ZERO

    # On this unique tuple a=c=d=e=10*rho, so C=16*a and
    # a^16=2.  The remaining scaled witnesses x=b/a and y=f/a
    # lie in {0} union roots of Q(T)=2*T^17+T+16.
    Qpoly = [const(16), ONE] + [ZERO] * 15 + [const(2)]
    assert poly_gcd(Qpoly, derivative(Qpoly)) == [const(-2), ONE]
    Qsquarefree, remainder = poly_divmod(Qpoly, [const(-2), ONE])
    assert remainder == [] and len(Qsquarefree) == 17
    assert poly_gcd(Qsquarefree, derivative(Qsquarefree)) == [ONE]
    Qroots = split_completely(Qsquarefree, Random(20261230))
    assert len(Qroots) == 16 and len(set(Qroots)) == 16
    assert all(evaluate(Qpoly, root) == ZERO for root in Qroots)
    Qallowed = set(Qroots) | {ZERO}

    # Substitute c=d=e=a into the exact second homogeneous centroid form:
    # G_2/a^2 = 6 + 3*x + 8*x^2 + y^2 + 17*y.
    checked_second_order = 0
    for x in Qallowed:
        for y in Qallowed:
            value = add(
                const(6),
                add(scale(x, 3),
                    add(scale(mul(x, x), 8),
                        add(mul(y, y), scale(y, 17))))
            )
            assert value != ZERO, (x, y)
            checked_second_order += 1
    assert checked_second_order == 17 * 17 == 289

    # At 10*rho the residual derivative is 16, hence this root is simple:
    # 17*(10*rho)^16+1 = 17*(10^16*10)+1 = 16 in F_19.
    assert (17 * pow(10, 16, P) * 10 + 1) % P == 16

    print("PASS: the degree-10 modulus is irreducible over F_19.")
    print("PASS: R has 16 distinct roots, all in F_(19^10).")
    print("PASS: all 272 algebraic-closure candidate pairs were exhausted.")
    print("PASS: repeated-root compatibility forces (a/rho,c/rho,d/rho,e/rho)=(10,10,10,10).")
    print("PASS: the common residue 10*rho is a simple root of Fbar.")
    print("PASS: all 289 second-order assignments for the remaining b,f witnesses give G2 != 0.")


if __name__ == "__main__":
    main()
