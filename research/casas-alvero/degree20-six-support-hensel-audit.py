#!/usr/bin/env python3
"""Independent exact reproduction of the degree-20 six-support A/B Hensel sieve.

Only Python's standard library is used. Arithmetic is performed in GF(19^10).
The script verifies the 16-element root set, first-order tuple counts 49/289,
the double-root sign obstruction, and nonvanishing of the second-order
compatibility expression in the two H3-unit cases.

Scope: this checks the displayed A/B truncated Hensel systems only. It does
not eliminate the remaining C/D cases or prove the degree-20 conjecture.
"""
from itertools import product

P = 19
ZERO5 = (0, 0, 0, 0, 0)
ONE5 = (1, 0, 0, 0, 0)
# alpha is the class of X modulo
# X^5 + 7X^4 + 8X^3 + 18X^2 + 3X + 14.
RED = (5, 16, 1, 11, 12)  # X^5 = RED[0] + ... + RED[4] X^4


def badd(x, y):
    return tuple((a + b) % P for a, b in zip(x, y))


def bneg(x):
    return tuple((-a) % P for a in x)


def bscale(x, c):
    return tuple((a * c) % P for a in x)


def bmul(x, y):
    t = [0] * 9
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            t[i + j] = (t[i + j] + a * b) % P
    for d in range(8, 4, -1):
        c = t[d]
        for j in range(5):
            t[d - 5 + j] = (t[d - 5 + j] + c * RED[j]) % P
    return tuple(t[:5])


def bpow(x, n):
    r = ONE5
    while n:
        if n & 1:
            r = bmul(r, x)
        x = bmul(x, x)
        n //= 2
    return r


# GF(19^10) = GF(19^5)[v]/(v^2 + 6v + 14), so v^2 = 5 + 13v.
# Elements are pairs (a,b), representing a + b*v.
ZERO = (ZERO5, ZERO5)
ONE = (ONE5, ZERO5)
V = (ZERO5, ONE5)
ALPHA = ((0, 1, 0, 0, 0), ZERO5)


def add(x, y):
    return (badd(x[0], y[0]), badd(x[1], y[1]))


def neg(x):
    return (bneg(x[0]), bneg(x[1]))


def scale(x, c):
    return (bscale(x[0], c), bscale(x[1], c))


def mul(x, y):
    a, b = x
    c, d = y
    ac = bmul(a, c)
    bd = bmul(b, d)
    adbc = badd(bmul(a, d), bmul(b, c))
    return (badd(ac, bscale(bd, 5)), badd(adbc, bscale(bd, 13)))


def power(x, n):
    r = ONE
    while n:
        if n & 1:
            r = mul(r, x)
        x = mul(x, x)
        n //= 2
    return r


def inverse(x):
    if x == ZERO:
        raise ZeroDivisionError
    return power(x, 19**10 - 2)


def divide(x, y):
    return mul(x, inverse(y))


def total(xs):
    out = ZERO
    for x in xs:
        out = add(out, x)
    return out


def poly_trim(f):
    f = [x % P for x in f]
    while f and f[-1] == 0:
        f.pop()
    return f


def poly_sub(f, g):
    return poly_trim([(f[i] if i < len(f) else 0) -
                      (g[i] if i < len(g) else 0)
                      for i in range(max(len(f), len(g)))])


def poly_mul_mod(f, g, modulus):
    t = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            t[i + j] = (t[i + j] + a * b) % P
    while len(t) >= len(modulus):
        c = t[-1] * pow(modulus[-1], -1, P) % P
        shift = len(t) - len(modulus)
        for j, a in enumerate(modulus):
            t[shift + j] = (t[shift + j] - c * a) % P
        t = poly_trim(t)
    return poly_trim(t)


def poly_pow_mod(f, n, modulus):
    r = [1]
    while n:
        if n & 1:
            r = poly_mul_mod(r, f, modulus)
        f = poly_mul_mod(f, f, modulus)
        n //= 2
    return r


