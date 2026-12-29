#!/usr/bin/env python3
"""First nontrivial lift-chart census for the S1 C=0 branch.

The C=0 residue audit gives a=c=d=e=0.  Each of those four actual
displacements is therefore either exactly zero or the unique high-valuation
root Delta of the auxiliary factor.  If v_pi(Delta)=2, write
Delta=pi^2*eta, and let B,F be the nonzero (or zero) residues of the two
remaining scaled witnesses.

The h_2/19 recurrence, expanded through total degree two, gives the
quadratic contribution 15*B^2+7*F^2 to F(0)/pi.  The centroid expansion
gives beta*eta+8*B^2+F^2=0.  Together these equations are exhausted over
the algebraic closure of F_19 using only the fact that nonzero roots of
T^17+T have sixteenth power -1.

This script intentionally stops at the four surviving leading charts;
higher pi-adic orders are still required to exclude them.
"""
from __future__ import annotations

from math import comb

P = 19
SUPPORT = (3, 4, 10, 12, 14, 15)
DIM = len(SUPPORT)
ZERO_EXP = (0,) * DIM


def poly_add(a, b, multiplier=1):
    out = dict(a)
    for exponent, coefficient in b.items():
        value = (out.get(exponent, 0) + multiplier * coefficient) % P
        if value:
            out[exponent] = value
        else:
            out.pop(exponent, None)
    return out


def poly_scale(poly, scalar):
    return {
        exponent: (coefficient * scalar) % P
        for exponent, coefficient in poly.items()
        if (coefficient * scalar) % P
    }


def poly_mul(a, b):
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            exponent = tuple(x + y for x, y in zip(ea, eb))
            if sum(exponent) > 2:
                continue
            out[exponent] = (out.get(exponent, 0) + ca * cb) % P
    return {e: c for e, c in out.items() if c}


def poly_pow(poly, exponent):
    out = {ZERO_EXP: 1}
    for _ in range(exponent):
        out = poly_mul(out, poly)
    return out


def witness_polynomial(variable_index):
    exponent = [0] * DIM
    exponent[variable_index] = 1
    return {ZERO_EXP: 1, tuple(exponent): 1}


def h2_over_19_taylor_degree_two():
    """Compute H_2 f(1)/19 from the binomial recurrence, mod 19."""
    coefficients = {0: {ZERO_EXP: 1}}
    for index, m in enumerate(SUPPORT):
        theta = witness_polynomial(index)
        current = {}
        for j, previous in coefficients.items():
            term = poly_mul(previous, poly_pow(theta, m - j))
            current = poly_add(current, poly_scale(term, -comb(m, j)))
        coefficients[m] = current

    # H_2 f(1) = binom(20,2) * sum_{m<=18} binom(18,m)b_m.
    # binom(20,2)/19 = 10.
    total = {}
    for m, coefficient in coefficients.items():
        if m <= 18:
            total = poly_add(total, poly_scale(coefficient, 10 * comb(18, m)))
    return total


def verify_nonboundary_valuations():
    # For 0 < s < 1, the centroid has a unique term beta*pi^(1+s)
    # unless beta=0. In that case its order-pi^2 form is 8B^2+F^2;
    # nonzero roots satisfy B^16=F^16=-1, so this form vanishes only
    # when B=F=0 (the two-value chart).
    assert pow(11, 8, P) == 7 != 1

    # For s > 1, the residual-root and centroid equations at orders
    # pi and pi^2 are 15B^2+7F^2=0 and 8B^2+F^2=0. Their determinant
    # is 15-56=-41=16 mod 19, so B=F=0 (again two values).
    assert (15 * 1 - 7 * 8) % P == 16
    return True


