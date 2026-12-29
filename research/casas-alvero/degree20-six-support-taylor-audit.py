#!/usr/bin/env python3
"""Independent exact Taylor audit of the four degree-20 six-support hard cases.

All polynomial arithmetic is over Z, truncated only by total degree <= 3.
The final comparison is modulo 19. Variables a,b,c,d,e correspond to the
five support indices below 19, in increasing order.
"""
from math import comb

P = 19
DEGREE = 3
CASES = {
    (2, 4, 10, 12, 18, 19): {
        "G_linear": (9, 11, 17, 17, 3),
        "A2": {(0,0,0,0,1):16, (0,0,0,0,2):15,
               (1,0,0,0,1):17, (0,1,0,0,1):12,
               (0,0,1,0,1):7, (0,0,0,1,1):16},
        "A3_constant": 1, "A3_linear": (7, 15, 4, 1, 0),
        "A4_constant": 7,
    },
    (3, 4, 10, 13, 18, 19): {
        "G_linear": (9, 0, 3, 9, 17),
        "A2": {(0,0,0,0,1):2, (0,0,0,0,2):1,
               (1,0,0,0,1):15, (0,0,1,0,1):4,
               (0,0,0,1,1):13},
        "A3_constant": 12, "A3_linear": (14, 0, 5, 2, 0),
        "A4_constant": 3,
    },
    (2, 4, 10, 17, 18, 19): {
        "G_linear": (4, 17, 18, 18, 0),
        "A2": {(0,0,0,0,2):8, (0,0,0,1,1):3},
        "A3": {(0,0,0,1,0):18},
        "A4_constant": 5,
    },
    (4, 10, 16, 17, 18, 19): {
        "G_linear": (18, 2, 18, 0, 0),
        "A2": {(0,0,0,0,3):2, (0,0,1,0,2):13,
               (0,0,0,2,1):13, (0,0,1,1,1):12},
        "A3": {(0,0,0,2,0):2, (0,0,1,1,0):15},
        "A4": {(0,0,1,0,0):1},
        "A5_constant": 15,
    },
}

def add(f, g, scale=1):
    out = dict(f)
    for e, v in g.items():
        out[e] = out.get(e, 0) + scale * v
    return {e:v for e,v in out.items() if v}

def mul(f, g):
    out = {}
    for e, v in f.items():
        for q, w in g.items():
            r = tuple(x+y for x,y in zip(e,q))
            if sum(r) <= DEGREE:
                out[r] = out.get(r,0) + v*w
    return {e:v for e,v in out.items() if v}

def power(f, n, zero):
    out = {zero:1}
    for _ in range(n):
        out = mul(out,f)
    return out

def build(support):
    indices = tuple(m for m in support if m < 19)
    d = len(indices)
    zero = (0,)*d
    coeff = {0:{zero:1}}
    for i,m in enumerate(indices):
        witness = {zero:1}
        unit = tuple(int(j==i) for j in range(d))
        witness[unit] = 1
        current = {}
        for j, cj in coeff.items():
            current = add(current, mul(cj, power(witness,m-j,zero)),
                          -comb(m,j))
        coeff[m] = current

    G = {zero:-1}
    for m, cm in coeff.items():
        if m:
            weight = (comb(20,m)-20*comb(19,m))//19
            G = add(G,cm,weight)

    A = {}
    for k in range(2,6):
        scale = comb(20,k)//19
        value = {}
        for m, cm in coeff.items():
            if m <= 20-k:
                value = add(value,cm,scale*comb(20-k,m))
        A[k] = value
    return indices,G,A

def mod_poly(poly):
    return {e:v%P for e,v in poly.items() if v%P}

def linear(poly,d):
    return tuple(poly.get(tuple(int(i==j) for i in range(d)),0)%P
                 for j in range(d))

def assert_truncation(actual, expected, max_degree, label):
    actual = {
        e:v%P for e,v in actual.items()
        if sum(e) <= max_degree and v%P
    }
    expected = {e:v%P for e,v in expected.items() if v%P}
    assert actual == expected, (
        f"{label}: exact truncation mismatch\\n"
        f"actual={actual}\\nexpected={expected}"
    )

def main():
    zero_exp = (0,0,0,0,0)
    for support, expected in CASES.items():
        indices,G,A = build(support)
        d=len(indices)
        expected_G = {zero_exp:0}
        for i,value in enumerate(expected["G_linear"]):
            if value:
                e=tuple(int(j==i) for j in range(d))
                expected_G[e]=value
        assert_truncation(G,expected_G,1,(support,"G"))

        if "A2" in expected:
            cutoff=max(sum(e) for e in expected["A2"])
            assert_truncation(A[2],expected["A2"],cutoff,(support,"A2"))

        if "A3" in expected:
            expected_A3=expected["A3"]
            cutoff=max(sum(e) for e in expected_A3)
        else:
            expected_A3={}
            if "A3_constant" in expected and expected["A3_constant"]:
                expected_A3[zero_exp]=expected["A3_constant"]
            if "A3_linear" in expected:
                for i,value in enumerate(expected["A3_linear"]):
                    if value:
                        expected_A3[tuple(int(j==i) for j in range(d))]=value
            cutoff=1
        if expected_A3:
            assert_truncation(A[3],expected_A3,cutoff,(support,"A3"))

        if "A4" in expected:
            expected_A4=expected["A4"]
            cutoff=max(sum(e) for e in expected_A4)
            assert_truncation(A[4],expected_A4,cutoff,(support,"A4"))
        elif "A4_constant" in expected:
            expected_A4={zero_exp:expected["A4_constant"]}
            assert_truncation(A[4],expected_A4,0,(support,"A4"))

        if "A5_constant" in expected:
            assert_truncation(A[5],{zero_exp:expected["A5_constant"]},
                              0,(support,"A5"))
        print(f"verified mod {P}: support {support}")
        print(f"  G linear = {expected['G_linear']}")
        for k in range(2,6):
            if k in A:
                terms=mod_poly(A[k])
                if terms:
                    print(f"  A{k}: {terms}")
    print("All four exact Taylor audits passed.")

if __name__ == "__main__":
    main()
