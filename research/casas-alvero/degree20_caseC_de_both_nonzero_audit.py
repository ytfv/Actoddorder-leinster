"""Independent exact audit of Case C, d/e of degree 17 over F_19."""
from itertools import product
from math import comb

P = 19
N = 17
QSIZE = P ** N
H_RAW = [11, 8] + [4] * 15 + [17]
assert len(H_RAW) == 18 and H_RAW[-1] == 17 % P
H = [x * pow(H_RAW[-1], -1, P) % P for x in H_RAW]
ZERO = (0,) * N
ONE = (1,) + (0,) * (N - 1)
R = (0, 1) + (0,) * (N - 2)


def add(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def sub(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def neg(a):
    return tuple((-x) % P for x in a)


def sc(a, k):
    return tuple((k * x) % P for x in a)


def mul(a, b):
    c = [0] * (2 * N - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i + j] = (c[i + j] + x * y) % P
    for k in range(2 * N - 2, N - 1, -1):
        t = c[k]
        if t:
            for j in range(N):
                c[k - N + j] = (c[k - N + j] - t * H[j]) % P
    return tuple(c[:N])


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
    return power(a, QSIZE - 2)


def cst(x):
    return (x % P,) + (0,) * (N - 1)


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
    assert b
    q = [ZERO] * max(0, len(rem) - len(b) + 1)
    il = ONE if b[-1] == ONE else inv(b[-1])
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


# Rabin irreducibility test for h over F_19 (degree 17 is prime).
assert power(R, QSIZE) == R


def modpoly_sub(a, b):
    out = [0] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = ((a[i] if i < len(a) else 0)
                  - (b[i] if i < len(b) else 0)) % P
    while out and out[-1] == 0:
        out.pop()
    return out


def modpoly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    while out and out[-1] == 0:
        out.pop()
    return out


def modpoly_rem(a, b):
    a = a[:]
    invlead = pow(b[-1], -1, P)
    while len(a) >= len(b):
        k = len(a) - len(b)
        t = a[-1] * invlead % P
        for j, value in enumerate(b):
            a[k + j] = (a[k + j] - t * value) % P
        while a and a[-1] == 0:
            a.pop()
    return a


def modpoly_gcd(a, b):
    while b:
        a, b = b, modpoly_rem(a, b)
    return a


def modpoly_powmod(a, n, modulus):
    out = [1]
    while n:
        if n & 1:
            out = modpoly_rem(modpoly_mul(out, a), modulus)
        a = modpoly_rem(modpoly_mul(a, a), modulus)
        n >>= 1
    return out


h = H[:]
x = [0, 1]
assert len(modpoly_gcd(h, modpoly_sub(modpoly_powmod(x, 19, h), x))) == 1

# R(r)=-2r^18+6r^17+4r^2+3r+8 vanishes, and factors (r-1)h.
Rpoly = [8, 3, 4] + [0] * 14 + [6, -2]
Rval = add(add(add(add(cst(8), sc(R, 3)), sc(power(R, 2), 4)),
               sc(power(R, 17), 6)), sc(power(R, 18), -2))
assert Rval == ZERO
prod_h = [0] * (len(H_RAW) + 1)
for i, value in enumerate(H_RAW):
    prod_h[i] = (prod_h[i] - value) % P
    prod_h[i + 1] = (prod_h[i + 1] + value) % P
assert prod_h == [x % P for x in Rpoly]

# Pnorm(Z)=(6-2r)Z^17+5Z^2-rZ+8+3r.
u = tuple([10, 10, 13, 18, 12, 14, 3, 17, 7, 11, 5, 1, 8, 2, 9, 14, 4])
v = tuple([7, 13, 13, 0, 12, 5, 5, 0, 4, 14, 5, 13, 13, 9, 10, 7, 16])
lead = sub(cst(6), sc(R, 2))
Pnorm = [add(cst(8), sc(R, 3)), neg(R), sc(ONE, 5)] + [ZERO] * 14 + [lead]
assert len(Pnorm) == 18
for root in (ONE, R, u, v):
    assert peval(Pnorm, root) == ZERO

Pmon = [mul(c, inv(lead)) for c in Pnorm]
assert len(pgcd(Pmon, pderiv(Pmon))) == 1
Pnorm_derivative = pderiv(Pnorm)
assert all(peval(Pnorm_derivative, root) != ZERO for root in (ONE, R, u, v))

# Independently expand G=f(1)/19 to quadratic order in the five witness
# shifts and verify its restriction a=b=c=d=W, e=t is 11W^2+16Wt+11t^2.
def taylor_G_quadratic_caseC():
    d = 5
    zero_exp = (0,) * d
    def const(value):
        return {zero_exp: value % P} if value % P else {}
    def addp(a, b, scale=1):
        out = a.copy()
        for exponent, value in b.items():
            out[exponent] = out.get(exponent, 0) + scale * value
        return {e: v % P for e, v in out.items() if v % P}
    def mulp(a, b):
        out = {}
        for e, x in a.items():
            for f, y in b.items():
                exponent = tuple(i + j for i, j in zip(e, f))
                if sum(exponent) <= 2:
                    out[exponent] = (out.get(exponent, 0) + x * y) % P
        return {e: v for e, v in out.items() if v}
    def powp(a, n):
        out = const(1)
        for _ in range(n):
            out = mulp(out, a)
        return out
    coeff = {0: const(1)}
    G = const(-1)
    for i, m in enumerate((2, 4, 10, 17, 18)):
        witness = const(1)
        witness[tuple(1 if j == i else 0 for j in range(d))] = 1
        current = {}
        for j, value in coeff.items():
            current = addp(current, mulp(value, powp(witness, m-j)), -comb(m,j))
        coeff[m] = current
        weight = (comb(20,m)-20*comb(19,m))//19
        G = addp(G, current, weight)
    restricted = {}
    for exponent, value in G.items():
        if sum(exponent) == 2:
            key = (sum(exponent[:4]), exponent[4])
            restricted[key] = (restricted.get(key, 0) + value) % P
    assert {k:v for k,v in restricted.items() if v} == {
        (2,0):11, (1,1):16, (0,2):11
    }

taylor_G_quadratic_caseC()


def linear_factor(root):
    return [neg(root), ONE]


f4 = [ONE]
for root in (ONE, R, u, v):
    f4 = pmul(f4, linear_factor(root))
quot, rem = pdivmod(Pmon, f4)
assert not rem and len(quot) == 14
Q13 = quot

# Q13 divides X^(q^13)-X and has no factor dividing X^q-X. Since 13 is
# prime, these two checks prove Q13 irreducible over K=F_(19^17).
q13 = QSIZE ** 13
Xpoly = [ZERO, ONE]
assert ppowmod(Xpoly, q13, Q13) == pdivmod(Xpoly, Q13)[1]
assert len(pgcd(Q13, psub(ppowmod(Xpoly, QSIZE, Q13), Xpoly))) == 1

# The degree-13 Frobenius cyclotomic polynomial is irreducible over K:
# ord_13(19^17)=ord_13(2)=12. No nonempty subset of (4,-2,-1)
# sums to zero, which rules out a sparse relation involving Q13-conjugates.
assert pow(19, 17, 13) == 2
assert all(pow(2, k, 13) != 1 for k in (1, 2, 3, 4, 6))
assert pow(2, 12, 13) == 1
for mask in range(1, 1 << 3):
    subset_sum = sum(c for i, c in enumerate((4, -2, -1))
                     if (mask >> i) & 1)
    assert subset_sum % P != 0

# Enumerate the four K-roots plus zero in the linear centroid equation.
choices = [ZERO, ONE, R, u, v]
solutions = []
for a, b, c in product(choices, repeat=3):
    lhs = add(add(sc(a, 4), sc(b, -2)), neg(c))
    if lhs == R:
        solutions.append((a, b, c))
assert solutions == [(R, R, R)]

# The quadratic obstruction is nonzero in K (a nonzero degree-2 polynomial
# cannot vanish at r of degree 17).
quad = add(add(sc(mul(R, R), 11), sc(R, 16)), cst(11))
assert quad != ZERO

print("h is irreducible of degree 17 over F_19; R(r)=0 verified.")
print("Pnorm is squarefree and has K-roots 1,r,u,v.")
print("The residual degree-13 factor is irreducible over K by Frobenius.")
print("Among 125 triples from {0,1,r,u,v}^3, only (r,r,r) satisfies 4a-2b-c=r.")
print("The final quadratic obstruction 11r^2+16r+11 is nonzero.")
