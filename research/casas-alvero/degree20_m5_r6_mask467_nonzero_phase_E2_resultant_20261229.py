#!/usr/bin/env python3
"""Exact E2/resultant certificate for the nonzero-active M=5 mask J=467.

Standard library only. This script derives E_0, E_1, E_2 from the exact
descending b_i recurrence, computes Res_c(R(c), S(a,c)) using fraction-free
Bareiss elimination on the 17x17 Sylvester matrix, and verifies the explicit
polynomial Bezout identity over F_19.

This excludes the complete nonzero-active phase branch, including mixed
phases for free indices 7,14,15,16,17. It does not exclude c_0=0.
"""

from math import comb

P = 19
FREE = (7, 8, 10, 14, 15, 16, 17, 18)
ZERO_EXP = (0,) * len(FREE)
POS = {i: k for k, i in enumerate(FREE)}


# Sparse integer polynomials in the eight free witnesses, truncated by
# total degree. Exponents are tuples in the FREE order above.
def sp_add(a, b, scale=1):
    out = dict(a)
    for e, c in b.items():
        value = out.get(e, 0) + scale * c
        if value:
            out[e] = value
        else:
            out.pop(e, None)
    return out


def sp_scale(a, k):
    return {e: k * c for e, c in a.items() if k * c}


def sp_mul(a, b, max_degree=2):
    out = {}
    for e, x in a.items():
        for f, y in b.items():
            g = tuple(u + v for u, v in zip(e, f))
            if sum(g) <= max_degree:
                out[g] = out.get(g, 0) + x * y
    return {e: c for e, c in out.items() if c}


def witness_power(i, exponent):
    # Marked centroid witnesses equal 1; free witnesses are variables.
    if i not in POS:
        return {ZERO_EXP: 1}
    if exponent > 2:
        return {}
    e = [0] * len(FREE)
    e[POS[i]] = exponent
    return {tuple(e): 1}


