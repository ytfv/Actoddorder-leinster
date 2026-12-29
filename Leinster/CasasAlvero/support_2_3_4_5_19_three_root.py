#!/usr/bin/env python3
"""Exact three-nonzero-witness-root exclusion for gap support (2,3,4,5,19).

For each surjective assignment of the five active Hasse derivatives to
theta_1, theta_2, theta_3, fix the first witness theta_1=1 and write
theta_2=y, theta_3=z. The triangular recurrence determines the coefficients.
A common root of P(1), P(y), P(z) would force two exact univariate
resultants in Q[z] to vanish at the same z. In all 50 assignments their
gcd is 1, so no such configuration exists.

All arithmetic is exact over Q; there is no modular reduction.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
from typing import Any

import sympy as sp

X, Y, Z, T = sp.symbols("x y z t")
GAPS = (2, 3, 4, 5, 19)
DEGREE = 20


def three_root_assignments() -> list[tuple[int, int, int, int, int]]:
    """Surjective assignments with the first derivative witness fixed to theta_1.

    The remaining four active derivatives may use theta_1, theta_2 or
    theta_3. Both theta_2 and theta_3 must occur. Swapping their labels is
    included as a harmless duplicate, so the list is exhaustive.
    """
    assignments = []
    for tail in itertools.product(range(3), repeat=len(GAPS) - 1):
        if 1 in tail and 2 in tail:
            assignments.append((0, *tail))
    return assignments


def triangular_coefficients(
    assignment: tuple[int, int, int, int, int],
) -> list[sp.Expr]:
    """Return a_0,...,a_5 in Q[y,z], with theta_1=1, theta_2=y, theta_3=z."""
    if assignment not in three_root_assignments():
        raise ValueError("assignment must use all three witness roots")
    roots = (sp.Integer(1), Y, Z)
    all_gaps = (0, *GAPS)
    coefficients: list[sp.Expr] = [sp.Integer(1)]

    for k in range(1, len(all_gaps)):
        theta = roots[assignment[k - 1]]
        current = sp.Integer(0)
        for i in range(k):
            exponent = all_gaps[k] - all_gaps[i]
            current -= (
                sp.binomial(DEGREE - all_gaps[i], exponent)
                * coefficients[i]
                * theta**exponent
            )
        coefficients.append(sp.expand(current))
    return coefficients


def root_equations(
    coefficients: list[sp.Expr],
) -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    """Return P(1), P(y)/y, and P(z)/z; y,z are nonzero witnesses."""
    top_gap = GAPS[-1]
    g1 = sp.expand(1 + sum(coefficients[1:]))
    gy = sp.expand(
        Y**top_gap
        + sum(
            coefficients[i] * Y ** (top_gap - GAPS[i - 1])
            for i in range(1, len(coefficients))
        )
    )
    gz = sp.expand(
        Z**top_gap
        + sum(
            coefficients[i] * Z ** (top_gap - GAPS[i - 1])
            for i in range(1, len(coefficients))
        )
    )
    return g1, gy, gz


def exact_resultant_pair(
    assignment: tuple[int, int, int, int, int],
) -> tuple[sp.Poly, sp.Poly, sp.Poly]:
    """Compute Res_y(G1,Gy), Res_y(G1,Gz), and their gcd in Q[z]."""
    coefficients = triangular_coefficients(assignment)
    g1, gy, gz = root_equations(coefficients)
    r_y = sp.Poly(sp.resultant(g1, gy, Y), Z, domain=sp.QQ)
    r_z = sp.Poly(sp.resultant(g1, gz, Y), Z, domain=sp.QQ)
    if r_y.is_zero or r_z.is_zero:
        raise ArithmeticError(f"zero resultant for assignment {assignment}")
    common = r_y.gcd(r_z)
    if common.degree() != 0:
        raise ArithmeticError(
            "nonconstant common resultant factor: "
            f"assignment={assignment}, gcd={common.as_expr()}"
        )
    return r_y, r_z, common


def verify_hasse_and_root_equations(
    assignment: tuple[int, int, int, int, int],
) -> bool:
    """Check the recurrence against direct Taylor-coefficient Hasse derivatives."""
    coefficients = triangular_coefficients(assignment)
    polynomial = sp.expand(
        X**DEGREE
        + sum(
            coefficients[i] * X ** (DEGREE - GAPS[i - 1])
            for i in range(1, len(coefficients))
        )
    )
    roots = (sp.Integer(1), Y, Z)
    all_gaps = (0, *GAPS)

    for k, gap in enumerate(GAPS, start=1):
        witness = roots[assignment[k - 1]]
        shifted = sp.Poly(
            sp.expand(polynomial.subs(X, witness + T)),
            T,
            domain=sp.QQ.poly_ring(Y, Z),
        )
        derivative_order = DEGREE - gap
        if sp.expand(shifted.nth(derivative_order)) != 0:
            return False

    g1, gy, gz = root_equations(coefficients)
    if sp.expand(polynomial.subs(X, 1) - g1) != 0:
        return False
    if sp.expand(polynomial.subs(X, Y) - Y * gy) != 0:
        return False
    if sp.expand(polynomial.subs(X, Z) - Z * gz) != 0:
        return False
    return True


def certify_all_assignments() -> dict[str, Any]:
    """Return an exact audit table for all 50 three-root assignments."""
    assignments = three_root_assignments()
    if len(assignments) != 50:
        raise AssertionError(f"expected 50 assignments, found {len(assignments)}")

    digest = hashlib.sha256()
    rows = []
    max_resultant_degree = 0
    for assignment in assignments:
        if not verify_hasse_and_root_equations(assignment):
            raise AssertionError(f"Hasse identity failed for {assignment}")

        r_y, r_z, common = exact_resultant_pair(assignment)
        max_resultant_degree = max(
            max_resultant_degree, r_y.degree(), r_z.degree()
        )
        row = {
            "assignment": list(assignment),
            "resultant_y_degree": r_y.degree(),
            "resultant_z_degree": r_z.degree(),
            "gcd_degree": common.degree(),
            "gcd": str(common.as_expr()),
            "resultant_y_sha256": hashlib.sha256(
                json.dumps([str(c) for c in r_y.all_coeffs()]).encode()
            ).hexdigest(),
            "resultant_z_sha256": hashlib.sha256(
                json.dumps([str(c) for c in r_z.all_coeffs()]).encode()
            ).hexdigest(),
        }
        digest.update(
            json.dumps(row, sort_keys=True, separators=(",", ":")).encode()
        )
        digest.update(b"\n")
        rows.append(row)

    if len(rows) != 50 or any(row["gcd_degree"] != 0 for row in rows):
        raise AssertionError("the full three-root assignment census failed")
    return {
        "degree": DEGREE,
        "gap_support": list(GAPS),
        "active_derivative_orders": [DEGREE - gap for gap in GAPS],
        "distinct_nonzero_witness_roots": 3,
        "surjective_assignments": len(rows),
        "assignments_excluded": len(rows),
        "nonconstant_resultant_gcds": 0,
        "maximum_resultant_degree": max_resultant_degree,
        "assignment_audit_sha256": digest.hexdigest(),
        "assignments": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        help="optional JSON file containing all 50 exact resultant certificates",
    )
    args = parser.parse_args()

    result = certify_all_assignments()
    rendered = json.dumps(result, indent=2)
    print(rendered)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(
        "PASS: all 50 assignments to three distinct nonzero witness roots "
        "are excluded for gap support (2,3,4,5,19)"
    )


if __name__ == "__main__":
    main()
