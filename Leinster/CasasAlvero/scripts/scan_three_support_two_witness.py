#!/usr/bin/env python3
"""Exact bounded scan for three support terms and exactly two witnesses.

The scan uses the Hasse-derivative recurrence described in ATTACK-001.md.
All calculations take place in QQ[t]; no floating-point arithmetic is used.

Example:
    python -m pip install sympy==1.14.0
    python Leinster/CasasAlvero/scripts/scan_three_support_two_witness.py --max-degree 24
"""

from __future__ import annotations

import argparse
from itertools import combinations
from typing import Iterable

import sympy as sp


def witness_assignments() -> Iterable[tuple[int, int]]:
    """Return the three assignments after normalizing theta_a = 1.

    0 denotes the normalized witness 1; 1 denotes the second witness t.
    At least one of b,c must use t, so the all-zero assignment is excluded.
    """
    return ((0, 1), (1, 0), (1, 1))


def equations_for_pattern(
    degree: int,
    support: tuple[int, int, int],
    assignment: tuple[int, int],
    t: sp.Symbol,
) -> tuple[sp.Poly, sp.Poly]:
    """Build Phi_1(t)=G(1) and Phi_2(t)=G(t) exactly over QQ[t]."""
    a, b, c = support
    wb, wc = assignment
    witnesses = {
        a: sp.Integer(1),
        b: sp.Integer(1) if wb == 0 else t,
        c: sp.Integer(1) if wc == 0 else t,
    }

    # a_0=1. Coefficients not in support are zero, so only earlier
    # support indices contribute to the triangular recurrence.
    coefficients: dict[int, sp.Expr] = {0: sp.Integer(1)}
    for m in support:
        theta = witnesses[m]
        coefficients[m] = sp.expand(
            -sum(
                sp.binomial(degree - j, m - j) * a_j * theta ** (m - j)
                for j, a_j in coefficients.items()
                if j < m
            )
        )

    a_a = coefficients[a]
    a_b = coefficients[b]
    a_c = coefficients[c]

    phi_1_expr = sp.expand(1 + a_a + a_b + a_c)
    phi_2_expr = sp.expand(
        t**c + a_a * t ** (c - a) + a_b * t ** (c - b) + a_c
    )

    return (
        sp.Poly(phi_1_expr, t, domain=sp.QQ),
        sp.Poly(phi_2_expr, t, domain=sp.QQ),
    )


def scan(min_degree: int, max_degree: int) -> tuple[int, list[tuple]]:
    """Scan all supports and two-witness patterns in the requested range."""
    t = sp.Symbol("t")
    checked = 0
    failures: list[tuple] = []

    for degree in range(min_degree, max_degree + 1):
        for support in combinations(range(2, degree), 3):
            for assignment in witness_assignments():
                phi_1, phi_2 = equations_for_pattern(
                    degree, support, assignment, t
                )
                common_factor = sp.gcd(phi_1, phi_2)
                checked += 1

                if common_factor.degree() > 0:
                    failures.append(
                        (
                            degree,
                            support,
                            assignment,
                            common_factor.monic(),
                            phi_1,
                            phi_2,
                        )
                    )

    return checked, failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-degree", type=int, default=5)
    parser.add_argument("--max-degree", type=int, default=24)
    args = parser.parse_args()

    if args.min_degree < 5:
        parser.error("--min-degree must be at least 5 for a three-element support")
    if args.max_degree < args.min_degree:
        parser.error("--max-degree must be >= --min-degree")

    checked, failures = scan(args.min_degree, args.max_degree)

    if failures:
        print(
            f"degrees {args.min_degree}..{args.max_degree}: "
            f"checked {checked} witness assignments; "
            f"nonconstant gcds: {len(failures)}"
        )
        for degree, support, assignment, gcd_poly, phi_1, phi_2 in failures:
            print(
                f"\nCOUNTERPATTERN: d={degree}, S={support}, "
                f"(w_b,w_c)={assignment}"
            )
            print(f"gcd = {gcd_poly.as_expr()}")
            print(f"Phi_1 = {phi_1.as_expr()}")
            print(f"Phi_2 = {phi_2.as_expr()}")
        return 1

    print(
        f"degrees {args.min_degree}..{args.max_degree}: "
        f"checked {checked} witness assignments; nonconstant gcds: 0"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
