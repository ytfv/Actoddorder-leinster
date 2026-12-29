#!/usr/bin/env python3
"""Exact exploratory audit of the two-interior-label boundary-root reduction.

For 2 <= M,delta <= 8, enumerate both possible endpoint-witness branches
for h=f^(M), construct h from the exact integer recurrence, integrate M
times, impose an M-fold root at a nonzero boundary point A, and check whether
the resulting f can also vanish at the second interior point w=1.

A constant gcd of the two exact polynomials in A means no complex A can
satisfy both conditions in that tested case. Uses exact rational polynomial
arithmetic only. This finite audit is not a proof for arbitrary M or delta
and does not establish a CA theorem.
"""
import sympy as sp


def case_gcd(M, delta, T, A):
    # h(X)=sum_m binom(delta,m)b_m X^(delta-m), with the exact
    # two-witness recurrence r_m=1 for m in T and r_m=0 otherwise.
    b = {0: sp.Integer(1), 1: sp.Integer(0)}
    z = {0: sp.Integer(1)}
    for m in range(2, delta + 1):
        if m in T:
            z[m] = -sum(sp.binomial(m, j) * z.get(j, 0)
                        for j in [0] + sorted(j for j in T if j < m))
            b[m] = z[m]
        else:
            b[m] = sp.Integer(0)

    # Particular M-fold antiderivative with all low Taylor coefficients
    # zero at 0; f^(M)=h. The free coefficients c_1,...,c_(M-1)
    # are then chosen to make f have multiplicity M at A.
    base_coeff = [sp.Rational(0)] * (M + delta + 1)
    for m in range(delta + 1):
        j = delta - m
        h_j = sp.binomial(delta, m) * b[m]
        base_coeff[M + j] = sp.Rational(
            h_j * sp.factorial(j), sp.factorial(M + j))

    c = {}
    for q in range(M - 1, 0, -1):
        expr = sp.Poly(0, A)
        for power, coefficient in enumerate(base_coeff):
            if power >= q and coefficient:
                expr += sp.Poly(
                    coefficient * sp.factorial(power) /
                    sp.factorial(power - q) * A**(power - q), A)
        for j in range(q + 1, M):
            expr += sp.Poly(
                c[j] * sp.factorial(j) / sp.factorial(j - q) *
                A**(j - q), A)
        c[q] = -expr.as_expr() / sp.factorial(q)

    # f(A)=0 is the remaining multiplicity equation; f(1)=0 is
    # the second interior-root condition. Their numerator gcd must be 1.
    f_at_A = sp.Poly(0, A)
    f_at_1 = sp.Rational(0)
    for power, coefficient in enumerate(base_coeff):
        if coefficient:
            f_at_A += sp.Poly(coefficient * A**power, A)
            f_at_1 += coefficient
    for j in range(1, M):
        f_at_A += sp.Poly(c[j] * A**j, A)
        f_at_1 += c[j]

    numerator_A = sp.Poly(
        sp.together(f_at_A.as_expr()).as_numer_denom()[0], A)
    numerator_1 = sp.Poly(
        sp.together(f_at_1).as_numer_denom()[0], A)
    return sp.gcd(numerator_A, numerator_1)


def audit(max_parameter=8):
    A = sp.symbols("A")
    checked = 0
    for M in range(2, max_parameter + 1):
        for delta in range(2, max_parameter + 1):
            middle = list(range(2, delta))
            for mask in range(1 << len(middle)):
                subset = {middle[i] for i in range(len(middle))
                          if mask & (1 << i)}
                # Branch h(0)=0: the index delta is not assigned to 1.
                for T in (subset, subset | {delta}):
                    common = case_gcd(M, delta, T, A)
                    if common.degree() > 0:
                        raise AssertionError(
                            (M, delta, sorted(T), sp.factor(common.as_expr())))
                    checked += 1
    return checked


if __name__ == "__main__":
    print("exact cases with no common boundary parameter:", audit())
