#!/usr/bin/env python3
"""Exact all-M resultant certificate for exactly two interior labels, delta=7.

SymPy computes resultants over QQ(M)[Y], with no floating-point arithmetic.
The 62 permitted witness sets are derived from the two branches:
  * h(0)=0: nonempty T subset {2,...,6};
  * h(1)=0: 7 in T, with T != {2,...,7} by the two-endpoint theorem.

For 58 patterns, every coefficient of the shifted resultant numerator
(M=u+2) has one strict sign. Four mixed-sign cases are certified by exact
Sturm sequences/factorizations. This proves nonvanishing for every integer
M>=2 in every permitted pattern.
"""
from __future__ import annotations

import argparse
from itertools import combinations
import sympy as sp


def witness_sets(delta: int) -> list[tuple[int, ...]]:
    """All patterns allowed by h(0)=0 or h(1)=0 and the endpoint obstruction."""
    middle = list(range(2, delta))
    result: list[tuple[int, ...]] = []
    for mask in range(1 << len(middle)):
        S = {middle[i] for i in range(len(middle)) if mask & (1 << i)}
        if S:
            result.append(tuple(sorted(S)))
        if S != set(middle):
            result.append(tuple(sorted(S | {delta})))
    return result


def h_coefficients(delta: int, T: tuple[int, ...]) -> dict[int, sp.Expr]:
    """Return coefficients h_r of h(X)=sum_r h_r X^r from the exact recurrence."""
    selected = set(T)
    z: dict[int, sp.Expr] = {0: sp.Integer(1)}
    b: dict[int, sp.Expr] = {0: sp.Integer(1), 1: sp.Integer(0)}
    for m in range(2, delta + 1):
        if m in selected:
            earlier = [0] + sorted(j for j in selected if j < m)
            z[m] = -sum(sp.binomial(m, j) * z[j] for j in earlier)
            b[m] = z[m]
        else:
            b[m] = sp.Integer(0)
    return {
        delta - m: sp.binomial(delta, m) * b[m]
        for m in range(delta + 1)
        if b[m] != 0
    }


def inv_binomial_M_j(M: sp.Symbol, j: int) -> sp.Expr:
    """Return 1/binomial(M+j,j), in product form over QQ(M)."""
    if j == 0:
        return sp.Integer(1)
    return sp.factorial(j) / sp.prod(M + t for t in range(1, j + 1))


def endpoint_polynomials(
    delta: int, T: tuple[int, ...], M: sp.Symbol, Y: sp.Symbol
) -> tuple[sp.Poly, sp.Poly]:
    """The exact necessary equations f(0)=f(1)=0 after M-fold root at A."""
    h = h_coefficients(delta, T)
    U = sum(coefficient * Y**r / (M + r)
            for r, coefficient in h.items())
    V = sum(
        coefficient * sp.binomial(r, j) * inv_binomial_M_j(M, j)
        * Y**(r - j) * (1 - Y)**j
        for r, coefficient in h.items()
        for j in range(r + 1)
    )
    K = sp.QQ.frac_field(M)
    return (
        sp.Poly(sp.cancel(U), Y, domain=K),
        sp.Poly(sp.cancel(V), Y, domain=K),
    )


def sturm_variations(
    chain: list[sp.Expr], variable: sp.Symbol, point: sp.Expr
) -> int:
    signs: list[int] = []
    for polynomial in chain:
        if point == sp.oo:
            value = sp.Poly(polynomial, variable).LC()
        else:
            value = sp.expand(polynomial).subs(variable, point)
        if value > 0:
            signs.append(1)
        elif value < 0:
            signs.append(-1)
    return sum(1 for a, b in zip(signs, signs[1:]) if a != b)


def verify_sturm(
    polynomial: sp.Expr,
    variable: sp.Symbol,
    points: tuple[sp.Expr, ...],
    expected: tuple[int, ...],
) -> None:
    chain = sp.sturm(polynomial, variable)
    actual = tuple(sturm_variations(chain, variable, p) for p in points)
    assert actual == expected, (actual, expected)
    for point in points:
        if point != sp.oo:
            assert sp.expand(polynomial).subs(variable, point) != 0


def verify_denominator(denominator: sp.Expr, M: sp.Symbol) -> None:
    """All resultant denominators factor into positive M+j, 1<=j<=7."""
    constant, factors = sp.factor_list(denominator, M)
    assert constant > 0
    for factor, exponent in factors:
        p = sp.Poly(factor, M)
        assert p.degree() == 1 and p.LC() == 1
        assert 1 <= int(p.TC()) <= 7
        assert exponent > 0


