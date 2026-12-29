#!/usr/bin/env python3
"""Exact QQ audit of the two-endpoint Birkhoff reduction.

Requires sympy==1.14.0.  No floating-point arithmetic is used.

The script checks:
  * the descending recurrence for every binary endpoint word through
    --max-delta-sturm;
  * that every derivative of the resulting Birkhoff polynomial has no
    root in (0,1), using exact Sturm root counts after removing endpoint
    factors;
  * coprimality of the two endpoint-integral polynomials for all tested
    (delta, M, word) triples.

The finite gcd audit is not an all-degree proof.  A nontrivial gcd would
produce an exact Casas--Alvero counterexample by the construction in the
companion Markdown note.  The universal coprimality statement remains open.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb

import sympy as sp


X = sp.Symbol("X")
X_POLY = sp.Poly(X, X, domain=sp.QQ)
X_MINUS_ONE_POLY = sp.Poly(X - 1, X, domain=sp.QQ)


def poly_from_low_coefficients(coefficients: list[Fraction]) -> sp.Poly:
    """Build a QQ polynomial from coefficients listed in ascending order."""
    terms = {
        (degree,): sp.Rational(value.numerator, value.denominator)
        for degree, value in enumerate(coefficients)
        if value
    }
    return sp.Poly.from_dict(terms, (X,), domain=sp.QQ)


def birkhoff_coefficients(word: tuple[int, ...]) -> list[Fraction]:
    r"""Return c_j for g(X)=sum c_j X^j, with c_delta=1.

    The condition g^[ell](0)=0 gives c_ell=0.
    The condition g^[ell](1)=0 gives
        c_ell = -sum_{j>ell} binom(j,ell)c_j.
    Here g^[ell] denotes the Hasse derivative.
    """
    delta = len(word)
    if delta < 1 or any(bit not in (0, 1) for bit in word):
        raise ValueError("word must be a nonempty binary tuple")

    coefficients = [Fraction(0) for _ in range(delta + 1)]
    coefficients[delta] = Fraction(1)

    for ell in range(delta - 1, -1, -1):
        if word[ell] == 0:
            coefficients[ell] = Fraction(0)
        else:
            coefficients[ell] = -sum(
                Fraction(comb(j, ell)) * coefficients[j]
                for j in range(ell + 1, delta + 1)
            )

    return coefficients


def endpoint_integral_polynomials(
    coefficients: list[Fraction], multiplicity: int
) -> tuple[sp.Poly, sp.Poly]:
    r"""Return the reduced endpoint moment polynomials Abar and Bbar.

    With g(X)=sum c_j X^j and M=multiplicity:
        A(X) = integral_0^X t^(M-1) g(t) dt = X^M Abar(X),
        B(X) = integral_X^1 (1-t)^(M-1) g(t) dt
             = (1-X)^M Bbar(X).

    Exact coefficient formulas:
        Abar(X) = sum_j c_j X^j/(M+j),
        Bbar(X) = sum_r (-1)^r g^[r](1)(1-X)^r/(M+r).
    """
    if multiplicity < 1:
        raise ValueError("multiplicity must be positive")

    delta = len(coefficients) - 1

    a_coefficients = [
        coefficients[j] / (multiplicity + j)
        for j in range(delta + 1)
    ]

    # Taylor/Hasse coefficients of g at 1.
    at_one = [
        sum(
            Fraction(comb(j, r)) * coefficients[j]
            for j in range(r, delta + 1)
        )
        for r in range(delta + 1)
    ]

    # Expand Bbar = sum_r (-1)^r g^[r](1)(1-X)^r/(M+r).
    b_coefficients = []
    for power in range(delta + 1):
        coefficient = Fraction(0)
        for r in range(power, delta + 1):
            coefficient += (
                Fraction((-1) ** (r + power) * comb(r, power))
                * at_one[r]
                / (multiplicity + r)
            )
        b_coefficients.append(coefficient)

    return (
        poly_from_low_coefficients(a_coefficients),
        poly_from_low_coefficients(b_coefficients),
    )


def remove_endpoint_roots(poly: sp.Poly) -> sp.Poly:
    """Remove all factors X and (X-1), preserving exact coefficients."""
    result = poly
    while result.degree() > 0 and result.eval(0) == 0:
        result = result.exquo(X_POLY)
    while result.degree() > 0 and result.eval(1) == 0:
        result = result.exquo(X_MINUS_ONE_POLY)
    return result


def verify_birkhoff_sturm(max_delta: int) -> tuple[int, int]:
    """Check every word with final endpoint 0 and every derivative."""
    if max_delta < 1:
        raise ValueError("max_delta must be at least 1")

    words_checked = 0
    derivative_checks = 0

    for delta in range(1, max_delta + 1):
        for mask in range(1 << (delta - 1)):
            word = tuple((mask >> ell) & 1 for ell in range(delta - 1)) + (0,)
            coefficients = birkhoff_coefficients(word)
            g = poly_from_low_coefficients(coefficients)

            for ell, endpoint in enumerate(word):
                derivative = sp.Poly(
                    sp.diff(g.as_expr(), X, ell), X, domain=sp.QQ
                )
                if derivative.eval(endpoint) != 0:
                    raise AssertionError(
                        f"endpoint equation failed: delta={delta}, "
                        f"word={word}, derivative={ell}"
                    )

                interior_part = remove_endpoint_roots(derivative)
                if (
                    interior_part.degree() > 0
                    and interior_part.count_roots(0, 1) != 0
                ):
                    raise AssertionError(
                        f"interior derivative root found: delta={delta}, "
                        f"word={word}, derivative={ell}, "
                        f"factor={interior_part.as_expr()}"
                    )
                derivative_checks += 1

            words_checked += 1

    return words_checked, derivative_checks


def audit_coprimality(
    max_delta: int, max_multiplicity: int
) -> tuple[int, tuple[int, tuple[int, ...], int, sp.Expr] | None]:
    """Exact gcd audit, omitting the all-zero word (proved trivial)."""
    if max_delta < 2 or max_multiplicity < 1:
        raise ValueError("need max_delta >= 2 and max_multiplicity >= 1")

    cases = 0
    first_common = None

    for delta in range(2, max_delta + 1):
        # The final entry is 0, forced by the centroid root of the
        # (n-1)-st derivative.  The all-zero word is elementary:
        # g=X^delta and Abar is a nonzero multiple of X^delta, while
        # Bbar(0)=integral_0^1 (1-t)^(M-1)t^delta dt > 0.
        for mask in range(1, 1 << (delta - 1)):
            word = tuple((mask >> ell) & 1 for ell in range(delta - 1)) + (0,)
            coefficients = birkhoff_coefficients(word)

            for multiplicity in range(1, max_multiplicity + 1):
                a_bar, b_bar = endpoint_integral_polynomials(
                    coefficients, multiplicity
                )
                common = sp.gcd(a_bar, b_bar)
                cases += 1
                if common.degree() > 0:
                    first_common = (
                        delta,
                        word,
                        multiplicity,
                        common.as_expr(),
                    )
                    return cases, first_common

    return cases, first_common


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-delta-sturm", type=int, default=10)
    parser.add_argument("--max-delta-gcd", type=int, default=11)
    parser.add_argument("--max-multiplicity", type=int, default=15)
    args = parser.parse_args()

    words, derivative_checks = verify_birkhoff_sturm(args.max_delta_sturm)
    print(
        f"PASS: {words} Birkhoff endpoint words and {derivative_checks} "
        "exact derivative/Sturm checks"
    )

    gcd_cases, common = audit_coprimality(
        args.max_delta_gcd, args.max_multiplicity
    )
    if common is not None:
        delta, word, multiplicity, factor = common
        raise SystemExit(
            "COMMON FACTOR FOUND: "
            f"delta={delta}, word={word}, M={multiplicity}, gcd={factor}"
        )
    print(
        f"PASS: {gcd_cases} exact QQ gcd checks; no common factor found "
        f"(delta=2..{args.max_delta_gcd}, "
        f"M=1..{args.max_multiplicity})"
    )
    print(
        "LIMITATION: finite audit only; universal coprimality and the "
        "unrestricted Casas--Alvero conjecture remain unproved."
    )


if __name__ == "__main__":
    main()
