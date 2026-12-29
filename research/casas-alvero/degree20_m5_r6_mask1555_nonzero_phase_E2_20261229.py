#!/usr/bin/env python3
"""Exact p=19 E2 exclusion for the nonzero-active branch of M=5, r=6, J=1555.

No third-party packages are required.  Arithmetic is exact over Z and F_19.
The finite-field check takes place in F_19[u,v]/(h3(u),h5(v)) ~= F_(19^15).
"""
from itertools import product
from math import comb

P = 19
FREE = (7, 8, 10, 11, 12, 13, 16, 17, 18)
MARKED = tuple(i for i in range(5, 19) if i not in FREE)

# Sparse homogeneous polynomials in the nine alpha_i, truncated at total
# degree two.  A dictionary key is the nine-component exponent tuple.
ZERO_EXP = (0,) * len(FREE)
POS = {i: k for k, i in enumerate(FREE)}


def p_add(a, b, scale=1):
    out = dict(a)
    for e, c in b.items():
        v = out.get(e, 0) + scale * c
        if v:
            out[e] = v
        else:
            out.pop(e, None)
    return out


def p_scale(a, k):
    return {e: v * k for e, v in a.items() if v * k}


def p_mul(a, b):
    out = {}
    for e, x in a.items():
        for f, y in b.items():
            g = tuple(xi + yi for xi, yi in zip(e, f))
            if sum(g) <= 2:
                out[g] = out.get(g, 0) + x * y
    return {e: v for e, v in out.items() if v}


def p_power_y(i, exponent):
    # A marked witness has y_i=1; a free witness has y_i=q*alpha_i.
    if i in MARKED:
        return {ZERO_EXP: 1}
    if exponent > 2:
        return {}
    e = [0] * len(FREE)
    e[POS[i]] = exponent
    return {tuple(e): 1}


