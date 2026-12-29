"""Exact GF(19^6) audit of Case C with d=e=1 (ratio r=1)."""
from itertools import product
import random
from math import comb

P = 19
DEG = 6
Q = P ** DEG
MOD = (9, 12, 16, 5, 15, 13, 1)
ZERO = (0,) * DEG
ONE = (1,) + (0,) * (DEG - 1)


def add(a, b): return tuple((x + y) % P for x, y in zip(a, b))
def neg(a): return tuple((-x) % P for x in a)
def sub(a, b): return tuple((x - y) % P for x, y in zip(a, b))
def sc(a, k): return tuple((k * x) % P for x in a)


def mul(a, b):
    c = [0] * (2 * DEG - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i + j] = (c[i + j] + x * y) % P
    for k in range(2 * DEG - 2, DEG - 1, -1):
        t = c[k]
        if t:
            for j in range(DEG):
                c[k - DEG + j] = (c[k - DEG + j] - t * MOD[j]) % P
    return tuple(c[:DEG])


def power(a, n):
    out = ONE
    while n:
        if n & 1:
            out = mul(out, a)
        a = mul(a, a)
        n >>= 1
    return out


def inv(a):
    if a == ZERO:
        raise ZeroDivisionError
    return power(a, Q - 2)


def const(x):
    return (x % P,) + (0,) * (DEG - 1)


def trim(a):
    while a and a[-1] == ZERO:
        a.pop()
    return a


def padd(a, b):
    out = [ZERO] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = add(a[i] if i < len(a) else ZERO,
                     b[i] if i < len(b) else ZERO)
    return trim(out)


def pneg(a):
    return trim([neg(x) for x in a])


def psub(a, b):
    return padd(a, pneg(b))


def pmul(a, b):
    if not a or not b:
        return []
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x != ZERO:
            for j, y in enumerate(b):
                if y != ZERO:
                    out[i + j] = add(out[i + j], mul(x, y))
    return trim(out)


def pdivmod(a, b):
    rem = a[:]
    b = trim(b[:])
    if not b:
        raise ZeroDivisionError
    q = [ZERO] * max(0, len(rem) - len(b) + 1)
    il = inv(b[-1])
    while len(rem) >= len(b):
        k = len(rem) - len(b)
        c = mul(rem[-1], il)
        q[k] = c
        for j, value in enumerate(b):
            rem[j + k] = sub(rem[j + k], mul(c, value))
        trim(rem)
    return trim(q), rem


