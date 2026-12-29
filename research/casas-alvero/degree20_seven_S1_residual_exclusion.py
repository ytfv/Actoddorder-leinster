#!/usr/bin/env python3
"""Exact S1 residual-root exclusion for the degree-20 Casas-Alvero attack.

The script certifies both residual cases of the common 19-adic degree-17
factor constructed in degree20_seven_S1_root_cluster_bridge.md.

* C != 0: exact polynomial Bezout/resultant certificates over F_19.
* C == 0: a Rabin-certified model of F_(19^8), followed by exhaustive
  enumeration of all 17 roots of Z^17+Z.

It also rebuilds the centroid Taylor terms from the Hasse recurrence.
SymPy 1.14.0 is used only for exact polynomial resultants over F_19.
"""

from __future__ import annotations

from itertools import product
from math import comb

import sympy as sp

P = 19
SUPPORT = (3, 4, 10, 12, 14, 15)
DIM = len(SUPPORT)


# ---------------------------------------------------------------------------
# Rebuild G=f(1)/19 through total degree two from the triangular recurrence.
# A polynomial is a dictionary exponent_tuple -> coefficient in F_19.
# ---------------------------------------------------------------------------

ZERO_EXP = (0,) * DIM


def cpoly(value: int) -> dict[tuple[int, ...], int]:
    value %= P
    return {ZERO_EXP: value} if value else {}


def padd(
    left: dict[tuple[int, ...], int],
    right: dict[tuple[int, ...], int],
    multiplier: int = 1,
) -> dict[tuple[int, ...], int]:
    out = left.copy()
    for exponent, value in right.items():
        out[exponent] = (out.get(exponent, 0) + multiplier * value) % P
    return {e: v for e, v in out.items() if v}


def pscale(poly: dict[tuple[int, ...], int], multiplier: int):
    return {e: (v * multiplier) % P for e, v in poly.items()
            if (v * multiplier) % P}


def pmul(left, right):
    out: dict[tuple[int, ...], int] = {}
    for e, v in left.items():
        for f, w in right.items():
            exponent = tuple(x + y for x, y in zip(e, f))
            if sum(exponent) <= 2:
                out[exponent] = (out.get(exponent, 0) + v * w) % P
    return {e: v for e, v in out.items() if v}


def ppow(poly, exponent):
    out = cpoly(1)
    for _ in range(exponent):
        out = pmul(out, poly)
    return out


def homogeneous(poly, degree):
    return {e: v for e, v in poly.items() if sum(e) == degree}


