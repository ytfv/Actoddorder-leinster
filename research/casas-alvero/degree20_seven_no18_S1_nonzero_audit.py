"""Exact finite-field check for the nonzero-a first-order branch of S1.

The script verifies the residue field, simple roots, centroid fibre, and
all 99,144 quadratic residuals. It does NOT itself construct the common
integral local root polynomial needed to identify actual Hensel lifts.
Thus the characteristic-zero exclusion remains conditional on the bridge
documented in degree20_seven_no18_S1_hensel_bridge.md.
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

# The normalized nonzero-residue equation is Z^17+Z-2=0.
P0 = [const(-2), ONE] + [ZERO] * 15 + [ONE]
rng = random.Random(20261229)
roots = sorted(split_completely(P0, rng))
assert len(roots) == 17 and len(set(roots)) == 17
assert all(add(add(power(r, 17), r), const(-2)) == ZERO for r in roots)
assert all(add(sc(power(r, 16), 17), ONE) != ZERO for r in roots)
choices = [ZERO] + roots

# The verified linear centroid equation is 14a+12c+12d=0.
triples = []
for a, c, d in product(choices, repeat=3):
    if add(add(sc(a, 14), sc(c, 12)), sc(d, 12)) == ZERO:
        triples.append((a, c, d))
assert len(triples) == 18 and all(a == c == d for a, c, d in triples)

# Compute G=f(1)/19 through degree two for all six variables in support order.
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
SUPPORT = (3, 4, 10, 12, 14, 15)
for i, m in enumerate(SUPPORT):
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
assert G1 == {
    (1, 0, 0, 0, 0, 0): 14,
    (0, 0, 1, 0, 0, 0): 12,
    (0, 0, 0, 1, 0, 0): 12,
}

# The exact recurrence gives the quadratic homogeneous part
# G2(a,b,c,d,e,f).  In particular the correction-sensitive linear
# coefficients are (14,0,12,12,0,0) modulo 19.
expected_G2 = {
    (2, 0, 0, 0, 0, 0): 14,
    (0, 2, 0, 0, 0, 0): 8,
    (1, 1, 0, 0, 0, 0): 3,
    (0, 0, 2, 0, 0, 0): 1,
    (1, 0, 1, 0, 0, 0): 11,
    (1, 0, 0, 1, 0, 0): 16,
    (0, 0, 1, 1, 0, 0): 2,
    (0, 0, 0, 0, 0, 2): 1,
    (0, 0, 0, 0, 1, 1): 17,
}
assert G2 == expected_G2
assert G1 == {
    (1, 0, 0, 0, 0, 0): 14,
    (0, 0, 1, 0, 0, 0): 12,
    (0, 0, 0, 1, 0, 0): 12,
}
assert (14 + 12 + 12) % P == 0

# For a nonzero first coordinate, the centroid fibre above forces
# a=c=d=u.  The corresponding nonzero root u of Z^17+Z-2 is simple,
# so Hensel uniqueness makes the three actual witness shifts exactly
# equal, not merely equal modulo the uniformizer.  Hence their linear
# G-contribution has coefficient divisible by 19; the other linear
# coefficients (b,e,f) are also divisible by 19.  No first Hensel
# correction can contribute at order pi^2 on this branch.
#
# No two-distinct-residue condition is imposed: b,e,f may each be any
# of the 18 possible residues.  This keeps possible zero-residue lifts in
# the search instead of silently discarding them.
products = {(i, j): mul(choices[i], choices[j])
            for i in range(18) for j in range(18)}
quadratic_terms = []
for exponent, coefficient in G2.items():
    ids = []
    for i, n in enumerate(exponent):
        ids.extend([i] * n)
    assert len(ids) == 2
    quadratic_terms.append((ids[0], ids[1], coefficient))


def evaluate_G2(indices):
    out = ZERO
    for i, j, coefficient in quadratic_terms:
        out = add(out, sc(products[(indices[i], indices[j])], coefficient))
    return out


checked = 0
for iu in range(1, 18):  # a=c=d is a nonzero simple residue u
    u = choices[iu]
    for ib, b in enumerate(choices):
        for ie, e in enumerate(choices):
            for iff, f in enumerate(choices):
                indices = (iu, ib, iu, iu, ie, iff)
                assert evaluate_G2(indices) != ZERO
                checked += 1

assert checked == 17 * (18 ** 3) == 99144

# Conditional leading-term check for the a=0 branch.  If a zero residue
# is shown by the exact double-root factor to be the normalized root itself,
# the two-value certificate forces b,e,f to contain at least two distinct
# nonzero residues.  Exhaust that remaining fibre separately; this is only
# a raw G2 check until the zero-residue lifting lemma is established.
zero_branch_checked = 0
for ib, b in enumerate(choices):
    for ie, e in enumerate(choices):
        for iff, f in enumerate(choices):
            distinct_nonzero = {
                choices[k] for k in (ib, ie, iff) if choices[k] != ZERO
            }
            if len(distinct_nonzero) < 2:
                continue
            indices = (0, ib, 0, 0, ie, iff)
            assert evaluate_G2(indices) != ZERO
            zero_branch_checked += 1
assert zero_branch_checked == 5712

print("GF(19^14) is a field; Z^17+Z-2 has 17 distinct simple nonzero roots.")
print("The full first-order centroid fibre is a=c=d; the a!=0 part has 99,144 assignments.")
print("Conditional only: if a,c,d are roots of one integral local polynomial")
print("reducing to Z^17+Z-2, simple-root Hensel uniqueness identifies their lifts.")
print("Under that missing bridge, the combined linear term is 19-divisible;")
print("all 99,144 quadratic G2 values are nonzero.")
print("Conditional a=0 G2 check: all 5,712 assignments with two distinct nonzero b,e,f have nonzero G2.")
print("The zero-residue lifting lemma is still required before this conditional check excludes a=0.")
