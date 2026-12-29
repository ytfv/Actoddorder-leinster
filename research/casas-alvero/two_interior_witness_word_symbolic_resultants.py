#!/usr/bin/env python3
"""Symbolic-M resultants for the two-interior witness-word reduction.

Requires SymPy 1.14.0. All calculations are exact over QQ[M,T].
This verifies every binary witness word for deficiencies 2 through 6
and excludes every integer maximum multiplicity M >= 2.
"""

from __future__ import annotations

from itertools import product
from math import factorial

import sympy as sp

M, T = sp.symbols("M T")
COEFF_DOMAIN = sp.QQ.poly_ring(M)
T_POLY = sp.Poly(T, T, domain=COEFF_DOMAIN)
ONE = sp.Poly(1, T, domain=COEFF_DOMAIN)


def binomial_n_j_as_polynomial(delta: int, j: int):
    """The polynomial binomial(M+delta, j) in QQ[M]."""
    numerator = sp.prod(M + delta - h for h in range(j))
    return sp.expand(numerator / factorial(j))


def normalized_coefficients(delta: int, word: tuple[int, ...]):
    """Build b_0,...,b_delta in Z[T] from the exact witness recurrence.

    The first witness is the centroid 1. For k >= 2, word[k-2] = 0
    chooses 1, and word[k-2] = 1 chooses T.
    """
    if len(word) != delta - 1:
        raise ValueError("the binary word must have length delta-1")
    b = [ONE]
    for k in range(1, delta + 1):
        witness = T_POLY if k >= 2 and word[k - 2] else ONE
        current = sp.Poly(0, T, domain=COEFF_DOMAIN)
        for j in range(k):
            current -= sp.binomial(k, j) * b[j] * witness ** (k - j)
        b.append(current)
    return b


def endpoint_polynomials(delta: int, b):
    """Return Phi(1), Phi(T) in QQ[M,T], where n=M+delta."""
    at_one = sp.Poly(0, T, domain=COEFF_DOMAIN)
    at_t = sp.Poly(0, T, domain=COEFF_DOMAIN)
    for j in range(delta + 1):
        factor = sp.Poly(
            binomial_n_j_as_polynomial(delta, j), T, domain=COEFF_DOMAIN
        )
        at_one += factor * b[j]
        at_t += factor * b[j] * T_POLY ** (delta - j)
    return at_one, at_t


def check_resultant(delta: int, word: tuple[int, ...]):
    """Prove the resultant is nonzero at every integer M >= 2."""
    b = normalized_coefficients(delta, word)
    phi_one, phi_t = endpoint_polynomials(delta, b)
    resultant = sp.resultant(phi_one, phi_t, T)
    resultant_m = sp.Poly(sp.expand(resultant.as_expr()), M, domain=sp.QQ)
    if resultant_m.is_zero:
        raise AssertionError(("identically-zero resultant", delta, word))

    _, irreducible_factors = sp.factor_list(resultant_m)
    factor_count = 0
    linear_factor_count = 0
    max_factor_degree = 0

    for factor, exponent in irreducible_factors:
        fp = sp.Poly(factor, M, domain=sp.QQ)
        factor_count += 1
        max_factor_degree = max(max_factor_degree, fp.degree())

        if fp.degree() == 1:
            linear_factor_count += 1
            leading, constant = fp.all_coeffs()
            root = sp.cancel(-constant / leading)
            if root.is_integer and root >= 2:
                raise AssertionError(
                    ("integer root M>=2", delta, word, factor, root)
                )
        # factor_list is the exact irreducible factorization over QQ.
        # An irreducible factor of degree > 1 has no rational, hence no
        # integer, root. The degree-one case was checked above.

    return factor_count, linear_factor_count, max_factor_degree


def main() -> None:
    total_words = 0
    for delta in range(2, 7):
        words = 0
        factors = 0
        linear_factors = 0
        maximum_factor_degree = 0

        for word in product((0, 1), repeat=delta - 1):
            factor_count, linear_count, max_degree = check_resultant(delta, word)
            factors += factor_count
            linear_factors += linear_count
            maximum_factor_degree = max(maximum_factor_degree, max_degree)
            words += 1

        total_words += words
        print(
            f"delta={delta}: words={words}, irreducible factors={factors}, "
            f"linear factors={linear_factors}, max factor degree="
            f"{maximum_factor_degree}; all resultants are nonzero "
            f"for every integer M>=2",
            flush=True,
        )

    print(
        f"TOTAL: {total_words} witness words; every integer M>=2 is excluded "
        f"for deficiencies 2 through 6",
        flush=True,
    )


if __name__ == "__main__":
    main()