def exact_chart_census():
    h2 = h2_over_19_taylor_degree_two()
    assert h2.get(ZERO_EXP, 0) == 0
    expected_linear = (10, 0, 17, 9, 18, 0)
    observed_linear = tuple(
        h2.get(tuple(1 if i == j else 0 for i in range(DIM)), 0)
        for j in range(DIM)
    )
    assert observed_linear == expected_linear, observed_linear

    b2_exp = (0, 2, 0, 0, 0, 0)
    f2_exp = (0, 0, 0, 0, 0, 2)
    bf_exp = (0, 1, 0, 0, 0, 1)
    q_b = h2.get(b2_exp, 0)
    q_f = h2.get(f2_exp, 0)
    assert (q_b, q_f, h2.get(bf_exp, 0)) == (15, 7, 0)

    # A=1+alpha is the coefficient of eta in the residual-root equation;
    # beta is the coefficient in the centroid equation.
    both_nonzero = []
    b_zero_only = []
    f_zero_only = []
    beta_zero = []
    for mask in range(16):
        eps = tuple((mask >> i) & 1 for i in range(4))  # a,c,d,e = U3,U10,U12,U14
        alpha = (10 * eps[0] + 17 * eps[1] + 9 * eps[2] + 18 * eps[3]) % P
        beta = (14 * eps[0] + 12 * eps[1] + 12 * eps[2]) % P
        A = (1 + alpha) % P

        # If B,F are both nonzero roots, r=F/B satisfies r^16=1.
        # The eliminated equation is cB*B^2+cF*F^2=0, where:
        cB = (15 * beta - 8 * A) % P
        cF = (7 * beta - A) % P
        if beta == 0:
            beta_zero.append((mask, eps, A, cB, cF))
            # The centroid equation is 8*B^2+F^2=0.  If exactly one
            # of B,F is zero this is impossible.  If both are nonzero,
            # (F/B)^2=11, but (F/B)^16=1, hence 11^8=1 would be
            # necessary; the exact residue calculation contradicts this.
            assert pow(11, 8, P) != 1
            # If both are zero, the root equation A*eta=0.  Only mask 8
            # has A=0; all its support witnesses are in {1,1+Delta},
            # and the two-value certificate excludes it.
            continue

        if cF:
            r2 = (-cB * pow(cF, -1, P)) % P
            if r2 in (1, P - 1):
                eta_coeff = (-(8 + r2) * pow(beta, -1, P)) % P
                assert eta_coeff != 0
                assert (A * eta_coeff + 15 + 7 * r2) % P == 0
                both_nonzero.append((mask, eps, alpha, beta, r2, eta_coeff))
        else:
            # With beta nonzero, cF=0 forces cB=16*beta != 0, so
            # the eliminated equation cannot hold for B,F both nonzero.
            assert cB != 0

        # If B=0,F!=0, the root equation and centroid equation require cF=0.
        if cF == 0:
            b_zero_only.append((mask, eps, alpha, beta))
        # If F=0,B!=0, the root equation and centroid equation require cB=0.
        if cB == 0:
            f_zero_only.append((mask, eps, alpha, beta))

    # For B,F both nonzero, only these three exact charts survive.
    assert [(x[0], x[4]) for x in both_nonzero] == [
        (1, 1), (6, 1), (11, P - 1)
    ], both_nonzero
    # The four beta=0 masks are handled separately; only mask 8
    # permits B=F=0, and that all-{0,Delta} chart is excluded by the
    # existing exact two-value certificate.
    assert [(m, A) for m, _, A, _, _ in beta_zero] == [
        (0, 1), (7, 18), (8, 0), (15, 17)
    ], beta_zero
    # There is no beta=0 chart with a nonzero B or F.
    assert pow(11, 8, P) != 1
    # There is no chart with B=0,F!=0.
    assert b_zero_only == [], b_zero_only
    # Exactly one chart has F=0,B!=0.
    assert [(x[0], x[2], x[3]) for x in f_zero_only] == [
        (14, 6, 5)
    ], f_zero_only

    # The four nontrivial charts, with eta/B^2 fixed by the centroid equation:
    # mask 1:  a=Delta, c=d=e=0, F^2/B^2=1, eta/B^2=17.
    # mask 6:  c=d=Delta, a=e=0, F^2/B^2=1, eta/B^2=2.
    # mask 11: a=c=e=Delta, d=0, F^2/B^2=-1, eta/B^2=-1.
    # mask 14: c=d=e=Delta, a=0, F=0, eta/B^2=6.
    expected = [
        (1, (1, 0, 0, 0), 1, 17, "a"),
        (6, (0, 1, 1, 0), 1, 2, "c,d"),
        (11, (1, 1, 0, 1), P - 1, P - 1, "a,c,e"),
        (14, (0, 1, 1, 1), 0, 6, "c,d,e; F=0"),
    ]
    got = [
        (mask, eps, r2, eta_coeff, "")
        for mask, eps, _, _, r2, eta_coeff in both_nonzero
    ]
    got += [
        (mask, eps, 0, (-8 * pow(beta, -1, P)) % P, "")
        for mask, eps, _, beta in f_zero_only
    ]
    assert [(a, b, c, d) for a, b, c, d, _ in got] == [
        (a, b, c, d) for a, b, c, d, _ in expected
    ], got
    return h2, expected


def main():
    assert verify_nonboundary_valuations()
    h2, charts = exact_chart_census()
    print("PASS: valuations below/above 2 reduce to the two-value chart.")
    print("PASS: h_2/19 recurrence gives linear coefficients (10,0,17,9,18,0).")
    print("PASS: its b^2 and f^2 coefficients are 15 and 7; no b*f term.")
    print("PASS: all 16 high-root subsets and zero/nonzero B,F cases were classified.")
    print("PASS: beta=0 cases force B=F=0 (or are impossible), leaving only the two-value chart.")
    print("The four remaining leading charts are:")
    for mask, eps, ratio, eta, labels in charts:
        print(
            f"  mask={mask:2d} eps(a,c,d,e)={eps}, "
            f"(F/B)^2={ratio}, eta/B^2={eta}: {labels}"
        )
    print("These are leading-order candidates only; higher pi-adic terms remain.")


if __name__ == "__main__":
    main()
