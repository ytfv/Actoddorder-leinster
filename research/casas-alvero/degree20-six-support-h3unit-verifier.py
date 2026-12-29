#!/usr/bin/env python3
"""Independent exact reproduction of the two degree-20 six-support H3-unit cases.

Builds GF(19^10) as GF(19)[x]/q(x)[v]/(v^2+6v+14), enumerates every
first-order residue tuple, handles the unique double root by its sign condition,
and checks the second-order G compatibility equation. No floating point.
"""
from itertools import product

P = 19
Q5 = [4, 0, 9, 9, 2, 1]  # x^5 + 2x^4 + 9x^3 + 9x^2 + 4
ZERO_K = (0, 0, 0, 0, 0)
ONE_K = (1, 0, 0, 0, 0)

# Polynomial arithmetic over F_19, used to certify Q5 irreducible.
def ptrim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a

def prem(a, b):
    a, b = ptrim(a[:]), ptrim(b[:])
    inv = pow(b[-1], -1, P)
    while len(a) >= len(b):
        k, t = len(a) - len(b), a[-1] * inv % P
        for i, v in enumerate(b):
            a[i+k] = (a[i+k] - t*v) % P
        a = ptrim(a)
    return a

def pgcd(a, b):
    a, b = ptrim(a), ptrim(b)
    while b:
        a, b = b, prem(a, b)
    if not a:
        return []
    return [x * pow(a[-1], -1, P) % P for x in a]

def pmulmod(a, b, modulus):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % P
    while len(c) >= len(modulus):
        k, t = len(c) - len(modulus), c[-1]
        for i, x in enumerate(modulus):
            c[i+k] = (c[i+k] - t*x) % P
        c = ptrim(c)
    return c

def ppowmod(a, n, modulus):
    out = [1]
    while n:
        if n & 1:
            out = pmulmod(out, a, modulus)
        a = pmulmod(a, a, modulus)
        n //= 2
    return out

X = [0, 1]
X19 = ppowmod(X, 19, Q5)
X19_minus_X = ptrim([(X19[i] if i < len(X19) else 0) -
                     (X[i] if i < len(X) else 0)
                     for i in range(max(len(X19), len(X)))])
assert pgcd(Q5, X19_minus_X) == [1]
assert ppowmod(X, 19**5, Q5) == X
# The discriminant of v^2+6v+14 is 18, a nonsquare in F_19.
assert pow(18, 9, 19) == 18

# K = GF(19)[x]/Q5.
def kadd(a, b):
    return tuple((a[i] + b[i]) % P for i in range(5))

def kneg(a):
    return tuple((-x) % P for x in a)

def ksub(a, b):
    return kadd(a, kneg(b))

def kmul(a, b):
    c = [0] * 9
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % P
    # x^5 = -2x^4 - 9x^3 - 9x^2 - 4.
    for k in range(8, 4, -1):
        t = c[k]
        c[k-1] = (c[k-1] - 2*t) % P
        c[k-2] = (c[k-2] - 9*t) % P
        c[k-3] = (c[k-3] - 9*t) % P
        c[k-5] = (c[k-5] - 4*t) % P
    return tuple(c[:5])

def kpow(a, n):
    out = ONE_K
    while n:
        if n & 1:
            out = kmul(out, a)
        a = kmul(a, a)
        n //= 2
    return out

def kscale(a, n):
    return tuple((x*n) % P for x in a)

# F = K[v]/(v^2+6v+14) = GF(19^10); represent a+bv by (a,b).
ZERO = (ZERO_K, ZERO_K)
ONE = (ONE_K, ZERO_K)

def add(a, b):
    return kadd(a[0], b[0]), kadd(a[1], b[1])

def neg(a):
    return kneg(a[0]), kneg(a[1])

def sub(a, b):
    return add(a, neg(b))

def scale(a, n):
    return kscale(a[0], n), kscale(a[1], n)

def mul(a, b):
    ac, bd = kmul(a[0], b[0]), kmul(a[1], b[1])
    adbc = kadd(kmul(a[0], b[1]), kmul(a[1], b[0]))
    return ksub(ac, kscale(bd, 14)), ksub(adbc, kscale(bd, 6))

def fpow(a, n):
    out = ONE
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n //= 2
    return out

def finv(a):
    assert a != ZERO
    return fpow(a, 19**10 - 2)

# The 16 distinct roots of 5z^17+12z+2. The root 2 is double.
XK = (0, 1, 0, 0, 0)
x = (XK, ZERO_K)
v = (ZERO_K, ONE_K)
roots = [ONE, scale(ONE, 2), v, add(scale(ONE, -6), neg(v)),
         add(v, scale(ONE, 8)), sub(scale(ONE, 2), v)]
y = x
for _ in range(5):
    roots.append(y)
    y = (kpow(y[0], 19), ZERO_K)
y = x
for _ in range(5):
    roots.append(sub(scale(ONE, 2), y))
    y = (kpow(y[0], 19), ZERO_K)
assert len(set(roots)) == 16

def eval_poly(z, coeffs):  # coefficients in ascending order, in F
    out = ZERO
    for c in reversed(coeffs):
        out = add(mul(out, z), scale(ONE, c))
    return out

