#!/usr/bin/env python3
"""Finite-field projective certificates: degree-20 support-four, 3 witnesses.

The centroid-simple-root reduction (Jandhyala, Lemma 2.1 at p=19) forces
reverse support index 19 to occur. Thus the relevant supports are
{a,b,c,19}, 2 <= a < b < c <= 18: 680 supports.

For each support, normalize the first witness to 1. If exactly three
distinct nonzero witness values occur, swapping the two remaining values
gives six canonical assignments. The three root equations are
G(1)=G(lambda)=G(mu)=0.

A certificate prime p proves that the corresponding three homogenized
equations have no common projective zero over the algebraic closure of F_p:
* two resultants in mu have gcd 1 in F_p[lambda], ruling out affine points;
* the three leading binary forms have gcd 1 on lambda=1 at infinity,
  and do not all vanish at [lambda:mu]=[0:1].

Since the homogenized system is projective over Z, a nonempty
characteristic-zero fibre would specialize to a nonempty projective fibre
at every prime. An empty fibre at p therefore excludes a characteristic-zero
solution. All coefficient and finite-field arithmetic is exact.

Requires SymPy 1.14.0.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from itertools import combinations
from math import comb
from pathlib import Path

import sympy as sp
from sympy.polys.domains import GF
from sympy.polys.rings import ring

LAMBDA, MU = sp.symbols("lambda mu")
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127)
PATTERNS = (
    (LAMBDA, MU, 1),
    (LAMBDA, MU, LAMBDA),
    (LAMBDA, MU, MU),
    (LAMBDA, 1, MU),
    (LAMBDA, LAMBDA, MU),
    (1, LAMBDA, MU),
)
RINGS = {p: ring("mu,lambda", GF(p))[0] for p in PRIMES}


def build_root_equations(
    support: tuple[int, int, int, int],
    pattern: tuple[object, object, object],
) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """Return G(1), G(lambda), G(mu) by the triangular Hasse recurrence."""
    coefficients: dict[int, sp.Expr] = {0: sp.Integer(1)}
    witnesses = (sp.Integer(1),) + pattern
    for m, witness in zip(support, witnesses):
        recurrence_sum = sp.Integer(0)
        for j, coefficient in coefficients.items():
            if j < m:
                recurrence_sum += (
                    comb(20 - j, m - j) * coefficient * witness ** (m - j)
                )
        coefficients[m] = sp.expand(-recurrence_sum)

    d = support[-1]
    equations = []
    for root in (sp.Integer(1), LAMBDA, MU):
        value = root**d
        for m in support:
            value += coefficients[m] * root ** (d - m)
        equations.append(sp.expand(value))
    return tuple(equations)  # type: ignore[return-value]


def preprocess(
    equations: tuple[sp.Expr, sp.Expr, sp.Expr],
) -> tuple[
    list[list[tuple[tuple[int, int], int]]],
    list[list[tuple[tuple[int, int], int]]],
    list[int],
]:
    """Cache integer polynomial terms and leading homogeneous terms."""
    equation_terms = []
    leading_terms = []
    exceptional_values = []
    for equation in equations:
        poly = sp.Poly(equation, MU, LAMBDA, domain=sp.ZZ)
        terms = [(tuple(monomial), int(coefficient)) for monomial, coefficient in poly.terms()]
        equation_terms.append(terms)

        total_degree = poly.total_degree()
        top = [
            (tuple(monomial), int(coefficient))
            for monomial, coefficient in poly.terms()
            if sum(monomial) == total_degree
        ]
        leading_terms.append(top)
        # The value of a homogeneous binary form at [lambda:mu]=[0:1].
        exceptional_values.append(
            next((coefficient for monomial, coefficient in top
                  if monomial == (total_degree, 0)), 0)
        )
    return equation_terms, leading_terms, exceptional_values


def no_common_zero_at_infinity(
    leading_terms: list[list[tuple[tuple[int, int], int]]],
    exceptional_values: list[int],
    prime: int,
) -> bool:
    """Check the top forms on the projective line at infinity."""
    univariate = []
    for terms in leading_terms:
        coefficients = {
            (monomial[0],): coefficient % prime
            for monomial, coefficient in terms
            if coefficient % prime
        }
        univariate.append(
            sp.Poly.from_dict(coefficients, (MU,), modulus=prime)
        )

    common = sp.gcd(sp.gcd(univariate[0], univariate[1]), univariate[2])
    if common.is_zero or common.degree() > 0:
        return False

    # lambda=0 leaves only the projective point [0:1].
    return any(value % prime for value in exceptional_values)


def as_finite_field_polynomial(
    polynomial_ring,
    terms: list[tuple[tuple[int, int], int]],
    prime: int,
):
    coefficients = {
        monomial: coefficient % prime
        for monomial, coefficient in terms
        if coefficient % prime
    }
    return polynomial_ring.from_dict(coefficients)


def no_affine_common_zero(
    equation_terms: list[list[tuple[tuple[int, int], int]]],
    prime: int,
) -> bool:
    """Two resultants have gcd 1, so no common affine (lambda,mu) exists."""
    polynomial_ring = RINGS[prime]
    f_one, f_lambda, f_mu = [
        as_finite_field_polynomial(polynomial_ring, terms, prime)
        for terms in equation_terms
    ]
    resultant_one_lambda = f_one.resultant(f_lambda)
    resultant_one_mu = f_one.resultant(f_mu)
    common = resultant_one_lambda.gcd(resultant_one_mu)
    return not common.is_zero and common.degree() == 0


def certificate_prime(equations) -> int | None:
    terms, leading, exceptional = preprocess(equations)
    for prime in PRIMES:
        if not no_common_zero_at_infinity(leading, exceptional, prime):
            continue
        if no_affine_common_zero(terms, prime):
            return prime
    return None


def supports_with_first_index(first_index: int):
    if not 2 <= first_index <= 16:
        raise ValueError("first_index must lie between 2 and 16")
    for middle, largest in combinations(range(first_index + 1, 19), 2):
        yield (first_index, middle, largest, 19)


def scan(first_index: int, csv_path: Path | None = None):
    prime_counts: Counter[int] = Counter()
    rows: list[dict[str, int | str]] = []
    support_count = 0
    case_count = 0

    for support in supports_with_first_index(first_index):
        support_count += 1
        for pattern_number, pattern in enumerate(PATTERNS, start=1):
            equations = build_root_equations(support, pattern)
            prime = certificate_prime(equations)
            if prime is None:
                raise AssertionError(
                    f"no projective certificate for support={support}, "
                    f"pattern={pattern_number}"
                )
            prime_counts[prime] += 1
            case_count += 1
            rows.append(
                {
                    "support": ",".join(map(str, support)),
                    "pattern_number": pattern_number,
                    "pattern": ",".join(map(str, pattern)),
                    "certificate_prime": prime,
                    "affine_resultant_gcd_degree": 0,
                    "infinity_binary_gcd_degree": 0,
                    "infinity_exceptional_point_nonzero": 1,
                }
            )

    expected_supports = comb(18 - first_index, 2)
    expected_cases = 6 * expected_supports
    if support_count != expected_supports:
        raise AssertionError(
            f"enumerated {support_count} supports; expected {expected_supports}"
        )
    if case_count != expected_cases:
        raise AssertionError(
            f"enumerated {case_count} cases; expected {expected_cases}"
        )

    if csv_path is not None:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    return support_count, case_count, prime_counts


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first-index", type=int, required=True)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()

    supports_count, cases_count, prime_counts = scan(args.first_index, args.csv)
    print("degree 20, support size four, exactly three distinct nonzero witnesses")
    print(f"first support index: {args.first_index}")
    print(f"support quadruples: {supports_count}")
    print(f"canonical witness assignments: {cases_count}")
    print("projective finite-field certificates: all cases")
    print(
        "prime counts: "
        + ", ".join(f"p={p}: {n}" for p, n in sorted(prime_counts.items()))
    )
    if args.csv is not None:
        print(f"wrote certificate table: {args.csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
