#!/usr/bin/env python3
"""Projective finite-field exclusion of the remaining high-order witness systems.

This combines the cross-prime witness labels from
degree20_p2_p3_p5_cross_prime_sieve.py with exact Hasse equations of orders
15, 16, 17 and 18 for the six-root profile (1,1,2,5,5,6).

It is conditional on that profile and the p=2,3,5 residue reductions. It does
not prove that the upstream profile list covers every degree-20 counterexample.
"""
from __future__ import annotations

from collections import Counter
from itertools import product

import sympy as sp

from degree20_p2_p3_p5_cross_prime_sieve import validate as validate_residue_sieve

ROOT_MULTIPLICITIES = (1, 1, 2, 5, 5, 6)
PROJECTIVE_PRIMES = (7, 11, 13, 17, 19, 23, 29)
VARIABLES = sp.symbols("a b c d")
A, B, C, D = VARIABLES


def residue_restricted_high_order_witnesses() -> dict[int, tuple[int, ...]]:
    """Get the allowed labels for orders 15--18 from the p2/p3/p5 sieve."""
    configurations, _ = validate_residue_sieve()
    if len(configurations) != 2:
        raise AssertionError("expected exactly two cross-prime configurations")

    allowed = {
        order: configurations[0]["eligible"][order]
        for order in (15, 16, 17, 18)
    }
    if any(
        row["eligible"][order] != allowed[order]
        for row in configurations[1:]
        for order in (15, 16, 17, 18)
    ):
        raise AssertionError("the two p=5 labelings must give the same high-order sets")

    expected = {
        15: (0, 1, 2, 5),
        16: (0, 1, 2),
        17: (0, 1, 2, 3, 4, 5),
        18: (0, 1),
    }
    if allowed != expected:
        raise AssertionError(f"unexpected high-order witness labels: {allowed}")
    return allowed


def build_projective_forms() -> dict[tuple[int, int], sp.Poly]:
    """Build 5^s e_s(Delta_j) in four homogeneous centroid coordinates.

    Root coordinates are
      alpha_0 = 0, alpha_1 = a, alpha_2 = b,
      alpha_3 = -(a + 2b + 5c + 6d)/5,
      alpha_4 = c, alpha_5 = d.
    The centroid relation is built in. Multiplication by 5^s clears
    denominators for p != 5 without changing the zero locus.
    """
    roots = (
        sp.Integer(0),
        A,
        B,
        -(A + 2 * B + 5 * C + 6 * D) / 5,
        C,
        D,
    )
    forms: dict[tuple[int, int], sp.Poly] = {}

    for symmetric_degree in (2, 3, 4, 5):
        for witness_label in range(6):
            elementary = [sp.Integer(1)] + [
                sp.Integer(0)
            ] * symmetric_degree

            for other_label, multiplicity in enumerate(ROOT_MULTIPLICITIES):
                if other_label == witness_label:
                    continue
                difference = sp.expand(
                    roots[witness_label] - roots[other_label]
                )
                for _ in range(multiplicity):
                    for k in range(symmetric_degree, 0, -1):
                        elementary[k] = sp.expand(
                            elementary[k] + difference * elementary[k - 1]
                        )

            scaled = sp.cancel(
                sp.Integer(5) ** symmetric_degree * elementary[symmetric_degree]
            )
            numerator, denominator = sp.fraction(scaled)
            if denominator != 1:
                raise AssertionError(
                    f"denominator did not clear for label={witness_label}, "
                    f"s={symmetric_degree}: {denominator}"
                )
            poly = sp.Poly(numerator, *VARIABLES, domain=sp.ZZ)
            if poly.total_degree() != symmetric_degree:
                raise AssertionError(
                    f"wrong degree at label={witness_label}, s={symmetric_degree}"
                )
            forms[(witness_label, symmetric_degree)] = poly

    return forms


