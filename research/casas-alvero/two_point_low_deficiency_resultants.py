#!/usr/bin/env python3
"""All-positive-multiplicity resultant certificates for deficiencies <= 6.

Requires sympy==1.14.0. All polynomial arithmetic and divisor checks are
exact. This proves coprimality for every positive integer M in the finite
deficiency range delta=1,...,5; it does not cover unbounded deficiency.

For a binary endpoint word eps with eps[-1]=0, build its unique monic
Birkhoff polynomial g_eps. Form the reduced endpoint moments Abar, Bbar
from two_point_birkhoff_reduction.md. Their resultant is a rational function
of M. Its denominator has no positive integer zero (the defining endpoint
integrals only introduce factors M+j, j>=0). After clearing denominators
and taking the primitive integer numerator R(M), any positive integer root
must divide R(0). We enumerate every positive divisor of |R(0)| and verify
R(d) != 0. Thus the resultant is nonzero for every M>=1.

The all-zero endpoint word is omitted: g=X^delta, Abar is a nonzero
multiple of X^delta, and Bbar(0) is the positive beta integral
(M-1)! delta!/(M+delta)!, so that pair is visibly coprime.
"""

from __future__ import annotations

import argparse
import hashlib
from collections import defaultdict
from math import comb

import sympy as sp


X, M = sp.symbols("X M")


def endpoint_word_and_coefficients(delta: int, mask: int):
    """Return eps and its exact integer Birkhoff coefficients."""
    if delta < 2 or not 1 <= mask < (1 << (delta - 1)):
        raise ValueError("expected delta >= 2 and a nonzero word ending in 0")
    eps = tuple((mask >> ell) & 1 for ell in range(delta - 1)) + (0,)
    coeffs = [sp.Integer(0)] * (delta + 1)
    coeffs[delta] = sp.Integer(1)
    for ell in range(delta - 1, -1, -1):
        if eps[ell] == 0:
            coeffs[ell] = sp.Integer(0)
        else:
            coeffs[ell] = -sum(
                sp.binomial(j, ell) * coeffs[j]
                for j in range(ell + 1, delta + 1)
            )
    return eps, coeffs


def reduced_endpoint_moments(coeffs: list[sp.Expr]):
    """Return exact Abar(X), Bbar(X) in Q(M)[X]."""
    delta = len(coeffs) - 1
    abar = sum(
        coeffs[j] * X**j / (M + j)
        for j in range(delta + 1)
    )
    bbar = sum(
        (-1)**r
        * sum(
            sp.binomial(j, r) * coeffs[j]
            for j in range(r, delta + 1)
        )
        * (1 - X)**r / (M + r)
        for r in range(delta + 1)
    )
    return abar, bbar


def primitive_resultant(delta: int, mask: int):
    """Return eps and a primitive Z[M] numerator of the resultant."""
    eps, coeffs = endpoint_word_and_coefficients(delta, mask)
    abar, bbar = reduced_endpoint_moments(coeffs)
    resultant = sp.cancel(sp.resultant(abar, bbar, X))
    numerator, denominator = sp.fraction(resultant)
    if numerator == 0 or denominator == 0:
        raise ArithmeticError(
            f"degenerate resultant expression at delta={delta}, mask={mask}"
        )
    rational_poly = sp.Poly(numerator, M, domain=sp.QQ)
    if rational_poly.is_zero:
        raise ArithmeticError("zero resultant numerator")
    _, integer_poly = rational_poly.clear_denoms()
    _, primitive = integer_poly.primitive()
    if primitive.LC() < 0:
        primitive = -primitive
    if primitive.TC() == 0:
        raise ArithmeticError(
            f"zero constant term at delta={delta}, word={eps}; "
            "positive-root divisor argument does not apply"
        )
    return eps, primitive


def audit(max_delta: int):
    """Check all nonzero binary words with final digit zero."""
    if not 2 <= max_delta <= 6:
        raise ValueError("--max-delta must be in the proved range 2..6")

    summaries = defaultdict(lambda: {"words": 0, "divisors": 0, "max_deg": 0})
    records = []
    total_divisors = 0

    for delta in range(2, max_delta + 1):
        for mask in range(1, 1 << (delta - 1)):
            eps, poly = primitive_resultant(delta, mask)
            constant = abs(int(poly.TC()))
            positive_divisors = [int(d) for d in sp.divisors(constant)]
            roots = [d for d in positive_divisors if poly.eval(d) == 0]
            if roots:
                raise AssertionError(
                    f"positive integral resultant root at delta={delta}, "
                    f"word={eps}: M={roots}"
                )

            coefficients = [int(a) for a in poly.all_coeffs()]
            digest = hashlib.sha256(
                ",".join(map(str, coefficients)).encode("ascii")
            ).hexdigest()
            records.append(
                (delta, "".join(map(str, eps)), poly.degree(), constant,
                 len(positive_divisors), digest)
            )
            summary = summaries[delta]
            summary["words"] += 1
            summary["divisors"] += len(positive_divisors)
            summary["max_deg"] = max(summary["max_deg"], poly.degree())
            total_divisors += len(positive_divisors)

    print("delta,words,positive_divisors_tested,max_resultant_degree")
    for delta in sorted(summaries):
        s = summaries[delta]
        print(
            f"{delta},{s['words']},{s['divisors']},{s['max_deg']}"
        )
    print(f"TOTAL_WORDS={len(records)}")
    print(f"TOTAL_POSITIVE_DIVISORS_TESTED={total_divisors}")
    print("CERTIFICATE_RECORDS:")
    for record in records:
        delta, word, degree, constant, count, digest = record
        print(
            f"delta={delta} word={word} degree={degree} "
            f"|R(0)|={constant} divisors={count} sha256={digest}"
        )
    print(
        "PASS: every nonzero endpoint word in this deficiency range has "
        "nonzero resultant for every integer M >= 1"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-delta", type=int, default=5)
    args = parser.parse_args()
    audit(args.max_delta)


if __name__ == "__main__":
    main()