def derive_E():
    b = {20: {ZERO_EXP: 1}, 19: {ZERO_EXP: -1}}
    for i in range(18, 4, -1):
        total = {}
        for j in range(i + 1, 21):
            term = sp_mul(b[j], witness_power(i, j - i))
            total = sp_add(
                total,
                sp_scale(term, comb(20 - i, j - i))
            )
        b[i] = sp_scale(total, -1)

    E = {ZERO_EXP: -1}
    for i in range(5, 19):
        ci = comb(20, i)
        assert ci % P == 0
        E = sp_add(E, sp_scale(b[i], ci // P))

    homogeneous = {0: {}, 1: {}, 2: {}}
    for exponent, coefficient in E.items():
        degree = sum(exponent)
        residue = coefficient % P
        if degree <= 2 and residue:
            homogeneous[degree][exponent] = residue
    return E[ZERO_EXP], homogeneous


# Univariate polynomials over F_19, coefficients in ascending powers.
def trim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def padd(a, b):
    out = [0] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = ((a[i] if i < len(a) else 0)
                  + (b[i] if i < len(b) else 0)) % P
    return trim(out)


def pneg(a):
    return trim([-x for x in a])


def psub(a, b):
    return padd(a, pneg(b))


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
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
    quotient = [0] * max(0, len(a) - len(b) + 1)
    inv_lc = pow(b[-1], -1, P)
    while a and len(a) >= len(b):
        shift = len(a) - len(b)
        coeff = a[-1] * inv_lc % P
        quotient[shift] = coeff
        for j, value in enumerate(b):
            a[shift + j] = (a[shift + j] - coeff * value) % P
        a = trim(a)
    return trim(quotient), a


def pexactdiv(a, b):
    quotient, remainder = pdivrem(a, b)
    assert not remainder, (a, b, remainder)
    return quotient


def sylvester_matrix(f_desc, g_desc):
    """Sylvester matrix, with descending coefficients in F_19[a]."""
    m = len(f_desc) - 1
    n = len(g_desc) - 1
    zero = []
    rows = []
    for i in range(n):
        rows.append([zero] * i + f_desc + [zero] * (n - 1 - i))
    for i in range(m):
        rows.append([zero] * i + g_desc + [zero] * (m - 1 - i))
    assert len(rows) == m + n
    assert all(len(row) == m + n for row in rows)
    return rows


def determinant_bareiss(matrix):
    """Fraction-free determinant over F_19[a]."""
    a = [[trim(x[:]) for x in row] for row in matrix]
    n = len(a)
    previous = [1]
    sign = 1

    for k in range(n - 1):
        if not a[k][k]:
            pivot_row = next(
                (i for i in range(k + 1, n) if a[i][k]), None
            )
            if pivot_row is None:
                return []
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign

        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = psub(
                    pmul(a[i][j], pivot),
                    pmul(a[i][k], a[k][j])
                )
                a[i][j] = numerator if k == 0 else pexactdiv(
                    numerator, previous
                )
        for i in range(k + 1, n):
            a[i][k] = []
        previous = pivot

    return trim([sign * x for x in a[-1][-1]])


def verify():
    E0, homogeneous = derive_E()
    assert E0 == -8818498367
    assert E0 % 19 == 0
    assert (E0 // 19) % 19 == 13

    def exp(**kwargs):
        e = [0] * len(FREE)
        for label, power in kwargs.items():
            e[POS[int(label)]] = power
        return tuple(e)

    expected_e1 = {
        exp(**{"8": 1}): 2,
        exp(**{"10": 1}): 4,
        exp(**{"18": 1}): 13,
    }
    expected_e2 = {
        exp(**{"7": 2}): 7,
        exp(**{"7": 1, "8": 1}): 5,
        exp(**{"8": 1, "10": 1}): 7,
        exp(**{"8": 1, "18": 1}): 9,
        exp(**{"10": 1, "18": 1}): 14,
        exp(**{"10": 2}): 13,
        exp(**{"17": 2}): 18,
        exp(**{"17": 1, "18": 1}): 2,
        exp(**{"18": 2}): 3,
    }
    assert homogeneous[0] == {}
    assert homogeneous[1] == expected_e1, homogeneous[1]
    assert homogeneous[2] == expected_e2, homogeneous[2]

    # After alpha_8=alpha_10=alpha_18=1:
    # S(a,c)=7*a^2+5*a+18*c^2+2*c+8.
    # R(z)=z*H0(z)=5*z^15+z^2-6*z.
    R = trim([0, 13, 1] + [0] * 12 + [5])
    assert len(R) == 16

    # Coefficients in c, descending: R(c) and S(a,c).
    R_desc = [[coefficient] for coefficient in reversed(R)]
    S_desc = [[18], [2], [8, 5, 7]]
    syl = sylvester_matrix(R_desc, S_desc)
    assert len(syl) == 17

    G = determinant_bareiss(syl)
    expected_G = [
        16, 14, 11, 2, 9, 18, 11, 12, 0, 13, 16, 1, 7, 18, 16, 0,
        13, 10, 10, 0, 10, 1, 1, 8, 1, 10, 2, 18, 9, 10, 6
    ]
    assert G == expected_G, G

    U = [
        8, 10, 8, 3, 5, 1, 14, 5, 7, 6, 6, 0, 12, 12, 18, 6, 7, 4,
        4, 11, 12, 7, 12, 10, 14, 1, 2, 1, 4, 4
    ]
    V = [6, 12, 10, 6, 5, 1, 5, 3, 5, 7, 7, 2, 17, 17, 3]
    bezout = padd(pmul(U, R), pmul(V, G))
    assert bezout == [1], bezout

    return {
        "status": "PASS: complete nonzero-active phase branch of mask 467 excluded",
        "mask": 467,
        "E0": E0,
        "v19_E0": 1,
        "E1_mod19": "2*a8 + 4*a10 + 13*a18",
        "E2_mod19": (
            "7*a7^2 + 5*a7*a8 + 7*a8*a10 + 9*a8*a18 "
            "+ 14*a10*a18 + 13*a10^2 + 18*a17^2 "
            "+ 2*a17*a18 + 3*a18^2"
        ),
        "specialized_E2": "7*a^2 + 5*a + 18*c^2 + 2*c + 8",
        "R_ascending": R,
        "G_ascending": G,
        "U_ascending": U,
        "V_ascending": V,
        "bezout_remainder": bezout,
        "all_mixed_phases_covered_for_a7_a17": True,
        "alpha14_alpha15_alpha16_absent_from_E2": True,
        "remaining_branch": "c0=0 is not covered",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(verify(), indent=2))
