#!/usr/bin/env python3
"""Exact all-M symbolic resultant certificate for the two-interior case,
delta=8.

The 126 permitted witness sets T are generated from:
  * h(0)=0: nonempty T subset {2,...,7}; or
  * h(1)=0: 8 in T, with T != {2,...,8}.

For each T, compute the cleared resultant in Q[M] of the two exact
polynomials P_M(A), Q_M(A) encoding f(0)=f(1)=0. After t=M-2, shift each
resultant numerator by K so all coefficients have one strict sign; check
the finitely many integers t<K exactly. This proves no integer M>=2 can
give a common complex A.

Requires SymPy. This is an exact symbolic certificate for delta=8 only.
"""
import sympy as sp


def coefficients_from_T(delta, T, X):
    b = {0: sp.Integer(1), 1: sp.Integer(0)}
    z = {0: sp.Integer(1)}
    for m in range(2, delta + 1):
        if m in T:
            z[m] = -sum(sp.binomial(m, j) * z.get(j, 0)
                        for j in [0] + sorted(j for j in T if j < m))
            b[m] = z[m]
        else:
            b[m] = sp.Integer(0)
    h = sp.expand(sum(sp.binomial(delta, m) * b[m] * X**(delta-m)
                      for m in range(delta + 1)))
    poly = sp.Poly(h, X)
    return {j: poly.coeff_monomial(X**j) for j in range(delta + 1)}


def cleared_resultant(delta, T, M, A):
    coeffs = coefficients_from_T(delta, T, sp.Symbol("X"))
    # These clearing factors are nonzero for every integer M>=2.
    denominator_P = sp.prod(M + j for j in range(delta + 1))
    denominator_Q = sp.prod(M + k for k in range(1, delta + 1))
    P = 0
    Q = 0
    for j, c in coeffs.items():
        P += c * A**j * sp.cancel(denominator_P / (M + j))
        S = sum(sp.prod(M + k for k in range(s)) /
                sp.factorial(s) * A**s for s in range(j + 1))
        rising = sp.prod(M + k for k in range(1, j + 1))
        Q += c * sp.factorial(j) * S * sp.cancel(denominator_Q / rising)
    ring = sp.QQ.poly_ring(M)
    Ppoly = sp.Poly(sp.expand(P), A, domain=ring)
    Qpoly = sp.Poly(sp.expand(Q), A, domain=ring)
    return sp.Poly(Ppoly.resultant(Qpoly), M)


def main():
    M, A, t, u = sp.symbols("M A t u")
    delta = 8
    middle = list(range(2, delta))
    patterns = []
    for mask in range(1 << len(middle)):
        S = {middle[i] for i in range(len(middle))
             if mask & (1 << i)}
        if S:  # h(0)=0; T empty is excluded by sparse-root multiplicity.
            patterns.append(S)
        if len(S) < len(middle):  # h(1)=0; exclude full T by two-endpoint.
            patterns.append(S | {delta})
    assert len(patterns) == 126

    exceptional = []
    for T in patterns:
        resultant = cleared_resultant(delta, T, M, A)
        p = sp.Poly(sp.expand(resultant.as_expr().subs(M, t + 2)), t)
        found = None
        for K in range(0, 20):
            shifted = sp.Poly(sp.expand(p.as_expr().subs(t, u + K)), u)
            coefficients = shifted.all_coeffs()
            if (all(c > 0 for c in coefficients) or
                    all(c < 0 for c in coefficients)):
                found = K
                break
        assert found is not None, (sorted(T), "no sign shift found")
        values = [p.eval(k) for k in range(found)]
        assert all(value != 0 for value in values), (sorted(T), found, values)
        if found:
            exceptional.append((T, found, values))

    expected = {
        (6, 8): 4,
        (2, 6, 8): 3,
        (3, 6): 1,
        (2, 4, 6, 8): 1,
        (2, 4, 5, 6): 1,
        (4, 7): 1,
        (2, 3, 5, 7): 4,
        (3, 4, 5, 7): 12,
        (2, 3, 4, 5, 7): 1,
        (3, 5, 6, 7): 1,
    }
    assert {tuple(sorted(T)): K for T, K, _ in exceptional} == expected
    print("checked", len(patterns), "witness patterns")
    for T, K, values in exceptional:
        print("exceptional T =", tuple(sorted(T)),
              "shift K =", K, "lower integer values nonzero =", values)
    print("delta=8 exact resultant certificate passed")


if __name__ == "__main__":
    main()
