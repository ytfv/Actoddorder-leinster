#!/usr/bin/env python3
"""Exact exploratory audit of the two-interior-label boundary-root reduction.

For 2 <= M,delta <= 5, enumerate both possible endpoint-witness branches
for h=f^(M), construct h from the exact triangular recurrence, integrate M
times, impose an M-fold root at a nonzero boundary point A, and check whether
the resulting f can also vanish at the second interior point w=1.

A constant gcd of the two exact polynomials in A means no complex A can
satisfy both conditions in that tested case. This finite audit is not a proof
for arbitrary M or delta and does not establish a CA theorem.
"""
import sympy as sp


def build_h(delta, T, x):
    b = {0: sp.Integer(1), 1: sp.Integer(0)}
    z = {0: sp.Integer(1)}
    for m in range(2, delta + 1):
        if m in T:
            z[m] = -sum(sp.binomial(m, j) * z.get(j, 0)
                        for j in [0] + sorted(j for j in T if j < m))
            b[m] = z[m]
        else:
            b[m] = sp.Integer(0)
    return sp.expand(sum(sp.binomial(delta, m) * b[m] * x**(delta-m)
                         for m in range(delta + 1)))


def audit_case(M, delta, T, x, A):
    h = build_h(delta, T, x)
    # Particular M-fold antiderivative with zero derivatives of orders
    # 0,...,M-1 at x=0; then add the free low-degree integration polynomial.
    hpoly = sp.Poly(h, x)
    base = sp.expand(sum(hpoly.coeff_monomial(x**j) *
                         sp.factorial(j) / sp.factorial(M+j) * x**(M+j)
                         for j in range(delta + 1)))
    c = sp.symbols(f"c1:{M}")
    f = base + sum(c[j-1] * x**j for j in range(1, M))

    # The equations f^(q)(A)=0 for q=1,...,M-1 uniquely determine c_j
    # when A != 0. The q=0 equation is then one polynomial condition.
    derivative_eqs = [sp.diff(f, x, q).subs(x, A) for q in range(1, M)]
    solutions = sp.solve(derivative_eqs, c, dict=True)
    if len(solutions) != 1:
        raise AssertionError((M, delta, T, "integration system not unique"))
    fA = sp.together(f.subs(solutions[0]).subs(x, A))
    f1 = sp.together(f.subs(solutions[0]).subs(x, 1))

    numA = sp.Poly(sp.fraction(fA)[0], A)
    num1 = sp.Poly(sp.fraction(f1)[0], A)
    common = sp.gcd(numA, num1)
    if common.degree() > 0:
        raise AssertionError((M, delta, T, "common boundary parameter",
                              sp.factor(common.as_expr())))
    return h, sp.factor(numA.as_expr()), sp.factor(num1.as_expr())


def audit(max_parameter=5):
    x, A = sp.symbols("x A")
    checked = 0
    for M in range(2, max_parameter + 1):
        for delta in range(2, max_parameter + 1):
            middle = list(range(2, delta))
            for mask in range(1 << len(middle)):
                subset = {middle[i] for i in range(len(middle))
                          if mask & (1 << i)}
                # Branch h(0)=0: delta is not assigned to w.
                audit_case(M, delta, subset, x, A)
                checked += 1
                # Branch h(w)=0: delta is assigned to w.
                T = subset | {delta}
                audit_case(M, delta, T, x, A)
                checked += 1
    return checked


if __name__ == "__main__":
    print("exact cases with no common boundary parameter:", audit())
