from math import comb
from size5_leading_residues import (
    CANDIDATES, ZERO, ONE, MU17, P,
    add_field, scale_field, mul_field, first_order_data,
    enumerate_leading_residues, canonical_partition,
)


def trim_poly(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def sub_poly(a, b):
    n = max(len(a), len(b))
    return trim_poly([(a[i] if i < len(a) else 0) -
                      (b[i] if i < len(b) else 0) for i in range(n)])


def mul_poly(a, b):
    if not a or not b:
        return []
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] = (c[i+j] + x*y) % P
    return trim_poly(c)


def divrem_poly(a, b):
    a, b = trim_poly(a), trim_poly(b)
    if not b:
        raise ZeroDivisionError
    inv = pow(b[-1], -1, P)
    while a and len(a) >= len(b):
        shift = len(a)-len(b)
        q = a[-1]*inv % P
        for i, x in enumerate(b):
            a[i+shift] = (a[i+shift]-q*x) % P
        a = trim_poly(a)
    return a


def gcd_poly(a, b):
    a, b = trim_poly(a), trim_poly(b)
    while b:
        a, b = b, divrem_poly(a, b)
    if not a:
        return []
    inv = pow(a[-1], -1, P)
    return trim_poly([x*inv for x in a])


def poly_add(a, b, scale=1):
    h = a.copy()
    for e, v in b.items():
        h[e] = h.get(e, 0) + scale*v
    return {e:v for e,v in h.items() if v}


def poly_mul(a, b):
    h = {}
    for e, v in a.items():
        for f, w in b.items():
            g = tuple(x+y for x,y in zip(e,f))
            if sum(g) <= 2:
                h[g] = h.get(g,0) + v*w
    return {e:v for e,v in h.items() if v}


def poly_pow(a, n, zero):
    h = {zero:1}
    for _ in range(n):
        h = poly_mul(h,a)
    return h


def taylor_G(U, labels):
    d = max(labels)
    zero = (0,)*d
    def constant(c):
        return {zero:c} if c else {}
    c = {0:constant(1)}
    G = constant(-1)
    for m, label in zip(U, labels):
        y = constant(1)
        if label:
            e = tuple(int(i == label-1) for i in range(d))
            y[e] = 1
        h = {}
        for j, v in c.items():
            h = poly_add(h, poly_mul(v, poly_pow(y,m-j,zero)),
                         -comb(m,j))
        c[m] = h
        W = (comb(20,m)-20*comb(19,m))//19
        G = poly_add(G,h,W)
    return {e:v%P for e,v in G.items() if v%P}


def main():
    # The two supports with no leading-residue assignments are excluded
    # at first order.
    for U in CANDIDATES[3:]:
        grad, h0 = first_order_data(U)
        assert h0 != 0
        assert not enumerate_leading_residues(grad)

    # U=(3,10,16,17): forced pattern (1,0,1,2).
    U1 = CANDIDATES[1]
    G1 = taylor_G(U1,[1,0,1,2])
    assert G1 == {(2,0):12,(1,1):14,(0,2):12}
    # gcd(x^17-1, 12+14*x+12*x^2) = x-1.
    assert gcd_poly([18]+[0]*16+[1],[12,14,12]) == [18,1]

    # U=(4,5,10,17): forced pattern (1,2,0,1).
    U2 = CANDIDATES[2]
    G2 = taylor_G(U2,[1,2,0,1])
    assert G2 == {(2,0):2}
    assert G2[(2,0)] != 0

    print("Excluded at first order:", CANDIDATES[3], CANDIDATES[4])
    print("Excluded at second order:", U1, U2)
    print("Remaining five-support case:", CANDIDATES[0])


if __name__ == "__main__":
    main()
