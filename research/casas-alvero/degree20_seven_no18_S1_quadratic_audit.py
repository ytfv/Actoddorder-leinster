"""Exploratory GF(19^14) calculation for no-index-18 seven-support S1.

NOT a valid exclusion certificate. The reduction to b=f=0 used below
depends on truncated support-index derivative equations that are not
independent constraints once the normalized coefficient recurrence is used.
See degree20_seven_support_checkpoint.md. This script is intentionally
excluded from CI and its output must not be cited as a theorem.
"""
from itertools import product
import random
from math import comb

P, DEG = 19, 14
Q = P ** DEG
MOD = (8, 8, 14, 17, 4, 14, 14, 12, 11, 9, 12, 12, 0, 13, 1)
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
    assert a != ZERO
    return power(a, Q - 2)


def const(x): return (x % P,) + (0,) * (DEG - 1)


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


def pneg(a): return trim([neg(x) for x in a])
def psub(a, b): return padd(a, pneg(b))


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
    assert b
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


def random_poly(bound, rng):
    return trim([tuple(rng.randrange(P) for _ in range(DEG)) for _ in range(bound)])


def split_completely(poly, rng):
    poly = [mul(x, inv(poly[-1])) for x in poly]
    if len(poly) == 2:
        return [neg(mul(poly[0], inv(poly[1])))]
    for _ in range(500):
        h = random_poly(len(poly) - 1, rng)
        factor = pgcd(poly, h)
        if 1 < len(factor) < len(poly):
            quotient, rem = pdivmod(poly, factor)
            assert not rem
            return split_completely(factor, rng) + split_completely(quotient, rng)
        character = ppowmod(h, (Q - 1) // 2, poly)
        for test in (psub(character, [ONE]), padd(character, [ONE])):
            factor = pgcd(poly, test)
            if 1 < len(factor) < len(poly):
                quotient, rem = pdivmod(poly, factor)
                assert not rem
                return split_completely(factor, rng) + split_completely(quotient, rng)
    raise RuntimeError("Cantor-Zassenhaus failed")


# Rabin irreducibility test for the degree-14 modulus (prime divisors 2,7).
x = [ZERO, ONE]
modulus = [const(c) for c in MOD]
assert ppowmod(x, Q, modulus) == pdivmod(x, modulus)[1]
for prime in (2, 7):
    test = psub(ppowmod(x, P ** (DEG // prime), modulus), x)
    assert len(pgcd(modulus, test)) == 1

# The normalized root polynomial for S1 is Z^17+Z-2.
P0 = [const(-2), ONE] + [ZERO] * 15 + [ONE]
rng = random.Random(20261229)
roots = sorted(split_completely(P0, rng))
assert len(roots) == 17 and len(set(roots)) == 17
assert all(add(add(power(r, 17), r), const(-2)) == ZERO for r in roots)
assert all(add(sc(power(r, 16), 17), ONE) != ZERO for r in roots)

# If a is a root, P0(2a)=18-8a. Its vanishing would force a=7,
# but 7 is not a root. Thus b=f=0 in the two derivative initial forms.
assert add(add(power(const(7), 17), const(7)), const(-2)) != ZERO
root_set = set(roots)
assert all(sc(a, 2) not in root_set for a in roots)

# Enumerate 14a+12c+12d=0 in {0} U roots. Only a=c=d occurs.
choices = [ZERO] + roots
triples = []
for a, c, d in product(choices, repeat=3):
    if add(add(sc(a, 14), sc(c, 12)), sc(d, 12)) == ZERO:
        triples.append((a, c, d))
assert len(triples) == 18
assert all(a == c == d for a, c, d in triples)

# Build the quadratic homogeneous part of G=f(1)/19 from the exact
# normalized coefficient recurrence for support (3,4,10,12,14,15).
DIM = 6
ZERO_EXP = (0,) * DIM


def cpoly(v): return {ZERO_EXP: v % P} if v % P else {}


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
S = (3, 4, 10, 12, 14, 15)
for i, m in enumerate(S):
    witness = cpoly(1)
    witness[tuple(1 if j == i else 0 for j in range(DIM))] = 1
    current = {}
    for j, value in coeff.items():
        current = ap(current, mp(value, pp(witness, m - j)), -comb(m, j))
    coeff[m] = current
    weight = (comb(20, m) - 20 * comb(19, m)) // 19
    G = ap(G, current, weight)

G1 = {e: v % P for e, v in G.items() if sum(e) == 1 and v % P}
G2 = {e: v % P for e, v in G.items() if sum(e) == 2 and v % P}
expected_G1 = {
    (1, 0, 0, 0, 0, 0): 14,
    (0, 0, 1, 0, 0, 0): 12,
    (0, 0, 0, 1, 0, 0): 12,
}
assert G1 == expected_G1


def eval_poly(poly, values):
    out = ZERO
    for exponent, coefficient in poly.items():
        term = const(coefficient)
        for value, n in zip(values, exponent):
            term = mul(term, power(value, n))
        out = add(out, term)
    return out


# The all-zero triple is incompatible with at least two distinct non-1
# witnesses (only e can be nonzero). Hence a=c=d=u!=0 and e=v!=u.
checks = 0
for u in roots:
    for v in roots:
        if v == u:
            continue
        residue_vector = (u, ZERO, u, u, v, ZERO)
        assert eval_poly(G2, residue_vector) != ZERO
        checks += 1
assert checks == 17 * 16

print("GF(19^14) modulus is irreducible; Z^17+Z-2 has 17 simple roots.")
print("The derivative initial forms force b=f=0; the centroid equation forces a=c=d.")
print("The all-zero triple is ruled out by the two-distinct-witness condition.")
print("All 272 remaining (u,v), u!=v, have nonzero quadratic G obstruction.")