def audit(start_index: int = 0, stop_index: int = 62) -> None:
    delta = 7
    M, Y, u = sp.symbols("M Y u")
    patterns = witness_sets(delta)
    assert len(patterns) == 62
    assert set(patterns) == {
        (7,), (2,), (2, 7), (3,), (3, 7), (2, 3), (2, 3, 7),
        (4,), (4, 7), (2, 4), (2, 4, 7), (3, 4), (3, 4, 7),
        (2, 3, 4), (2, 3, 4, 7), (5,), (5, 7), (2, 5), (2, 5, 7),
        (3, 5), (3, 5, 7), (2, 3, 5), (2, 3, 5, 7), (4, 5),
        (4, 5, 7), (2, 4, 5), (2, 4, 5, 7), (3, 4, 5),
        (3, 4, 5, 7), (2, 3, 4, 5), (2, 3, 4, 5, 7), (6,), (6, 7),
        (2, 6), (2, 6, 7), (3, 6), (3, 6, 7), (2, 3, 6),
        (2, 3, 6, 7), (4, 6), (4, 6, 7), (2, 4, 6), (2, 4, 6, 7),
        (3, 4, 6), (3, 4, 6, 7), (2, 3, 4, 6), (2, 3, 4, 6, 7),
        (5, 6), (5, 6, 7), (2, 5, 6), (2, 5, 6, 7), (3, 5, 6),
        (3, 5, 6, 7), (2, 3, 5, 6), (2, 3, 5, 6, 7),
        (4, 5, 6), (4, 5, 6, 7), (2, 4, 5, 6), (2, 4, 5, 6, 7),
        (3, 4, 5, 6), (3, 4, 5, 6, 7), (2, 3, 4, 5, 6),
    }
    assert 0 <= start_index < stop_index <= len(patterns)

    one_sign: list[tuple[int, ...]] = []
    exceptional: dict[tuple[int, ...], sp.Poly] = {}
    for index in range(start_index, stop_index):
        T = patterns[index]
        U, V = endpoint_polynomials(delta, T, M, Y)
        assert U.degree() == V.degree() == delta
        assert sp.factor(U.LC() - 1 / (M + delta)) == 0
        assert sp.factor(V.LC() - M / (M + delta)) == 0

        resultant = U.resultant(V).as_expr()
        numerator, denominator = sp.fraction(sp.cancel(resultant))
        verify_denominator(denominator, M)
        shifted = sp.Poly(
            sp.expand(sp.Poly(numerator, M).as_expr().subs(M, u + 2)), u
        )
        signs = [int(sp.sign(c)) for c in shifted.all_coeffs() if c != 0]
        if len(set(signs)) == 1:
            one_sign.append(T)
        else:
            exceptional[T] = shifted
        print(f"{index + 1:02d}/62 T={T}: shifted coefficient signs "
              f"{''.join('+' if s > 0 else '-' for s in signs)}")

    if start_index != 0 or stop_index != 62:
        print(f"Partial exact run complete: {start_index}..{stop_index - 1}.")
        return

    expected_exceptions = {
        (5, 7), (3, 5, 7), (2, 3, 4, 6), (2, 3, 5, 6)
    }
    assert set(exceptional) == expected_exceptions
    assert len(one_sign) == 58
    print("58 fixed-sign patterns; four Sturm cases remain.")

    verify_sturm(exceptional[(5, 7)].as_expr(), u,
                 (0, 1, sp.oo), (18, 17, 17))
    verify_sturm(exceptional[(3, 5, 7)].as_expr(), u,
                 (0, 1, 2, 3, sp.oo), (17, 17, 17, 16, 16))

    # T={2,3,4,6}: the numerator factors into a negative-discriminant
    # quadratic in M and one degree-40 factor.
    U, V = endpoint_polynomials(delta, (2, 3, 4, 6), M, Y)
    num_246, _ = sp.fraction(sp.cancel(U.resultant(V).as_expr()))
    _, factors_246 = sp.factor_list(num_246, M)
    q2 = next(f for f, _ in factors_246 if sp.Poly(f, M).degree() == 2)
    q40_246 = next(f for f, _ in factors_246 if sp.Poly(f, M).degree() == 40)
    assert sp.discriminant(q2, M) == -380
    q40_246_shifted = sp.expand(q40_246.subs(M, u + 2))
    verify_sturm(q40_246_shifted, u, (0, 1, 4, 5, sp.oo),
                 (14, 13, 13, 12, 12))

    # T={2,3,5,6}: two positive linear factors in M and a degree-40
    # factor with no positive real root after M=u+2.
    U, V = endpoint_polynomials(delta, (2, 3, 5, 6), M, Y)
    num_2356, _ = sp.fraction(sp.cancel(U.resultant(V).as_expr()))
    _, factors_2356 = sp.factor_list(num_2356, M)
    linear_factors = [f for f, _ in factors_2356
                      if sp.Poly(f, M).degree() == 1]
    q40_2356 = next(f for f, _ in factors_2356
                    if sp.Poly(f, M).degree() == 40)
    assert len(linear_factors) == 2
    for factor in linear_factors:
        p = sp.Poly(factor, M)
        assert p.LC() > 0 and p.TC() > 0
    q40_2356_shifted = sp.expand(q40_2356.subs(M, u + 2))
    verify_sturm(q40_2356_shifted, u, (0, sp.oo), (13, 13))

    print("PASS: all 62 exact symbolic resultant numerators are nonzero")
    print("PASS: 58 coefficient-sign cases and four exact Sturm certificates")
    print("The exactly-two-interior-label branch is impossible at delta=7.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-index", type=int, default=0,
                        help="inclusive zero-based pattern index")
    parser.add_argument("--stop-index", type=int, default=62,
                        help="exclusive zero-based pattern index")
    args = parser.parse_args()
    audit(args.start_index, args.stop_index)


if __name__ == "__main__":
    main()
