#!/usr/bin/env python3
"""Exact symbolic all-M resultants for two interior labels, delta=5 and 6.

The recurrence builds every witness pattern T allowed by:
  * h(0)=0: nonempty T subset {2,...,delta-1}; or
  * h(1)=0: delta in T, but T != {2,...,delta} by the two-endpoint obstruction.

For each pattern, the conditions f(0)=f(1)=0 after f^(M)=h and an M-fold
root at A are P_M(A)=Q_M(A)=0. The resultant is computed exactly over Q(M).
After M=t+2, all but one resultant numerators have coefficients of one strict
sign. The two exceptional patterns have Sturm variations certifying that
their only nonnegative real roots lie strictly between consecutive integers.
Thus no integer M>=2 gives a common complex A.

Requires SymPy. This is an exact all-M certificate for delta=5,6 only; it
does not prove the case delta>=7 or handle three or more interior labels.
"""
import sympy as sp


def sturm_variations(chain, variable, point):
    signs = []
    for polynomial in chain:
        value = (sp.Poly(polynomial, variable).LC() if point == sp.oo
                 else sp.expand(polynomial).subs(variable, point))
        signs.append(1 if value > 0 else -1 if value < 0 else 0)
    nonzero = [s for s in signs if s]
    return sum(1 for left, right in zip(nonzero, nonzero[1:])
               if left * right < 0)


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


def resultant_numerator(delta, T, M, A):
    coeffs = coefficients_from_T(delta, T, sp.Symbol("X"))
    P = sum(c * A**j / (M + j) for j, c in coeffs.items())
    Q = 0
    for j, c in coeffs.items():
        S = sum(sp.prod(M + k for k in range(s)) /
                sp.factorial(s) * A**s for s in range(j + 1))
        rising = sp.prod(M + k for k in range(1, j + 1))
        Q += c * sp.factorial(j) / rising * S
    Ppoly = sp.Poly(sp.cancel(P), A, domain=sp.QQ.frac_field(M))
    Qpoly = sp.Poly(sp.cancel(Q), A, domain=sp.QQ.frac_field(M))
    result = sp.together(Ppoly.resultant(Qpoly).as_expr())
    return sp.factor(result.as_numer_denom()[0])


def main():
    M, A, t = sp.symbols("M A t")
    exceptional_expected = {
        5: ({3, 5}, [8, 7, 7, 7, 7, 7]),
        6: ({4, 6}, [12, 11, 11, 10, 10, 10]),
    }
    for delta in (5, 6):
        middle = list(range(2, delta))
        mixed = []
        checked = 0
        for mask in range(1 << len(middle)):
            S = {middle[i] for i in range(len(middle))
                 if mask & (1 << i)}
            patterns = []
            if S:  # h(0)=0 branch
                patterns.append(S)
            if len(S) < len(middle):  # h(1)=0 branch, not all b-witnesses
                patterns.append(S | {delta})
            for T in patterns:
                numerator = resultant_numerator(delta, T, M, A)
                shifted = sp.Poly(
                    sp.expand(sp.Poly(numerator, M).as_expr().subs(M, t+2)), t)
                shifted_coefficients = shifted.all_coeffs()
                if not (all(c > 0 for c in shifted_coefficients) or
                        all(c < 0 for c in shifted_coefficients)):
                    mixed.append((T, shifted))
                checked += 1

        expected_T, expected_variations = exceptional_expected[delta]
        assert len(mixed) == 1, (delta, [sorted(T) for T, _ in mixed])
        T, polynomial = mixed[0]
        assert T == expected_T, (delta, T)
        chain = sp.sturm(polynomial.as_expr(), t)
        variations = [sturm_variations(chain, t, point)
                      for point in (0, 1, 2, 3, 4, sp.oo)]
        assert variations == expected_variations, (delta, variations)
        # All non-exceptional resultants have a coefficient list of one sign;
        # the exceptional one has no nonnegative integer root by the Sturm
        # intervals (0,1), (1,2), (2,3), (3,4), (4,+inf).
        assert polynomial.count_roots(0, 1) == 1
        assert polynomial.count_roots(1, 2) == 0
        if delta == 5:
            assert polynomial.count_roots(2, sp.oo) == 0
        else:
            assert polynomial.count_roots(2, 3) == 1
            assert polynomial.count_roots(3, 4) == 0
            assert polynomial.count_roots(4, sp.oo) == 0
        print(f"delta={delta}: checked {checked} witness patterns; "
              f"exceptional T={sorted(T)}; Sturm variations={variations}")

    print("delta=5,6 exact symbolic resultant audits passed")


if __name__ == "__main__":
    main()