def chart_ideal_is_unit(
    equations: tuple[sp.Poly, ...], prime: int, chart: int
) -> bool:
    """Check one affine chart of P^3 over F_pbar using an exact Groebner basis."""
    chart_variable = VARIABLES[chart]
    remaining = tuple(v for i, v in enumerate(VARIABLES) if i != chart)
    substitution = {chart_variable: sp.Integer(1)}

    reduced_equations = [
        sp.Poly(
            equation.as_expr().subs(substitution),
            *remaining,
            modulus=prime,
        ).as_expr()
        for equation in equations
    ]
    basis = sp.groebner(
        reduced_equations,
        *remaining,
        modulus=prime,
        order="grevlex",
    )
    return len(basis.polys) == 1 and basis.polys[0].as_expr() == 1


def projective_certificate(
    equations: tuple[sp.Poly, ...]
) -> tuple[int, tuple[int, ...]] | None:
    """Find a prime for which all four projective affine charts are empty."""
    for prime in PROJECTIVE_PRIMES:
        chart_results = []
        for chart in range(4):
            if not chart_ideal_is_unit(equations, prime, chart):
                break
            chart_results.append(chart)
        else:
            return prime, tuple(chart_results)
    return None


def run_exclusion() -> dict[tuple[int, int, int, int], int]:
    allowed = residue_restricted_high_order_witnesses()
    forms = build_projective_forms()

    # A tuple is (j_18, j_17, j_16, j_15).
    witness_patterns = tuple(product(
        allowed[18], allowed[17], allowed[16], allowed[15]
    ))
    if len(witness_patterns) != 144:
        raise AssertionError("expected 2*6*3*4 = 144 witness patterns")

    certificates: dict[tuple[int, int, int, int], int] = {}
    for pattern in witness_patterns:
        j18, j17, j16, j15 = pattern
        equations = (
            forms[(j18, 2)],
            forms[(j17, 3)],
            forms[(j16, 4)],
            forms[(j15, 5)],
        )
        certificate = projective_certificate(equations)
        if certificate is None:
            raise AssertionError(
                f"no projective unit-ideal certificate found for {pattern}"
            )
        prime, charts = certificate
        if charts != (0, 1, 2, 3):
            raise AssertionError(f"incomplete projective chart check for {pattern}")
        certificates[pattern] = prime

    expected_histogram = {
        7: 70,
        11: 25,
        13: 14,
        17: 30,
        23: 4,
        29: 1,
    }
    if dict(Counter(certificates.values())) != expected_histogram:
        raise AssertionError("the exact projective certificate histogram changed")
    return certificates


def main() -> None:
    import argparse
    import csv
    from pathlib import Path

    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", help="write one row per projective certificate")
    args = parser.parse_args()

    certificates = run_exclusion()
    histogram = dict(sorted(Counter(certificates.values()).items()))
    print("Degree-20 six-root high-order projective exclusion")
    print("Profile: (1,1,2,5,5,6); centroid root is label 0.")
    print("High-order witness labels:")
    print("  order 18:", (0, 1))
    print("  order 17:", (0, 1, 2, 3, 4, 5))
    print("  order 16:", (0, 1, 2))
    print("  order 15:", (0, 1, 2, 5))
    print("Witness patterns checked:", len(certificates))
    print("For each pattern, all four projective charts have Groebner basis {1}.")
    print("Certificate-prime histogram:", histogram)
    print("Per-pattern certificates:")
    for pattern, prime in sorted(certificates.items()):
        print(f"  {pattern}: p={prime}")
    if args.csv:
        output = Path(args.csv)
        output.parent.mkdir(parents=True, exist_ok=True)
        with output.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("j18", "j17", "j16", "j15", "prime", "unit_charts"))
            for pattern, prime in sorted(certificates.items()):
                writer.writerow((*pattern, prime, "0;1;2;3"))
        print("Wrote certificate index:", output)
    print("PASS: all 144 high-order witness systems are projectively empty")
    print("under the stated residue and p-adic hypotheses.")


if __name__ == "__main__":
    main()