def centroid_taylor_data():
    coefficients = {0: cpoly(1)}
    for coordinate, m in enumerate(SUPPORT):
        witness = cpoly(1)
        unit = tuple(int(i == coordinate) for i in range(DIM))
        witness[unit] = 1
        current = {}
        for j, previous in coefficients.items():
            current = padd(
                current,
                pmul(previous, ppow(witness, m - j)),
                -comb(m, j),
            )
        coefficients[m] = current

    # Eliminate b_19 using its normalized order-one witness theta_19=1.
    # This gives G=f(1)/19 = -1 + sum_m
    # (C(20,m)-20*C(19,m))/19 * b_m.
    G = cpoly(-1)
    for m, coefficient in coefficients.items():
        if m:
            weight = (comb(20, m) - 20 * comb(19, m)) // 19
            G = padd(G, pscale(coefficient, weight))

    linear = homogeneous(G, 1)
    quadratic = homogeneous(G, 2)
    expected_linear = {
        (1, 0, 0, 0, 0, 0): 14,
        (0, 0, 1, 0, 0, 0): 12,
        (0, 0, 0, 1, 0, 0): 12,
    }
    expected_quadratic = {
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
    assert homogeneous(G, 0) == {}
    assert linear == expected_linear
    assert quadratic == expected_quadratic
    return linear, quadratic


# ---------------------------------------------------------------------------
# C != 0 branch. First certify the collision a=c=d; then exclude the
# second-order centroid equation by two exact resultants.
# ---------------------------------------------------------------------------

def c_d_zero_case_certificate():
    """Show c and d cannot be zero when C != 0 and a != 0.

    The centroid equation gives c+d=2a. If c=0, then d=2a;
    if d=0, then c=2a. Comparison with P_C(a)=0 forces a^16=2.
    The constant equation then forces e/a=12 or 9, respectively;
    P_C(e)=0 would evaluate to 6 or 2, a contradiction.
    """
    t = 2
    assert (t * (pow(2, 17, P) - 1) + 1) % P == 0

    # c=0, d=2a: e/a=t+10=12.
    e_over_a_if_c_zero = (t + 10) % P
    c_zero_residual = (
        t * pow(e_over_a_if_c_zero, 17, P)
        + e_over_a_if_c_zero
        - (t + 1)
    ) % P
    assert e_over_a_if_c_zero == 12
    assert c_zero_residual == 6

    # d=0, c=2a: e/a=t+10+8*2=9.
    e_over_a_if_d_zero = (t + 10 + 8 * 2) % P
    d_zero_residual = (
        t * pow(e_over_a_if_d_zero, 17, P)
        + e_over_a_if_d_zero
        - (t + 1)
    ) % P
    assert e_over_a_if_d_zero == 9
    assert d_zero_residual == 2

    # c=d=0 is incompatible with c+d=2a because a is nonzero.
    return {
        "forced_a_to_16": t,
        "c_zero_e_over_a": e_over_a_if_c_zero,
        "c_zero_Pe_residual": c_zero_residual,
        "d_zero_e_over_a": e_over_a_if_d_zero,
        "d_zero_Pe_residual": d_zero_residual,
    }

def nonzero_C_certificate():
    cd_zero_cases = c_d_zero_case_certificate()
    x = sp.symbols("x")
    D = x**17 - 1
    En = sp.expand(1 - x + (10 + 8*x)*D)
    Qx = sp.Poly(sp.expand(x**17 + (2 - x)**17 - 2), x, modulus=P)
    Dx = sp.Poly(D, x, modulus=P)
    D_collision = sp.gcd(Qx, Dx)
    assert D_collision == sp.Poly(x - 1, x, modulus=P)
    Nx = sp.Poly(
        sp.expand(
            (1 - x)*En**17
            + (En - (1 - x))*D**17
            - D**18
        ),
        x,
        modulus=P,
    )
    remainder = sp.rem(Nx, Qx)
    u, v, h = sp.gcdex(Qx, remainder)
    expected_h = sp.Poly((x - 1)**2, x, modulus=P)
    assert h == expected_h
    assert u*Qx + v*remainder == expected_h

    a, b, f = sp.symbols("a b f")
    t = a**16
    e = a*(t - 1)
    # From P_C(a)=P_C(e)=0 after a=c=d:
    # A(a)=0 and e=a(a^16-1).
    A = sp.Poly(t*(t - 1)**17 - 2, a, modulus=P)
    Pb = b**17 + b - a**17 - a
    Pf = f**17 + f - a**17 - a
    G2 = 6*a**2 + 8*b**2 + 3*a*b + f**2 + 17*e*f

    # If a,b,f solved all three equations, both resultants would vanish.
    Rf = sp.Poly(sp.resultant(Pf, G2, f), a, b, modulus=P)
    Rb = sp.Poly(sp.resultant(Pb, Rf.as_expr(), b), a, modulus=P)
    common = sp.gcd(A, Rb)
    assert not Rf.is_zero and not Rb.is_zero
    assert A.degree() == 288
    assert Rf.degree(a) == 306 and Rf.degree(b) == 34
    assert len(Rf.terms()) == 183
    assert Rb.degree() == 5202 and len(Rb.terms()) == 313
    assert common.degree() == 0

    # Do not silently assume b and f are both nonzero witnesses.
    # If b=0 and f is a root, eliminate f from D,T|_{b=0}.
    R_b0 = sp.Poly(sp.resultant(Pf, G2.subs(b, 0), f), a, modulus=P)
    # If f=0 and b is a root, eliminate b from B,T|_{f=0}.
    R_f0 = sp.Poly(sp.resultant(Pb, G2.subs(f, 0), b), a, modulus=P)
    assert sp.gcd(A, R_b0).degree() == 0
    assert sp.gcd(A, R_f0).degree() == 0
    # If both are zero, T=6*a^2, which is nonzero because a != 0.
    assert sp.Poly(G2.subs({b: 0, f: 0}), a, modulus=P) == sp.Poly(6*a**2, a, modulus=P)

    # The root a is simple in Z^17+Z+C:
    # repeatedness would give t=10, but 10*9^17 = 18 != 2 mod 19.
    assert (10 * pow(9, 17, P)) % P == 18
    return {
        "c_d_zero_cases": cd_zero_cases,
        "Q_degree": Qx.degree(),
        "D_collision_gcd_degree": D_collision.degree(),
        "N_degree": Nx.degree(),
        "collision_bezout": True,
        "A_degree": A.degree(),
        "resultant_f_degrees": (Rf.degree(a), Rf.degree(b)),
        "resultant_b_degree": Rb.degree(),
        "gcd_degree": common.degree(),
        "b_zero_gcd_degree": sp.gcd(A, R_b0).degree(),
        "f_zero_gcd_degree": sp.gcd(A, R_f0).degree(),
    }


def zero_e_certificate():
    """Handle theta_14=1 separately; then use the Z^17+Z-2 audit."""
    x, b, f = sp.symbols("x b f")
    Qx = sp.Poly(x**17 + (2 - x)**17 - 2, x, modulus=P)
    # With e=0, the C identity and P_C(a)=0 give t=-10-8*x.
    t = -10 - 8*x
    first_root = sp.Poly(sp.expand(t*(x**17 - 1) + (x - 1)), x, modulus=P)
    u, v, h = sp.gcdex(Qx, first_root)
    expected = sp.Poly(x - 1, x, modulus=P)
    assert h == expected
    assert u*Qx + v*first_root == expected

    # Hence x=1 and t=a^16=1; the scaled residual polynomial is
    # P_0(T)=T^17+T-2.  Include zero as an allowed witness value:
    # b=0 or P_0(b)=0, and f=0 or P_0(f)=0.
    P0b = b**17 + b - 2
    P0f = f**17 + f - 2
    H0 = 6 + 8*b**2 + 3*b + f**2
    basis = sp.groebner(
        [b*P0b, f*P0f, H0], b, f,
        order="grevlex", modulus=P, method="f5b",
    )
    assert len(basis.polys) == 1 and basis.polys[0].as_expr() == 1
    return {
        "first_order_gcd_degree": h.degree(),
        "second_order_unit_ideal": True,
    }


# ---------------------------------------------------------------------------
# C == 0 branch. Build F_(19^8), list all roots of Z^17+Z, and exhaust the
# first-order equations for a,c,d,e and the restricted quadratic for b,f.
# ---------------------------------------------------------------------------

FIELD_DEGREE = 8
FIELD_ORDER = P**FIELD_DEGREE
MOD_ASC = [12, 7, 3, 14, 17, 3, 18, 15]


def fzero():
    return (0,) * FIELD_DEGREE


FZERO = fzero()
FONE = (1,) + (0,) * (FIELD_DEGREE - 1)


def fadd(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def fneg(a):
    return tuple((-x) % P for x in a)


def fsub(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def fscale(a, scalar):
    return tuple((x * scalar) % P for x in a)


def fmul(a, b):
    out = [0] * (2 * FIELD_DEGREE - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = (out[i + j] + x*y) % P
    for k in range(2*FIELD_DEGREE - 2, FIELD_DEGREE - 1, -1):
        value = out[k]
        if value:
            for j, coefficient in enumerate(MOD_ASC):
                out[k - FIELD_DEGREE + j] = (
                    out[k - FIELD_DEGREE + j] - value*coefficient
                ) % P
    return tuple(out[:FIELD_DEGREE])


def fpow(a, exponent):
    out = FONE
    while exponent:
        if exponent & 1:
            out = fmul(out, a)
        a = fmul(a, a)
        exponent >>= 1
    return out


# Polynomial operations over the prime field, used for Rabin's test.
def trim_p(poly):
    poly = [int(x) % P for x in poly]
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def add_p(a, b):
    return trim_p([
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ])


def neg_p(a):
    return trim_p([-x for x in a])


def sub_p(a, b):
    return add_p(a, neg_p(b))


def mul_p(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] = (out[i+j] + x*y) % P
    return trim_p(out)


def divmod_p(a, b):
    rem = trim_p(a)
    b = trim_p(b)
    if not b:
        raise ZeroDivisionError
    quotient = [0] * max(0, len(rem) - len(b) + 1)
    inverse_lc = pow(b[-1], -1, P)
    while len(rem) >= len(b):
        shift = len(rem) - len(b)
        factor = rem[-1] * inverse_lc % P
        quotient[shift] = factor
        for i, value in enumerate(b):
            rem[shift+i] = (rem[shift+i] - factor*value) % P
        rem = trim_p(rem)
    return trim_p(quotient), rem


def gcd_p(a, b):
    a, b = trim_p(a), trim_p(b)
    while b:
        _, remainder = divmod_p(a, b)
        a, b = b, remainder
    if not a:
        return []
    inverse_lc = pow(a[-1], -1, P)
    return trim_p([x*inverse_lc for x in a])


def powmod_p(base, exponent, modulus):
    out = [1]
    base = divmod_p(base, modulus)[1]
    while exponent:
        if exponent & 1:
            out = divmod_p(mul_p(out, base), modulus)[1]
        base = divmod_p(mul_p(base, base), modulus)[1]
        exponent >>= 1
    return trim_p(out)


def verify_degree_eight_field():
    modulus = MOD_ASC + [1]
    X = [0, 1]
    assert powmod_p(X, FIELD_ORDER, modulus) == X
    assert gcd_p(modulus, sub_p(powmod_p(X, P**4, modulus), X)) == [1]


def zero_C_residue_certificate():
    verify_degree_eight_field()
    alpha = (0, 1) + (0,) * (FIELD_DEGREE - 2)
    zeta = fpow(alpha, (FIELD_ORDER - 1)//32)
    assert fpow(zeta, 32) == FONE
    assert fpow(zeta, 16) == fneg(FONE)

    roots = [FZERO] + [fpow(zeta, k) for k in range(1, 32, 2)]
    assert len(set(roots)) == 17
    assert all(fadd(fpow(r, 17), r) == FZERO for r in roots)

    quadruples = []
    for a, c, d, e in product(roots, repeat=4):
        centroid = fadd(
            fadd(fscale(a, 14), fscale(c, 12)),
            fscale(d, 12),
        )
        constant = fadd(
            fadd(fadd(fscale(a, 10), fscale(c, 17)), fscale(d, 9)),
            fscale(e, 18),
        )
        if centroid == FZERO and constant == FZERO:
            quadruples.append((a, c, d, e))
    assert quadruples == [(FZERO, FZERO, FZERO, FZERO)]

    # At the residue level the first four labels are a=c=d=e=0,
    # so the quadratic residue is 8*b^2+f^2. This does NOT identify the
    # actual shifts: a zero first residue may mean the exact centre or
    # the unique higher-valuation root. The C=0 higher-lift audit handles
    # those characteristic-zero possibilities separately.
    pairs = []
    for b, f in product(roots, repeat=2):
        residual = fadd(fscale(fmul(b, b), 8), fmul(f, f))
        if residual == FZERO:
            pairs.append((b, f))
    assert pairs == [(FZERO, FZERO)]

    # A compact hand-check of the nonzero-pair exclusion:
    # (f/b)^2=11 would imply (f/b)^16=11^8=7, not 1.
    assert pow(11, 8, P) == 7
    return {
        "field_degree": FIELD_DEGREE,
        "root_count": len(roots),
        "centroid_constant_quadruples": len(quadruples),
        "quadratic_zero_pairs": len(pairs),
    }


def run():
    linear, quadratic = centroid_taylor_data()
    generic = nonzero_C_certificate()
    zero_e = zero_e_certificate()
    zero = zero_C_residue_certificate()
    assert linear[(1, 0, 0, 0, 0, 0)] == 14
    assert zero["centroid_constant_quadruples"] == 1
    assert zero["quadratic_zero_pairs"] == 1
    return {"generic_C_nonzero": generic, "C_nonzero_e_zero": zero_e, "C_zero": zero}


def main():
    result = run()
    print("S1 centroid Taylor terms rebuilt from the exact recurrence: PASS")
    print("C != 0, e != 0: collision Bezout and all four b/f zero-pattern resultant cases: PASS")
    print("C != 0, e = 0: first-order gcd and second-order unit ideal over F_19: PASS")
    print("C = 0 first-residue census: Rabin F_19^8, all 17 roots checked; higher lifts are audited separately: PASS")
    print(result)


if __name__ == "__main__":
    main()