def pgcd(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b:
        _, r = pdivmod(a, b)
        a, b = b, r
    if not a:
        return []
    il = inv(a[-1])
    return [mul(x, il) for x in a]


def ppowmod(a, n, modulus):
    out = [ONE]
    a = pdivmod(a, modulus)[1]
    while n:
        if n & 1:
            out = pdivmod(pmul(out, a), modulus)[1]
        a = pdivmod(pmul(a, a), modulus)[1]
        n >>= 1
    return trim(out)


def pderiv(a):
    return trim([sc(a[i], i) for i in range(1, len(a))])


def peval(a, x):
    out = ZERO
    for c in reversed(a):
        out = add(mul(out, x), c)
    return out


def verify_field():
    # Rabin criterion for degree six: x^q=x and gcd(x^(q^3)-x,f)=
    # gcd(x^(q^2)-x,f)=1 (prime divisors of six are two and three).
    x = [ZERO, ONE]
    modulus = [const(c) for c in MOD]
    assert ppowmod(x, Q, modulus) == pdivmod(x, modulus)[1]
    for prime in (2, 3):
        test = psub(ppowmod(x, P ** (DEG // prime), modulus), x)
        assert len(pgcd(modulus, test)) == 1


def random_poly(bound, rng):
    return trim([
        tuple(rng.randrange(P) for _ in range(DEG))
        for _ in range(bound)
    ])


def split_completely(poly, rng):
    """Cantor-Zassenhaus splitting over GF(19^6); all factors are linear."""
    poly = [mul(x, inv(poly[-1])) for x in poly]
    if len(poly) <= 1:
        return []
    if len(poly) == 2:
        return [neg(mul(poly[0], inv(poly[1])))]
    for _ in range(1000):
        h = random_poly(len(poly) - 1, rng)
        factor = pgcd(poly, h)
        if 1 < len(factor) < len(poly):
            quotient, rem = pdivmod(poly, factor)
            assert not rem
            return split_completely(factor, rng) + split_completely(quotient, rng)
        character = ppowmod(h, (Q - 1) // 2, poly)
        factor = pgcd(poly, psub(character, [ONE]))
        if 1 < len(factor) < len(poly):
            quotient, rem = pdivmod(poly, factor)
            assert not rem
            return split_completely(factor, rng) + split_completely(quotient, rng)
        factor = pgcd(poly, padd(character, [ONE]))
        if 1 < len(factor) < len(poly):
            quotient, rem = pdivmod(poly, factor)
            assert not rem
            return split_completely(factor, rng) + split_completely(quotient, rng)
    raise RuntimeError("Cantor-Zassenhaus failed")


verify_field()

# P0(Z)=4Z^17+5Z^2-Z+11. Its repeated roots are nine and thirteen.
P0 = [const(11), const(-1), const(5)] + [ZERO] * 14 + [const(4)]
P0d = pderiv(P0)
repeated = pgcd(P0, P0d)
assert len(repeated) == 3
squarefree, rem = pdivmod(P0, repeated)
assert not rem and len(squarefree) == 16
rng = random.Random(20261229)
roots = sorted(split_completely(squarefree, rng))
assert len(roots) == 15 and len(set(roots)) == 15
assert all(peval(P0, root) == ZERO for root in roots)
R9, R13, R1 = const(9), const(13), ONE
assert R9 in roots and R13 in roots and R1 in roots
rep_poly = pmul([neg(R9), ONE], [neg(R13), ONE])
assert len(pgcd(repeated, rep_poly)) == 3

choices = [ZERO] + roots
triples = []
for a, b, c in product(choices, repeat=3):
    if add(add(sc(a, 4), sc(b, -2)), neg(c)) == ONE:
        triples.append((a, b, c))
assert len(triples) == 16
repeated_tuples = [
    t for t in triples if any(x in (R9, R13) for x in t)
]
assert set(repeated_tuples) == {
    (ZERO, R9, ZERO), (R9, R13, R9), (R13, ZERO, R13)
}
simple_tuples = [
    t for t in triples if t not in repeated_tuples and t != (ONE, ONE, ONE)
]
assert len(simple_tuples) == 12
assert (ONE, ONE, ONE) in triples


# Quadratic homogeneous part of G=f(1)/19 from the binomial recurrence.
def taylor_G_quadratic():
    d = 5
    zero_exp = (0,) * d

    def cpoly(v):
        return {zero_exp: v % P} if v % P else {}

    def ap(a, b, k=1):
        out = a.copy()
        for e, v in b.items():
            out[e] = out.get(e, 0) + k * v
        return {e: v % P for e, v in out.items() if v % P}

    def mp(a, b):
        out = {}
        for e, v in a.items():
            for f, w in b.items():
                ex = tuple(x + y for x, y in zip(e, f))
                if sum(ex) <= 2:
                    out[ex] = (out.get(ex, 0) + v * w) % P
        return {e: v for e, v in out.items() if v}

    def pp(a, n):
        out = cpoly(1)
        for _ in range(n):
            out = mp(out, a)
        return out

    coeff = {0: cpoly(1)}
    G = cpoly(-1)
    for i, m in enumerate((2, 4, 10, 17, 18)):
        witness = cpoly(1)
        witness[tuple(1 if j == i else 0 for j in range(d))] = 1
        cm = {}
        for j, value in coeff.items():
            cm = ap(cm, mp(value, pp(witness, m - j)), -comb(m, j))
        coeff[m] = cm
        weight = (comb(20, m) - 20 * comb(19, m)) // 19
        G = ap(G, cm, weight)
    return {e: v % P for e, v in G.items() if sum(e) == 2 and v % P}


GQ = taylor_G_quadratic()


def eval_GQ(a, b, c):
    values = (a, b, c, ONE, ONE)
    out = ZERO
    for exponent, coeff in GQ.items():
        term = ONE
        for x, n in zip(values, exponent):
            term = mul(term, power(x, n))
        out = add(out, sc(term, coeff))
    return out


# P0, P1, P2 and derivatives in Z, with B4,B5 determined by (a,b,c).
def p0d(z):
    return add(add(sc(power(z, 16), 68), sc(z, 10)), const(-1))


def p0ddhalf(z):
    return add(sc(power(z, 15), 544), const(5))


assert p0d(ONE) != ZERO


def p1(z, a, b, c):
    B4 = add(add(sc(a, 6), sc(b, 4)), sc(c, 12))
    A = add(add(const(6), sc(z, -4)), power(z, 2))
    B = add(add(const(20), sc(z, -10)), power(z, 3))
    z17 = power(z, 17)
    return add(
        add(mul(B4, sub(A, sc(z17, 3))),
            sc(sub(B, sc(z17, 11)), 4)),
        sc(mul(z17, sub(z, ONE)), -15)
    )


def p1d(z, a, b, c):
    B4 = add(add(sc(a, 6), sc(b, 4)), sc(c, 12))
    Ader = add(sc(z, 2), const(-4))
    Bder = add(sc(power(z, 2), 3), const(-10))
    z16, z17 = power(z, 16), power(z, 17)
    term1 = mul(B4, sub(Ader, sc(z16, 51)))
    term2 = sc(sub(Bder, sc(z16, 187)), 4)
    term3 = add(sc(z16, 255), sc(z17, -270))
    return add(add(term1, term2), term3)


def p2(z, a, b, c):
    B4 = add(add(sc(a, 6), sc(b, 4)), sc(c, 12))
    B5 = add(add(sc(a, 16), sc(b, 13)), sc(c, 3))
    B = add(add(const(20), sc(z, -10)), power(z, 3))
    C = add(add(const(45), sc(z, -20)), power(z, 4))
    z17 = power(z, 17)
    coeff = add(sc(B4, -3), const(-29))
    return add(
        add(mul(B5, sub(B, sc(z17, 11))),
            sc(sub(C, sc(z17, 26)), 11)),
        mul(coeff, mul(z17, sub(z, ONE)))
    )


# All twelve simple-root tuples fail the second-order G equation.
for a, b, c in simple_tuples:
    deltas = []
    for z in (a, b, c):
        if z == ZERO:
            deltas.append(ZERO)
        else:
            derivative = p0d(z)
            assert derivative != ZERO
            deltas.append(neg(mul(p1(z, a, b, c), inv(derivative))))
    second = add(add(sc(deltas[0], 4), sc(deltas[1], -2)), neg(deltas[2]))
    second = add(second, eval_GQ(a, b, c))
    assert second != ZERO, (a, b, c)


def q_coeffs(r, a, b, c):
    return (p2(r, a, b, c), p1d(r, a, b, c), p0ddhalf(r))


def base_coeff(x):
    assert all(y == 0 for y in x[1:])
    return x[0]


patterns = [
    (ZERO, R9, ZERO, {9: (6, 13, 4)}, 14),
    (R9, R13, R9, {9: (15, 13, 4), 13: (2, 9, 6)}, 3),
    (R13, ZERO, R13, {13: (12, 9, 6)}, 2),
]
for a, b, c, expected_q, gq in patterns:
    assert base_coeff(eval_GQ(a, b, c)) == gq
    for r, expected in expected_q.items():
        root = R9 if r == 9 else R13
        assert tuple(base_coeff(x) for x in q_coeffs(root, a, b, c)) == expected


# Enumerate correction roots in GF(19^2), with X^2+6X+14 irreducible.
assert pow(18, 9, 19) == 18  # discriminant -1 is nonsquare.
Z2 = (0, 0)


def a2(x, y):
    return ((x[0] + y[0]) % 19, (x[1] + y[1]) % 19)


def m2(x, y):
    c0 = x[0] * y[0] % 19
    c1 = (x[0] * y[1] + x[1] * y[0]) % 19
    c2 = x[1] * y[1] % 19
    return ((c0 - 14 * c2) % 19, (c1 - 6 * c2) % 19)


def s2(x, k):
    return (x[0] * k % 19, x[1] * k % 19)


def qroots(coeffs):
    c0, c1, c2 = coeffs
    out = []
    for a0 in range(19):
        for a1 in range(19):
            x = (a0, a1)
            value = a2(a2((c2 % 19, 0), m2(x, x)),
                       a2((c1 % 19, 0), x))
            value = a2(value, (c0 % 19, 0))
            if value == Z2:
                out.append(x)
    return out


Q9a, Q9b = (6, 13, 4), (15, 13, 4)
Q13b, Q13c = (2, 9, 6), (12, 9, 6)
roots9a, roots9b = qroots(Q9a), qroots(Q9b)
roots13b, roots13c = qroots(Q13b), qroots(Q13c)
assert all(len(xs) == 2 for xs in (roots9a, roots9b, roots13b, roots13c))

# (0,9,0): -2V_b+14=0 has no root of Q9a.
assert all(a2(s2(v, -2), (14, 0)) != Z2 for v in roots9a)
# (9,13,9): 4V_a-2V_b-V_c+3=0 has no correction triple.
assert all(
    a2(a2(a2(s2(va, 4), s2(vb, -2)), s2(vc, -1)), (3, 0)) != Z2
    for va, vb, vc in product(roots9b, roots13b, roots9b)
)
# (13,0,13): 4V_a-V_c+2=0 has no correction pair.
assert all(
    a2(a2(s2(va, 4), s2(vc, -1)), (2, 0)) != Z2
    for va, vc in product(roots13c, repeat=2)
)

print("GF(19^6) modulus is irreducible; P0 squarefree part has 15 roots.")
print("The centroid equation has 16 triples: 12 simple, one rational, three repeated-root patterns.")
print("All 12 simple-root triples fail the second-order G equation.")
print("The three repeated-root patterns fail their GF(19^2) correction equations.")
