#!/usr/bin/env python3
"""Exact finite-field projective sieve for all degree-20 support-three strata.

For each support S={i,j,k}, the Hasse-witness recurrence eliminates the
polynomial coefficients. The three remaining equations are homogeneous
degree-20 polynomials in the three selected witness variables.

A Groebner basis over F_p whose initial ideal contains a pure power of
each variable proves that the homogeneous system has no nonzero solution
over the algebraic closure of F_p. The p-adic projective-reduction argument
then excludes a nonzero characteristic-zero solution.

This is reproducible computer-assisted mathematics. The Groebner computations
are not yet verified by a Lean proof checker.
"""
from __future__ import annotations

import csv
import itertools
import sys
import time
from collections import Counter
from pathlib import Path

import sympy as sp

DEGREE = 20
PRIMES = (2, 3, 5, 11, 13)
EXPECTED_SUPPORTS = 816
EXPECTED_SYMPY = "1.14.0"
EXPECTED_PRIME_COUNTS = {2: 560, 3: 167, 5: 58, 11: 25, 13: 6}


def residual_equations(support: tuple[int, int, int]):
    """Return f(w_i)=0 after solving D^[i]f(w_i)=0 by descending recursion."""
    if len(support) != 3 or len(set(support)) != 3:
        raise ValueError("support must contain three distinct indices")
    if any(not 1 <= i <= DEGREE - 2 for i in support):
        raise ValueError("support indices must lie in 1,...,18")

    witnesses = {i: sp.Symbol(f"w{i}") for i in support}
    coeff = {DEGREE: sp.Integer(1)}

    # Unsupported derivative orders use the centroid 0 as witness; their
    # coefficients are therefore zero. Supported orders retain witnesses.
    for k in range(DEGREE - 1, -1, -1):
        if k not in witnesses:
            coeff[k] = sp.Integer(0)
        else:
            w = witnesses[k]
            coeff[k] = -sp.expand(sum(
                sp.binomial(j, k) * coeff[j] * w ** (j - k)
                for j in range(k + 1, DEGREE + 1)
            ))

    t = sp.Symbol("t")
    polynomial = t ** DEGREE + sum(coeff[i] * t ** i for i in support)
    variables = tuple(witnesses[i] for i in support)
    residuals = tuple(
        sp.Poly(
            sp.expand(polynomial.subs(t, witnesses[i])),
            *variables,
            domain=sp.ZZ,
        ).as_expr()
        for i in support
    )
    return variables, residuals


def pure_power_exponents(gb, variable_count: int) -> tuple[int | None, ...]:
    """Smallest pure-power leading monomial for each variable in grevlex."""
    leading_exponents = [
        polynomial.LM(order="grevlex").exponents
        for polynomial in gb.polys
    ]
    result = []
    for index in range(variable_count):
        powers = [
            exponent[index]
            for exponent in leading_exponents
            if exponent[index] > 0 and sum(exponent) == exponent[index]
        ]
        result.append(min(powers) if powers else None)
    return tuple(result)


def find_certificate(support: tuple[int, int, int]) -> dict:
    variables, residuals = residual_equations(support)
    for prime in PRIMES:
        generators = [
            sp.Poly(poly, *variables, modulus=prime).as_expr()
            for poly in residuals
        ]
        started = time.perf_counter()
        basis = sp.groebner(
            generators,
            *variables,
            order="grevlex",
            modulus=prime,
            method="f5b",
        )
        elapsed = time.perf_counter() - started
        exponents = pure_power_exponents(basis, len(variables))
        if all(value is not None for value in exponents):
            return {
                "support": support,
                "prime": prime,
                "exponents": exponents,
                "basis_size": len(basis.polys),
                "seconds": elapsed,
            }
    raise RuntimeError(
        f"No projective-exclusion certificate for {support} "
        f"over primes {PRIMES}"
    )


def run(output_path: Path) -> list[dict]:
    if sp.__version__ != EXPECTED_SYMPY:
        raise RuntimeError(
            f"Expected SymPy {EXPECTED_SYMPY}, found {sp.__version__}. "
            "Do not silently change the version for a certificate run."
        )

    supports = list(itertools.combinations(range(1, DEGREE - 1), 3))
    if len(supports) != EXPECTED_SUPPORTS:
        raise AssertionError(f"Expected 816 supports, found {len(supports)}")

    rows = []
    started = time.perf_counter()
    for index, support in enumerate(supports, start=1):
        rows.append(find_certificate(support))
        if index % 50 == 0:
            print(f"checked {index}/{EXPECTED_SUPPORTS} support triples", flush=True)

    prime_counts = Counter(row["prime"] for row in rows)
    if dict(sorted(prime_counts.items())) != EXPECTED_PRIME_COUNTS:
        raise AssertionError(
            f"Prime distribution changed: {dict(sorted(prime_counts.items()))}"
        )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow([
            "i", "j", "k", "prime",
            "pure_power_i", "pure_power_j", "pure_power_k",
            "groebner_basis_size",
        ])
        for row in rows:
            i, j, k = row["support"]
            e1, e2, e3 = row["exponents"]
            writer.writerow([
                i, j, k, row["prime"], e1, e2, e3, row["basis_size"]
            ])

    print(f"certificates: {len(rows)}/{EXPECTED_SUPPORTS}")
    print(f"prime distribution: {dict(sorted(prime_counts.items()))}")
    print(
        "profiles with all three degree-20 pure powers: "
        f"{sum(row['exponents'] == (20, 20, 20) for row in rows)}"
    )
    print(f"maximum pure-power exponent: {max(max(r['exponents']) for r in rows)}")
    print(f"maximum Groebner basis size: {max(r['basis_size'] for r in rows)}")
    print(f"elapsed seconds: {time.perf_counter() - started:.3f}")
    print(f"certificate table: {output_path}")
    return rows


if __name__ == "__main__":
    output = (
        Path(sys.argv[1]) if len(sys.argv) > 1
        else Path(
            "research/casas-alvero/"
            "degree20_support3_projective_certificates.csv"
        )
    )
    run(output)