def descend_E_mod19():
    b = {20: {ZERO_EXP: 1}, 19: {ZERO_EXP: -1}}
    for i in range(18, 4, -1):
        s = {}
        for j in range(i + 1, 21):
            term = p_mul(b[j], p_power_y(i, j - i))
            s = p_add(s, p_scale(term, comb(20 - i, j - i)))
        b[i] = p_scale(s, -1)

    E = {ZERO_EXP: -1}
    for i in range(5, 19):
        ci = comb(20, i)
        assert ci % 19 == 0
        E = p_add(E, p_scale(b[i], ci // 19))

    homogeneous = {0: {}, 1: {}, 2: {}}
    for e, c in E.items():
        if c % P:
            homogeneous[sum(e)][e] = c % P
    return E[ZERO_EXP], homogeneous, b


# Polynomial arithmetic over F_19, coefficient arrays in ascending order.
def trim_poly(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_divrem(a, b):
    a, b = trim_poly(a), trim_poly(b)
    if not b:
        raise ZeroDivisionError
    q = [0] * max(0, len(a) - len(b) + 1)
    inv = pow(b[-1], -1, P)
    while a and len(a) >= len(b):
        k = len(a) - len(b)
        c = a[-1] * inv % P
        q[k] = c
        for j, d in enumerate(b):
            a[k + j] = (a[k + j] - c * d) % P
        a = trim_poly(a)
    return trim_poly(q), a


def poly_mul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return trim_poly(out)


def poly_gcd(a, b):
    a, b = trim_poly(a), trim_poly(b)
    while b:
        _, r = poly_divrem(a, b)
        a, b = b, r
    if not a:
        return []
    inv = pow(a[-1], -1, P)
    return trim_poly([x * inv for x in a])


def poly_powmod(a, n, modulus):
    out = [1]
    a = trim_poly(a)
    while n:
        if n & 1:
            out = poly_divrem(poly_mul(out, a), modulus)[1]
        n >>= 1
        if n:
            a = poly_divrem(poly_mul(a, a), modulus)[1]
    return trim_poly(out)


def irreducible_cubic_and_quintic():
    h3 = [7, 8, 18, 1]  # u^3 + 18u^2 + 8u + 7
    h5 = [17, 18, 7, 2, 0, 1]  # v^5 + 2v^3 + 7v^2 + 18v + 17
    x = [0, 1]
    # Degree 3: no linear factor, and Frobenius^3 fixes x.
    x19 = poly_powmod(x, 19, h3)
    assert poly_gcd(h3, trim_poly(
        [(x19[i] if i < len(x19) else 0) -
         (x[i] if i < len(x) else 0)
         for i in range(max(len(x19), len(x)))])) == [1]
    assert poly_powmod(x, 19**3, h3) == x

    # Degree 5: no factor of degree 1 or 2, and Frobenius^5 fixes x.
    for k in (1, 2):
        xpk = poly_powmod(x, 19**k, h5)
        delta = trim_poly(
            [(xpk[i] if i < len(xpk) else 0) -
             (x[i] if i < len(x) else 0)
             for i in range(max(len(xpk), len(x)))]
        )
        assert poly_gcd(h5, delta) == [1]
    assert poly_powmod(x, 19**5, h5) == x
    return h3, h5


H3, H5 = irreducible_cubic_and_quintic()

# Basis order is u^i v^j, 0<=i<3, 0<=j<5.  The seven-coordinate
# root labels are (1,u,u^2,v,v^2,v^3,v^4) in that order.
ROOT_LABELS = [
    [0, 0, 0, 0, 0, 0, 0],  # exact root 0
    [1, 0, 0, 0, 0, 0, 0],  # root 1
    [0, 1, 0, 0, 0, 0, 0],
    [9, 10, 10, 0, 0, 0, 0],
    [11, 8, 9, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0],
    [10, 0, 0, 16, 18, 18, 8],
    [7, 0, 0, 13, 0, 11, 10],
    [12, 0, 0, 6, 1, 18, 11],
    [9, 0, 0, 2, 0, 10, 9],
    [6, 0, 0, 5, 18, 1, 13],
    [4, 0, 0, 7, 9, 5, 2],
    [13, 0, 0, 2, 4, 1, 7],
    [5, 0, 0, 6, 9, 13, 14],
    [8, 0, 0, 18, 17, 18, 2],
]


def to_field(label):
    a = [0] * 15
    a[0], a[5], a[10] = label[0], label[1], label[2]
    for j in range(1, 5):
        a[j] = label[j + 2]
    return [x % P for x in a]


def f_add(a, b):
    return [(x + y) % P for x, y in zip(a, b)]


def f_scale(a, k):
    return [(x * k) % P for x in a]


def f_mul(a, b):
    # Fast scalar cases.
    if all(x == 0 for x in a[1:]):
        return f_scale(b, a[0])
    if all(x == 0 for x in b[1:]):
        return f_scale(a, b[0])

    c = [[0] * 9 for _ in range(5)]
    for i in range(3):
        for j in range(5):
            if a[5 * i + j]:
                for k in range(3):
                    for ell in range(5):
                        if b[5 * k + ell]:
                            c[i + k][j + ell] = (
                                c[i + k][j + ell]
                                + a[5 * i + j] * b[5 * k + ell]
                            ) % P

    # Reduce u^3 = -7 - 8u - 18u^2.
    for i in range(4, 2, -1):
        for j in range(9):
            x = c[i][j]
            for k in range(3):
                c[i - 3 + k][j] = (c[i - 3 + k][j] - x * H3[k]) % P

    # Reduce v^5 = -17 - 18v - 7v^2 - 2v^3.
    for i in range(3):
        for j in range(8, 4, -1):
            x = c[i][j]
            for k in range(5):
                c[i][j - 5 + k] = (c[i][j - 5 + k] - x * H5[k]) % P

    return [x for row in c[:3] for x in row[:5]]


def f_pow(a, n):
    out = [1] + [0] * 14
    while n:
        if n & 1:
            out = f_mul(out, a)
        n >>= 1
        if n:
            a = f_mul(a, a)
    return out


def is_zero(a):
    return all(x == 0 for x in a)


def h0(a):
    # H_0(z) = z - 6 + 5 z^14 over F_19.
    return f_add(f_add(a, f_scale([1] + [0] * 14, -6)),
                 f_scale(f_pow(a, 14), 5))


def h0_prime(a):
    # H_0'(z) = 1 + 70 z^13.
    return f_add([1] + [0] * 14, f_scale(f_pow(a, 13), 70))


def e2_value(a, b, c):
    # E_2 after alpha_8=alpha_18=1:
    # 9a^2+a + 3b^2+13b + 3c^2+13c + 11.
    out = f_add(f_scale(f_mul(a, a), 9), a)
    out = f_add(out, f_add(f_scale(f_mul(b, b), 3), f_scale(b, 13)))
    out = f_add(out, f_add(f_scale(f_mul(c, c), 3), f_scale(c, 13)))
    return f_add(out, f_scale([1] + [0] * 14, 11))


def main():
    # The exact descent yields E_0=17,665,471,255, v_19(E_0)=1.
    E0, H, bpoly = descend_E_mod19()
    assert E0 == 17665471255
    assert E0 % 19 == 0 and (E0 // 19) % 19 != 0

    # Also certify the outer Newton data directly from the same exact descent.
    b5_zero = bpoly[5].get(ZERO_EXP, 0)
    b6_zero = bpoly[6].get(ZERO_EXP, 0)
    assert b5_zero == 27766467 == 19 * 1461393
    assert b6_zero == -2477098 and b6_zero % 19 == 8
    b5_linear = {}
    for exponent, coefficient in bpole[5].items():
        if sum(exponent) == 1:
            b5_linear[FREE[exponent.index(1)]] = coefficient
    assert b5_linear == {
        8: -75784800,
        13: -173738565,
        18: -129817170,
    }
    A5, A6 = comb(20, 5) // 19, comb(20, 6) // 19
    c0_linear = {
        i: (A5 * coefficient * pow((A6 * b6_zero) % 19, -1, 19)) % 19
        for i, coefficient in b5_linear.items()
    }
    assert A5 == 816 and A6 == 2040
    assert c0_linear == {8: 6, 13: 0, 18: 7}
    # In the nonzero-active branch alpha_8=alpha_18=1, so
    # b5^(1) is a unit mod 19 (independently of alpha_13): c0=13.
    assert (c0_linear[8] + c0_linear[18]) % 19 == 13

    def vp19(n):
        assert n != 0
        e = 0
        while n % 19 == 0:
            n //= 19
            e += 1
        return e

    # Coefficients of g=f/X^5 at q=0: constant valuation 2,
    # linear coefficient valuation 1, interior coefficients >=1,
    # and the X^14,X^15 coefficients are units.
    assert vp19(comb(20, 5) * b5_zero) == 2
    assert vp19(comb(20, 6) * b6_zero) == 1
    assert all(vp19(comb(20, i)) >= 1 for i in range(7, 19))
    assert vp19(comb(20, 19) * (-1)) == 0

    # Verify the full linear and quadratic homogeneous parts mod 19.
    expected_e1 = {
        (0, 1, 0, 0, 0, 0, 0, 0, 0): 8,  # alpha_8
        (0, 0, 0, 0, 0, 0, 0, 0, 1): 11, # alpha_18
    }
    expected_e2 = {
        (1, 1, 0, 0, 0, 0, 0, 0, 0): 1,   # alpha_7 alpha_8
        (2, 0, 0, 0, 0, 0, 0, 0, 0): 9,   # alpha_7^2
        (0, 1, 0, 0, 0, 0, 0, 0, 1): 7,   # alpha_8 alpha_18
        (0, 0, 0, 0, 0, 1, 0, 0, 1): 13,  # alpha_13 alpha_18
        (0, 0, 0, 0, 0, 2, 0, 0, 0): 3,   # alpha_13^2
        (0, 0, 0, 0, 0, 0, 0, 1, 1): 13,  # alpha_17 alpha_18
        (0, 0, 0, 0, 0, 0, 0, 2, 0): 3,   # alpha_17^2
        (0, 0, 0, 0, 0, 0, 0, 0, 2): 4,   # alpha_18^2
    }
    assert H[0] == {}
    assert H[1] == expected_e1
    assert H[2] == expected_e2

    field_roots = [to_field(v) for v in ROOT_LABELS]
    assert len({tuple(x) for x in field_roots}) == 15
    zero, one = field_roots[0], field_roots[1]
    assert h0(zero)[0] == 13 and not any(h0(zero)[1:])
    for root in field_roots[1:]:
        assert is_zero(h0(root))
        assert not is_zero(h0_prime(root))
    assert is_zero(h0(one))
    assert h0_prime(one)[0] == 14 and not any(h0_prime(one)[1:])

    # Exhaust all 15^3 possible phases for alpha_7, alpha_13, alpha_17.
    # The other four free phases alpha_10, alpha_11, alpha_12, alpha_16
    # do not occur in E_2, so no restriction on them is needed.
    product_value = one[:]
    zero_count = 0
    checked = 0
    for a, b, c in product(field_roots, repeat=3):
        value = e2_value(a, b, c)
        checked += 1
        if is_zero(value):
            zero_count += 1
        product_value = f_mul(product_value, value)

    assert checked == 15**3
    assert zero_count == 0
    assert product_value == [8] + [0] * 14

    print({
        "status": "PASS: nonzero-active phase branch of mask 1555 excluded",
        "mask": 1555,
        "free_indices": FREE,
        "active_indices": [8, 18],
        "E0": E0,
        "v19_E0": 1,
        "outer_newton_data": {
            "b5_constant": b5_zero,
            "b6_constant": b6_zero,
            "b5_first_order_linear": b5_linear,
            "c0_linear_mod19": c0_linear,
            "root_scale_v19": "1/13",
        },
        "E1_mod19": "8*alpha_8 + 11*alpha_18",
        "E2_mod19": (
            "alpha_7*alpha_8 + 9*alpha_7^2 + 7*alpha_8*alpha_18 "
            "+ 13*alpha_13*alpha_18 + 3*alpha_13^2 "
            "+ 13*alpha_17*alpha_18 + 3*alpha_17^2 + 4*alpha_18^2"
        ),
        "after_alpha8=alpha18=1": (
            "9*a^2+a+3*b^2+13*b+3*c^2+13*c+11"
        ),
        "phase_triples_checked": checked,
        "zero_phase_triples": zero_count,
        "product_of_all_E2_values_in_F19_15": product_value,
        "residual_branch": (
            "alpha_8=alpha_18=0 (the c0=0 branch); "
            "this verifier does not exclude it"
        ),
    })


if __name__ == "__main__":
    main()
