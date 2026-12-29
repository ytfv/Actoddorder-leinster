#!/usr/bin/env python3
"""Independent standard-library audit of the local degree-4/5 F_19 reductions.

These are the small-degree CA exclusions used in the degree-20 six-support
exceptional-shift branches.  The degree-4 case is checked by a direct gcd.
For degree 5, the normalized three-support witness system is eliminated by
splitting its squarefree y-polynomial into F_19 and one irreducible quadratic
factor, then taking gcds in x over each residue field.
"""
from math import comb

P = 19


def trim(a):
    while a and a[-1] % P == 0:
        a.pop()
    return [x % P for x in a]


def padd(a, b):
    return trim([
        ((a[i] if i < len(a) else 0) +
         (b[i] if i < len(b) else 0)) % P
        for i in range(max(len(a), len(b)))
    ])


def pscale(a, c):
    return trim([(c * x) % P for x in a])


def pmul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return trim(out)


def pdivrem(a, b):
    a, b = trim(a[:]), trim(b[:])
    assert b
    inv = pow(b[-1], -1, P)
    q = [0] * max(0, len(a) - len(b) + 1)
    while a and len(a) >= len(b):
        k = len(a) - len(b)
        t = a[-1] * inv % P
        q[k] = t
        for j, v in enumerate(b):
            a[k + j] = (a[k + j] - t * v) % P
        trim(a)
    return trim(q), a


def pgcd(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b:
        a, b = b, pdivrem(a, b)[1]
    if a:
        a = pscale(a, pow(a[-1], -1, P))
    return a


def pderiv(a):
    return trim([i * a[i] for i in range(1, len(a))])


def pmonic(a):
    return pscale(a, pow(a[-1], -1, P)) if a else []


def verify_degree_four():
    # Normalize the order-one witness to 1.  f(1)=f^[1](1)=0 gives
    # f=X^4-3X^2+2X, while f^[2]=6X^2-3.
    f = [0, 2, -3, 0, 1]
    second_hasse = [-3, 0, 6]
    assert sum(f) % P == 0
    assert sum(i * f[i] for i in range(1, len(f))) % P == 0
    assert pgcd(f, second_hasse) == [1]


def kadd(a, b):
    return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)


def kneg(a):
    return ((-a[0]) % P, (-a[1]) % P)


def ksub(a, b):
    return kadd(a, kneg(b))


def kscale(c, a):
    return (c * a[0] % P, c * a[1] % P)


def kmul(a, b):
    # K=F_19[Y]/(Y^2-5Y-3), so Y^2=5Y+3.
    ac = a[0] * b[0]
    cross = a[0] * b[1] + a[1] * b[0]
    bb = a[1] * b[1]
    return ((ac + 3 * bb) % P, (cross + 5 * bb) % P)


def kpow(a, n):
    out = (1, 0)
    while n:
        if n & 1:
            out = kmul(out, a)
        a = kmul(a, a)
        n >>= 1
    return out


def kinv(a):
    assert a != (0, 0)
    return kpow(a, P * P - 2)


def kpolytrim(a):
    while a and a[-1] == (0, 0):
        a.pop()
    return a


def kpolyrem(a, b):
    a, b = kpolytrim(a[:]), kpolytrim(b[:])
    inv = kinv(b[-1])
    while a and len(a) >= len(b):
        k = len(a) - len(b)
        t = kmul(a[-1], inv)
        for j, v in enumerate(b):
            a[k + j] = ksub(a[k + j], kmul(t, v))
        kpolytrim(a)
    return a


def kpolygcd(a, b):
    a, b = kpolytrim(a[:]), kpolytrim(b[:])
    while b:
        a, b = b, kpolyrem(a, b)
    if a:
        inv = kinv(a[-1])
        a = [kmul(x, inv) for x in a]
    return a


def verify_degree_five():
    # Support {2,3,4}, with the order-one witness normalized to 1.
    n, a, b, c = 5, 2, 3, 4
    A, B, C = comb(n, a) % P, comb(n, b) % P, comb(n, c) % P
    K, L, M = comb(b, a) % P, comb(c, a) % P, comb(c, b) % P
    D, E = (C * L - A) % P, (B - C * M) % P

    # Elimination equations D_0(Y) X^a=R(Y), F_Y(Y)=0.
    D0 = trim([D, E * K])
    R = trim([C - 1] + [0] * (b - 1) + [E])
    L0 = trim([P - 1] + [0] * (b - 1) + [B, 1 - B])
    L1 = trim([A, -B * K, B * K - A])
    Fy = padd(pmul(L0, D0), pmul(L1, R))

    assert D0 == [1, 8]
    assert R == [4, 0, 0, 9]
    assert pgcd(D0, R) == [1]
    assert Fy == [1, 5, 4, 5, 10, 13]

    # The squarefree radical is (Y-1)(Y^2-5Y-3).
    repeated = pgcd(Fy, pderiv(Fy))
    radical = pmonic(pdivrem(Fy, repeated)[0])
    assert repeated == [1, 17, 1]
    assert radical == [3, 2, 13, 1]
    assert pmul([P - 1, 1], [P - 3, P - 5, 1]) == radical
    assert all((y * y - 5 * y - 3) % P for y in range(P))

    # Over the linear component Y=1, gcd_X(D_0 X^2-R,Q)=1.
    y = 1
    d0 = (1 + 8 * y) % P
    r = (4 + 9 * pow(y, 3, P)) % P
    v0 = (-pow(y, 3, P) * d0 + 3 * y * r) % P
    x_poly = [(-r) % P, 0, d0]
    q_poly = [
        (-d0 - 10 * v0) % P,
        (10 * v0) % P,
        (10 * d0) % P,
        0,
        (-9 * d0) % P,
    ]
    assert pgcd(x_poly, q_poly) == [1]

    # Over the irreducible quadratic component, work in F_19^2.
    one, Y = (1, 0), (0, 1)
    y2, y3 = kmul(Y, Y), kmul(kmul(Y, Y), Y)
    d0 = kadd(one, kscale(8, Y))
    r = kadd((4, 0), kscale(9, y3))
    v0 = kadd(kneg(kmul(y3, d0)), kscale(3, kmul(Y, r)))
    x_poly = [kneg(r), (0, 0), d0]
    q_poly = [
        ksub(kneg(d0), kscale(10, v0)),
        kscale(10, v0),
        kscale(10, d0),
        (0, 0),
        kscale(-9, d0),
    ]
    assert kpolygcd(x_poly, q_poly) == [one]


def main():
    verify_degree_four()
    verify_degree_five()
    print("degree 4: normalized parent/second-Hasse gcd is 1 over F_19")
    print("degree 5: squarefree y-radical is (Y-1)(Y^2-5Y-3)")
    print("degree 5: x-gcd is 1 over both F_19 and F_19^2 components")
    print("Both local small-degree certificates independently verified.")


if __name__ == "__main__":
    main()