def poly_rem(f, g):
    f, g = poly_trim(f), poly_trim(g)
    while f and len(f) >= len(g):
        c = f[-1] * pow(g[-1], -1, P) % P
        shift = len(f) - len(g)
        for j, a in enumerate(g):
            f[shift + j] = (f[shift + j] - c * a) % P
        f = poly_trim(f)
    return f


def poly_gcd(f, g):
    f, g = poly_trim(f), poly_trim(g)
    while g:
        f, g = g, poly_rem(f, g)
    if not f:
        return []
    inv_lc = pow(f[-1], -1, P)
    return [(x * inv_lc) % P for x in f]


def verify_extension_moduli():
    # q2 is irreducible of degree five: x^(19^5)=x mod q2 and
    # gcd(x^19-x,q2)=1. Since 5 is prime, this is the irreducibility test.
    q2 = [14, 3, 18, 8, 7, 1]
    x = [0, 1]
    assert poly_pow_mod(x, 19**5, q2) == x
    assert poly_gcd(poly_sub(poly_pow_mod(x, 19, q2), x), q2) == [1]
    # The quadratic extension has discriminant -1, nonsquare in F_19;
    # it remains nonsquare in the odd-degree extension F_(19^5).
    assert pow(18, (19**5 - 1) // 2, 19) == 18


def p0(x, k, g, ell):
    return total((scale(power(x, 17), ell), scale(x, g), scale(ONE, k)))


def p0prime(x, g, ell):
    return add(scale(ONE, g), scale(power(x, 16), 17 * ell))


def p0second(x, ell):
    return scale(power(x, 15), 17 * 16 * ell)


def root_set():
    # Roots of z^2+6z-5 and z^2+9z-8, using v^2+6v+14=0.
    roots = [ONE, scale(ONE, 2), V,
             add(neg(V), scale(ONE, -6)),
             add(V, scale(ONE, -11)),
             add(neg(V), scale(ONE, -17))]
    # Roots of q2 and q1=-q2(2-z), via Frobenius conjugates.
    a = ALPHA
    for _ in range(5):
        roots.append(a)
        a = power(a, 19)
    a = ALPHA
    for _ in range(5):
        roots.append(add(scale(ONE, 2), neg(a)))
        a = power(a, 19)
    assert len(roots) == 16 and len(set(roots)) == 16
    return roots


ROOTS = root_set()
CHOICES = [ZERO] + ROOTS
TWO = scale(ONE, 2)


def p1_value(x, A, B, h4, ell, ell1):
    return total((A, mul(B, x), scale(power(x, 2), h4),
                  mul(ell1, power(x, 17)), scale(power(x, 18), ell)))


def quadratic_G(vals, case):
    a, b, c, d, e = vals
    if case == "A":
        terms = [(14,a,a),(14,a,b),(14,a,c),(6,b,c),
                 (18,a,d),(11,b,d),(6,c,d),(4,e,e),
                 (2,a,e),(7,b,e),(12,c,e),(3,d,e)]
    else:
        terms = [(9,a,a),(14,b,b),(10,a,b),(5,c,c),(17,a,c),
                 (14,d,d),(8,a,d),(15,c,d),(18,e,e),
                 (4,a,e),(15,c,e),(6,d,e)]
    return total(scale(mul(x, y), coeff) for coeff, x, y in terms)


def quadratic_A2(vals, case):
    a, b, c, d, e = vals
    if case == "A":
        terms = [(15,e,e),(17,a,e),(12,b,e),(7,c,e),(16,d,e)]
    else:
        terms = [(1,e,e),(15,a,e),(4,c,e),(13,d,e)]
    return total(scale(mul(x, y), coeff) for coeff, x, y in terms)


def linear_A3(vals, case):
    coeffs = (7, 15, 4, 1, 0) if case == "A" else (14, 0, 5, 2, 0)
    return total(scale(x, c) for x, c in zip(vals, coeffs))


def dot_zero(weights, vals):
    return total(scale(x, w) for w, x in zip(weights, vals)) == ZERO


def sign_masks_zero(weights, indices):
    masks = []
    for mask in range(1 << len(indices)):
        s = sum((-1 if (mask >> j) & 1 else 1) * weights[i]
                for j, i in enumerate(indices))
        if s % P == 0:
            masks.append(mask)
    return masks


def audit_case(case):
    if case == "A":
        k, g, ell, h4 = 16, 1, 2, 7
        weights, expected = (9, 11, 17, 17, 3), 49
    else:
        k, g, ell, h4 = 2, 12, 5, 3
        weights, expected = (9, 0, 3, 9, 17), 289

    assert all(p0(r, k, g, ell) == ZERO for r in ROOTS)
    assert p0prime(TWO, g, ell) == ZERO and p0second(TWO, ell) != ZERO
    assert all(p0prime(r, g, ell) != ZERO for r in ROOTS if r != TWO)

    tuples = []
    for first_four in product(CHOICES, repeat=4):
        vals = first_four + (ONE,)
        if dot_zero(weights, vals):
            tuples.append(vals)
    assert len(tuples) == expected

    no_sign = sign_survivors = simple_checked = second_zero = double_count = 0
    for vals in tuples:
        A = quadratic_A2(vals, case)
        B = linear_A3(vals, case)
        ell1 = scale(total((A, B, scale(ONE, h4), scale(ONE, ell))), -1)
        indices_two = [i for i, r in enumerate(vals) if r == TWO]

        if indices_two:
            double_count += 1
            assert p1_value(TWO, A, B, h4, ell, ell1) != ZERO
            masks = sign_masks_zero(weights, indices_two)
            if not masks:
                no_sign += 1
                continue
            sign_survivors += 1
            # The only surviving double-root slot is slot 2, of weight zero.
            assert case == "B" and indices_two == [1] and weights[1] == 0

        corrections = []
        for r in vals:
            if r == ZERO or r == TWO:
                corrections.append(ZERO)
            else:
                p1 = p1_value(r, A, B, h4, ell, ell1)
                corrections.append(scale(divide(p1, p0prime(r, g, ell)), -1))

        compatibility = add(
            quadratic_G(vals, case),
            total(scale(corr, w) for corr, w in zip(corrections, weights)))
        simple_checked += 1
        if compatibility == ZERO:
            second_zero += 1

    assert second_zero == 0
    if case == "A":
        assert (no_sign, sign_survivors, simple_checked, double_count) == (6, 0, 43, 6)
    else:
        assert (no_sign, sign_survivors, simple_checked, double_count) == (34, 15, 255, 49)
    return {
        "case": case, "first_order_tuples": len(tuples),
        "double_root_tuples": double_count, "double_root_no_sign": no_sign,
        "double_root_sign_survivors": sign_survivors,
        "second_order_tests": simple_checked, "second_order_survivors": second_zero,
    }


def main():
    verify_extension_moduli()
    assert all(p0(r, 16, 1, 2) == ZERO and p0(r, 2, 12, 5) == ZERO
               for r in ROOTS)
    results = [audit_case("A"), audit_case("B")]
    assert results == [
        {"case":"A", "first_order_tuples":49, "double_root_tuples":6,
         "double_root_no_sign":6, "double_root_sign_survivors":0,
         "second_order_tests":43, "second_order_survivors":0},
        {"case":"B", "first_order_tuples":289, "double_root_tuples":49,
         "double_root_no_sign":34, "double_root_sign_survivors":15,
         "second_order_tests":255, "second_order_survivors":0},
    ]
    for row in results:
        print(row)
    print("PASS: exact GF(19^10) reproduction of the A/B first- and second-order sieve")


if __name__ == "__main__":
    main()
