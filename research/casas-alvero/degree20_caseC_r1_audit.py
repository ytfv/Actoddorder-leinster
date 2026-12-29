#!/usr/bin/env python3
"""Exact finite-field audit of the r=d/e=1 branch in degree-20 case C.

Conditional on the case-C Newton-polygon/initial-form reduction recorded in
degree20_six_support_checkpoint.md. This file verifies all finite-field
factor/root, first-order tuple, simple-root correction, and repeated-root
quadratic calculations. It does not prove the valuation bridge itself.
"""

from itertools import product

P = 19
D = 6
Q = P ** D
ZERO = (0,) * D
ONE = (1,) + (0,) * (D - 1)

# F_19^6 = F_19[z]/(z^6+13z^5+15z^4+5z^3+16z^2+12z+9).
MODULUS = (9, 12, 16, 5, 15, 13, 1)
LOWER = MODULUS[:-1]


def btrim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def badd(a, b):
    return btrim([
        (a[i] if i < len(a) else 0) +
        (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ])


def bneg(a):
    return btrim([-x for x in a])


def bsub(a, b):
    return badd(a, bneg(b))


def bmul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return btrim(out)


def bdivrem(a, b):
    a, b = btrim(a[:]), btrim(b[:])
    if not b:
        raise ZeroDivisionError
    q = [0] * max(0, len(a) - len(b) + 1)
    inv = pow(b[-1], -1, P)
    while a and len(a) >= len(b):
        shift = len(a) - len(b)
        factor = a[-1] * inv % P
        q[shift] = factor
        for j, value in enumerate(b):
            a[shift + j] = (a[shift + j] - factor * value) % P
        a = btrim(a)
    return btrim(q), a


def bgcd(a, b):
    a, b = btrim(a), btrim(b)
    while b:
        a, b = b, bdivrem(a, b)[1]
    if not a:
        return []
    inv = pow(a[-1], -1, P)
    return btrim([x * inv for x in a])


def bpowmod(a, n, modulus):
    out = [1]
    a = bdivrem(a, modulus)[1]
    while n:
        if n & 1:
            out = bdivrem(bmul(out, a), modulus)[1]
        a = bdivrem(bmul(a, a), modulus)[1]
        n >>= 1
    return out


# Rabin irreducibility test for the degree-six defining polynomial.
xbase = [0, 1]
assert bpowmod(xbase, P ** 6, list(MODULUS)) == xbase
for exponent in (P ** 3, P ** 2):
    assert len(bgcd(bsub(bpowmod(xbase, exponent, list(MODULUS)),
                          xbase), list(MODULUS))) == 1


def fadd(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def fneg(a):
    return tuple((-x) % P for x in a)


def fsub(a, b):
    return fadd(a, fneg(b))


def fscale(k, a):
    return tuple((k * x) % P for x in a)


def fmul(a, b):
    out = [0] * (2 * D - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    for degree in range(2 * D - 2, D - 1, -1):
        coefficient = out[degree]
        if coefficient:
            shift = degree - D
            for j, value in enumerate(LOWER):
                out[shift + j] = (out[shift + j] -
                                  coefficient * value) % P
    return tuple(out[:D])


def fpow(a, n):
    out = ONE
    while n:
        if n & 1:
            out = fmul(out, a)
        a = fmul(a, a)
        n >>= 1
    return out


def finv(a):
    if a == ZERO:
        raise ZeroDivisionError
    return fpow(a, Q - 2)


def cst(value):
    return (value % P,) + (0,) * (D - 1)


def peval(poly, z):
    out = ZERO
    for coefficient in reversed(poly):
        out = fadd(fmul(out, z), coefficient)
    return out


# P_0(Z)=4Z^17+5Z^2-Z+11. Its squarefree radical has degree 15:
# gcd(P_0,P_0')=(Z-9)(Z-13), up to its monic normalization.
P0_base = [11, 18, 5] + [0] * 14 + [4]
P0_derivative_base = btrim([
    i * P0_base[i] for i in range(1, len(P0_base))
])
P0_gcd = bgcd(P0_base, P0_derivative_base)
assert len(P0_gcd) == 3
assert bdivrem(P0_base, P0_gcd)[1] == []
assert len(bdivrem(P0_base, P0_gcd)[0]) == 16

ROOTS = [
    (0, 0, 2, 5, 13, 0),
    (0, 1, 0, 0, 0, 0),
    (1, 0, 0, 0, 0, 0),
    (3, 17, 15, 13, 3, 7),
    (4, 16, 13, 10, 14, 1),
    (5, 9, 12, 11, 2, 0),
    (7, 4, 18, 7, 3, 0),
    (9, 0, 0, 0, 0, 0),
    (9, 0, 3, 17, 10, 0),
    (9, 11, 0, 0, 0, 0),
    (10, 6, 8, 1, 14, 0),
    (13, 0, 0, 0, 0, 0),
    (13, 0, 14, 16, 15, 0),
    (13, 7, 0, 0, 0, 0),
    (15, 5, 10, 15, 2, 11),
]
assert len(set(ROOTS)) == 15
assert all(peval([cst(x) for x in P0_base], root) == ZERO
           for root in ROOTS)


def P0prime(z):
    return fadd(fadd(fscale(11, fpow(z, 16)),
                     fscale(10, z)), cst(18))


def P1(z, a, b, c):
    # B_4=(6,4,12).(a,b,c), h_5=4, h_4=5.
    B4 = fadd(fadd(fscale(6, a), fscale(4, b)), fscale(12, c))
    z17 = fpow(z, 17)
    A = fadd(fadd(cst(6), fscale(-4, z)), fpow(z, 2))
    B = fadd(fadd(cst(20), fscale(-10, z)), fpow(z, 3))
    first = fmul(B4, fsub(A, fscale(3, z17)))
    second = fscale(4, fsub(B, fscale(11, z17)))
    third = fscale(-15, fmul(z17, fsub(z, ONE)))
    return fadd(fadd(first, second), third)


def G2(a, b, c):
    # G_quad(a,b,c,1,1), derived from the exact normalized recurrence.
    out = fadd(fscale(2, fpow(a, 2)), fscale(13, fmul(a, b)))
    out = fadd(out, fscale(7, fmul(a, c)))
    out = fadd(out, fscale(3, fmul(b, c)))
    out = fadd(out, fscale(14, a))
    out = fadd(out, fscale(3, b))
    out = fadd(out, fscale(9, c))
    return fadd(out, cst(6))


def first_order_tuples():
    choices = [ZERO] + ROOTS
    found = []
    for a, b, c in product(choices, repeat=3):
        value = fsub(fsub(fscale(4, a), fscale(2, b)), c)
        if value == ONE:
            found.append((a, b, c))
    return found


TUPLES = first_order_tuples()
assert len(TUPLES) == 16
z9, z13 = cst(9), cst(13)
zero_pattern = (ZERO, z9, ZERO)
pattern_one = (z9, z13, z9)
pattern_two = (z13, ZERO, z13)
assert set(TUPLES) - {zero_pattern, pattern_one, pattern_two} == {
    item for item in TUPLES
    if all(value == ZERO or P0prime(value) != ZERO for value in item)
}
assert all(pattern in TUPLES for pattern in
           (zero_pattern, pattern_one, pattern_two))

# The 13 tuples with only simple nonzero roots have the second-order
# compatibility equation sum(4,-2,-1)_i delta_i + G_quad = 0.
# Exactly the all-equal tuple (1,1,1) has zero residual; it is excluded by
# the separate two-value witness obstruction.
simple_tuples = [
    triple for triple in TUPLES
    if all(value == ZERO or P0prime(value) != ZERO for value in triple)
]
assert len(simple_tuples) == 13
simple_residual_zeros = []
for a, b, c in simple_tuples:
    corrections = []
    for value in (a, b, c):
        if value == ZERO:
            corrections.append(ZERO)
        else:
            corrections.append(fscale(
                -1, fmul(P1(value, a, b, c), finv(P0prime(value)))
            ))
    va, vb, vc = corrections
    residual = fadd(
        fadd(fscale(4, va), fscale(-2, vb)),
        fadd(fscale(-1, vc), G2(a, b, c)),
    )
    if residual == ZERO:
        simple_residual_zeros.append((a, b, c))
assert simple_residual_zeros == [(cst(1), cst(1), cst(1))]


# F_19^2 = F_19[w]/(w^2+6w+14). The quadratic is irreducible because
# its discriminant is -1, a nonsquare modulo 19.
Z2, O2 = (0, 0), (1, 0)


def add2(a, b):
    return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)


def scale2(k, a):
    return ((k * a[0]) % P, (k * a[1]) % P)


def mul2(a, b):
    aa = a[0] * b[0]
    cross = a[0] * b[1] + a[1] * b[0]
    bb = a[1] * b[1]
    return ((aa - 14 * bb) % P, (cross - 6 * bb) % P)


def eval2(poly, x):
    out = Z2
    for coefficient in reversed(poly):
        out = add2(mul2(out, x), (coefficient % P, 0))
    return out


Q9_ROOTS = [
    (a, b) for a in range(P) for b in range(P)
    if eval2((6, 13, 4), (a, b)) == Z2
]
Q13_ROOTS = [
    (a, b) for a in range(P) for b in range(P)
    if eval2((12, 9, 6), (a, b)) == Z2
]
assert Q9_ROOTS == [(5, 0), (6, 0)]
assert Q13_ROOTS == [(1, 18), (7, 1)]

# Repeated pattern (0,9,0): -2 V_b + 14 = 0.
assert all(add2(scale2(-2, V), (14, 0)) != Z2 for V in Q9_ROOTS)

# Repeated pattern (9,13,9): 4 V_a - 2 V_b - V_c + 3 = 0.
assert all(
    add2(add2(scale2(4, Va), scale2(-2, Vb)),
         add2(scale2(-1, Vc), (3, 0))) != Z2
    for Va, Vb, Vc in product(Q9_ROOTS, Q13_ROOTS, Q9_ROOTS)
)

# Repeated pattern (13,0,13): 4 V_a - V_c + 2 = 0.
assert all(
    add2(add2(scale2(4, Va), scale2(-1, Vc)), (2, 0)) != Z2
    for Va, Vc in product(Q13_ROOTS, repeat=2)
)

print("Case C, r=1 branch: PASS")
print("F_19^6 defining polynomial is irreducible; P_0 has 15 distinct roots.")
print("First-order equation has 16 tuples: 13 simple and 3 repeated-root patterns.")
print("All 12 nontrivial simple-root tuples fail the second-order equation.")
print("The all-one tuple is ruled out by the independent two-value obstruction.")
print("All three repeated-root patterns fail their F_19^2 quadratic corrections.")
print("This verifies finite arithmetic only, conditional on the p-adic expansions.")
