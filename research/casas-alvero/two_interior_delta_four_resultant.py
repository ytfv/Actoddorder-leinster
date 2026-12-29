#!/usr/bin/env python3
"""Exact symbolic resultant certificate for the two-interior case, delta=4.

The six possible witness sets T are those left by the descent-set and
two-endpoint restrictions. For each, P_M(A)=0 and Q_M(A)=0 are exactly the
conditions f(0)=f(1)=0 after f^(M)=h and an M-fold root at A are imposed.
The resultants are computed over Q(M). After M=t+2, five numerators have
coefficients of one strict sign; the remaining one has exactly one positive
root in (1,2), certified by Sturm variations 3,3,2,2 at 0,1,2,+infinity.
Therefore no integer M>=2 gives a common A.

Requires SymPy. This is an exact all-M certificate for delta=4, not a proof
for delta>=5 or for three or more interior labels.
"""
import sympy as sp


def sturm_variations(chain, variable, point):
    signs = []
    for polynomial in chain:
        if point == sp.oo:
            value = sp.Poly(polynomial, variable).LC()
        else:
            value = sp.expand(polynomial).subs(variable, point)
        signs.append(1 if value > 0 else -1 if value < 0 else 0)
    nonzero = [s for s in signs if s]
    return sum(1 for left, right in zip(nonzero, nonzero[1:])
               if left * right < 0)


def main():
    M, A, t = sp.symbols("M A t")
    # h(X)=sum c_j X^j, indexed by its exact two-witness set T.
    patterns = {
        (2,):  {0: 0, 1: 0, 2: -6, 3: 0, 4: 1},
        (3,):  {0: 0, 1: -4, 2: 0, 3: 0, 4: 1},
        (2, 3):{0: 0, 1: 8, 2: -6, 3: 0, 4: 1},
        (4,):  {0: -1, 1: 0, 2: 0, 3: 0, 4: 1},
        (2, 4):{0: 5, 1: 0, 2: -6, 3: 0, 4: 1},
        (3, 4):{0: 3, 1: -4, 2: 0, 3: 0, 4: 1},
    }

    exceptional = None
    for T, coefficients in patterns.items():
        P = sum(c * A**j / (M + j) for j, c in coefficients.items())
        Q = 0
        for j, c in coefficients.items():
            S = sum(sp.prod(M + k for k in range(s)) /
                    sp.factorial(s) * A**s for s in range(j + 1))
            rising = sp.prod(M + k for k in range(1, j + 1))
            Q += c * sp.factorial(j) / rising * S

        Ppoly = sp.Poly(sp.cancel(P), A, domain=sp.QQ.frac_field(M))
        Qpoly = sp.Poly(sp.cancel(Q), A, domain=sp.QQ.frac_field(M))
        resultant = sp.together(Ppoly.resultant(Qpoly).as_expr())
        numerator = sp.factor(resultant.as_numer_denom()[0])
        shifted = sp.Poly(
            sp.expand(sp.Poly(numerator, M).as_expr().subs(M, t + 2)), t)
        coeffs = shifted.all_coeffs()

        if T == (2, 4):
            exceptional = shifted
            chain = sp.sturm(shifted.as_expr(), t)
            variations = [sturm_variations(chain, t, point)
                          for point in (0, 1, 2, sp.oo)]
            assert variations == [3, 3, 2, 2], variations
            assert shifted.count_roots(0, 1) == 0
            assert shifted.count_roots(1, 2) == 1
            assert shifted.count_roots(2, sp.oo) == 0
        else:
            assert all(c > 0 for c in coeffs) or all(c < 0 for c in coeffs), (
                T, coeffs)

        print("T =", T)
        print("resultant numerator =", numerator)
        print("shifted coefficient signs =",
              ["+" if c > 0 else "-" for c in coeffs])

    assert exceptional is not None
    print("T=(2,4) Sturm variations at 0,1,2,+inf:",
          [sturm_variations(sp.sturm(exceptional.as_expr(), t), t, p)
           for p in (0, 1, 2, sp.oo)])
    print("delta=4 exact symbolic audit passed")


if __name__ == "__main__":
    main()