P0B = [2, 12] + [0]*15 + [5]
P0A = [16, 1] + [0]*15 + [2]
assert all(eval_poly(r, P0B) == ZERO for r in roots)
assert all(eval_poly(r, P0A) == ZERO for r in roots)
# P0A = 8*P0B; all roots are simple except the double root 2.
assert P0A == [8*x % P for x in P0B]
DOUBLE = scale(ONE, 2)

def p0prime(r, g, L):
    return add(scale(ONE, g), scale(fpow(r, 16), 17*L))

assert p0prime(DOUBLE, 1, 2) == ZERO
assert p0prime(DOUBLE, 12, 5) == ZERO
assert all(p0prime(r, 1, 2) != ZERO for r in roots if r != DOUBLE)
assert all(p0prime(r, 12, 5) != ZERO for r in roots if r != DOUBLE)
assert scale(fpow(DOUBLE, 15), 17*16*5) != ZERO
OPTIONS = [ZERO] + roots

def g_quadratic(r, kind):
    a, b, c, d, e = r
    if kind == "A":
        terms = [(14,a,a),(14,a,b),(14,a,c),(6,b,c),(18,a,d),
                 (11,b,d),(6,c,d),(4,e,e),(2,a,e),(7,b,e),
                 (12,c,e),(3,d,e)]
    else:
        terms = [(9,a,a),(14,b,b),(10,a,b),(5,c,c),(17,a,c),
                 (14,d,d),(8,a,d),(15,c,d),(18,e,e),(4,a,e),
                 (15,c,e),(6,d,e)]
    out = ZERO
    for coefficient, x, y in terms:
        out = add(out, scale(mul(x, y), coefficient))
    return out

def p1_value(r, kind, z):
    a, b, c, d, e = r
    if kind == "A":
        A2 = add(add(scale(mul(e,e),15), scale(mul(a,e),17)),
                 add(scale(mul(b,e),12),
                     add(scale(mul(c,e),7), scale(mul(d,e),16))))
        grad_A3 = (7, 15, 4, 1, 0)
        h4, L = 7, 2
    else:
        A2 = add(scale(mul(e,e),1),
                 add(scale(mul(a,e),15),
                     add(scale(mul(c,e),4), scale(mul(d,e),13))))
        grad_A3 = (14, 0, 5, 2, 0)
        h4, L = 3, 5
    A3 = ZERO
    for coefficient, witness in zip(grad_A3, r):
        A3 = add(A3, scale(witness, coefficient))
    L1 = neg(add(add(A2, A3), scale(ONE, h4+L)))
    out = add(A2, mul(A3, z))
    out = add(out, scale(mul(z,z), h4))
    out = add(out, mul(L1, fpow(z,17)))
    out = add(out, scale(fpow(z,18), L))
    return out

def second_order_residual(r, kind):
    if kind == "A":
        E, g, L = (9,11,17,17,3), 1, 2
    else:
        E, g, L = (9,0,3,9,17), 12, 5
    assert p1_value(r, kind, ONE) == ZERO
    residual = g_quadratic(r, kind)
    for i, witness in enumerate(r[:4]):
        if witness == ZERO or witness == DOUBLE:
            continue  # exact root 1, or the separately treated double branch
        derivative = p0prime(witness, g, L)
        assert derivative != ZERO
        correction = neg(mul(p1_value(r, kind, witness), finv(derivative)))
        residual = add(residual, scale(correction, E[i]))
    return residual

def run_case(kind):
    if kind == "A":
        E, g, L = (9,11,17,17,3), 1, 2
    else:
        E, g, L = (9,0,3,9,17), 12, 5
    first, double_patterns, sign_patterns = [], [], []
    for values in product(OPTIONS, repeat=4):
        r = values + (ONE,)
        dot = scale(ONE, E[4])
        for coefficient, value in zip(E[:4], values):
            dot = add(dot, scale(value, coefficient))
        if dot != ZERO:
            continue
        first.append(r)
        double_indices = [i for i, value in enumerate(values) if value == DOUBLE]
        if double_indices:
            double_patterns.append((r, double_indices))
            if any(sum(E[i]*sign for i, sign in zip(double_indices, signs)) % P == 0
                   for signs in product((1,-1), repeat=len(double_indices))):
                sign_patterns.append((r, double_indices))
    simple = [r for r in first if all(x != DOUBLE for x in r[:4])]
    assert all(p1_value(r, kind, DOUBLE) != ZERO for r, _ in double_patterns)
    if kind == "A":
        assert (len(first), len(double_patterns), len(sign_patterns), len(simple)) == (49,6,0,43)
    else:
        assert (len(first), len(double_patterns), len(sign_patterns), len(simple)) == (289,49,15,240)
        assert all(indices == [1] for _, indices in sign_patterns)
    survivors = []
    for r in simple + [r for r, _ in sign_patterns]:
        if second_order_residual(r, kind) == ZERO:
            survivors.append(r)
    assert survivors == []
    return len(first), len(double_patterns), len(sign_patterns), len(simple), len(survivors)

if __name__ == "__main__":
    print("A (2,4,10,12,18,19):", run_case("A"))
    print("B (3,4,10,13,18,19):", run_case("B"))
    print("Exact GF(19^10) first- and second-order checks passed.")
