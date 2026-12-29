#!/usr/bin/env python3
"""Exact fraction-free resultant certificates for deficiencies delta <= 7.

Requires sympy==1.14.0. All arithmetic is over exact integer polynomial
rings; no floating-point calculations are used.

For every nonzero binary endpoint word eps with eps[-1]=0, let Abar and
Bbar be the reduced endpoint-integral polynomials from
two_interior_birkhoff_reduction.md. Put D(M)=product_{j=0}^delta (M+j).
Then A=D*Abar and B=D*Bbar belong to Z[M][X], and
  Res_X(A,B) = D(M)^(2*delta) Res_X(Abar,Bbar).
For positive integer M, D(M) is nonzero, so the two resultants have
identical zero sets there.

The fraction-free subresultant algorithm computes the left-hand side in
Z[M]. Strip all factors M+j (j=0,...,delta): their roots are nonpositive
integers, so this does not change positive-integer roots. The remaining
primitive integer polynomial has nonzero constant term. By the
rational-root theorem, every positive integer root divides the absolute
constant term. The verifier enumerates every positive divisor and confirms
that none is a root.

The all-zero endpoint word is coprime directly: g=X^delta, Abar is a
nonzero multiple of X^delta, and Bbar(0) is the positive beta integral
(M-1)! delta!/(M+delta)!.

This proves endpoint-integral coprimality for all M>=1 and delta<=7. It
does not cover unbounded deficiency or three-or-more-interior-root cases.
"""

from __future__ import annotations

import argparse
import hashlib
from collections import defaultdict
from math import comb

import sympy as sp


X, M = sp.symbols("X M")
COEFF_RING = sp.ZZ.poly_ring(M)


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


def primitive_positive_root_test_polynomial(delta: int, mask: int):
    """Compute an integer polynomial with exactly the same positive roots
    as the endpoint resultant.
    """
    eps, coeffs = endpoint_word_and_coefficients(delta, mask)
    abar, bbar = reduced_endpoint_moments(coeffs)
    common_denominator = sp.prod(M + j for j in range(delta + 1))

    a_num = sp.Poly(
        sp.expand(sp.cancel(abar * common_denominator)),
        X,
        domain=COEFF_RING,
    )
    b_num = sp.Poly(
        sp.expand(sp.cancel(bbar * common_denominator)),
        X,
        domain=COEFF_RING,
    )
    resultant = sp.Poly(a_num.resultant(b_num), M, domain=sp.ZZ)
    if resultant.is_zero:
        raise ArithmeticError(
            f"identically zero resultant: delta={delta}, word={eps}"
        )

    # Remove only factors whose roots are 0,-1,...,-delta. None is positive.
    for j in range(delta + 1):
        factor = sp.Poly(M + j, M, domain=sp.ZZ)
        while resultant.degree() > 0 and resultant.eval(-j) == 0:
            resultant = resultant.exquo(factor)

    _, primitive = resultant.primitive()
    if primitive.is_zero or primitive.TC() == 0:
        raise ArithmeticError(
            f"could not obtain nonzero constant term: delta={delta}, word={eps}"
        )
    if primitive.LC() < 0:
        primitive = -primitive
    return eps, primitive


def audit(max_delta: int):
    """Check every nonzero binary word with final digit zero."""
    if not 2 <= max_delta <= 7:
        raise ValueError("--max-delta must be in the proved range 2..7")

    summaries = defaultdict(lambda: {"words": 0, "divisors": 0, "max_deg": 0})
    records = []
    total_divisors = 0

    for delta in range(2, max_delta + 1):
        for mask in range(1, 1 << (delta - 1)):
            eps, polynomial = primitive_positive_root_test_polynomial(
                delta, mask
            )
            constant = abs(int(polynomial.TC()))
            positive_divisors = [int(d) for d in sp.divisors(constant)]
            roots = [d for d in positive_divisors if polynomial.eval(d) == 0]
            if roots:
                raise AssertionError(
                    f"positive integral resultant root at delta={delta}, "
                    f"word={eps}: M={roots}"
                )

            coefficients = [int(a) for a in polynomial.all_coeffs()]
            digest = hashlib.sha256(
                ",".join(map(str, coefficients)).encode("ascii")
            ).hexdigest()
            records.append(
                (delta, "".join(map(str, eps)), polynomial.degree(), constant,
                 len(positive_divisors), digest)
            )
            summary = summaries[delta]
            summary["words"] += 1
            summary["divisors"] += len(positive_divisors)
            summary["max_deg"] = max(
                summary["max_deg"], polynomial.degree()
            )
            total_divisors += len(positive_divisors)

    print("delta,words,positive_divisors_tested,max_resultant_degree")
    for delta in sorted(summaries):
        s = summaries[delta]
        print(f"{delta},{s['words']},{s['divisors']},{s['max_deg']}")
    print(f"TOTAL_WORDS={len(records)}")
    print(f"TOTAL_POSITIVE_DIVISORS_TESTED={total_divisors}")
    print("CERTIFICATE_RECORDS:")
    for delta, word, degree, constant, count, digest in records:
        print(
            f"delta={delta} word={word} degree={degree} "
            f"|R(0)|={constant} divisors={count} sha256={digest}"
        )
    print(
        "PASS: all nonzero endpoint words in this deficiency range have "
        "nonzero endpoint resultant for every integer M >= 1"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-delta", type=int, default=7)
    args = parser.parse_args()
    audit(args.max_delta)


if __name__ == "__main__":
    main()
