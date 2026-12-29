#!/usr/bin/env python3
"""Exact obstruction to degree-20 Casas--Alvero polynomials with four roots.

Requires SymPy. All calculations use exact rational/integer arithmetic.

The only analytic inputs are the published degree-20 multiplicity bound
(each root multiplicity is at most 6) and the assumption that the polynomial
has exactly four distinct roots. The script then checks only Hasse derivative
orders 17, 18, and 19, which are necessary Casas--Alvero conditions.
"""
from __future__ import annotations

import argparse
import csv
from itertools import product
from math import gcd, lcm
from pathlib import Path

import sympy as sp


DEGREE = 20
PARTITIONS = (
    (6, 6, 6, 2),
    (6, 6, 5, 3),
    (6, 6, 4, 4),
    (6, 5, 5, 4),
    (5, 5, 5, 5),
)
ORDERS = (17, 18, 19)

u, v, t = sp.symbols("u v t")
ROOTS = (sp.Integer(0), sp.Integer(1), u, v)


def hasse_value_at_root(multiplicities: tuple[int, ...],
                        root_index: int, order: int) -> sp.Expr:
    """Return D^[order] f(alpha_j) by coefficient extraction.

    For f(X)=prod_k (X-alpha_k)^m_k,
      f(alpha_j+T) = T^m_j prod_{k != j}(T+alpha_j-alpha_k)^m_k.
    The coefficient of T^order is the Hasse derivative value.
    """
    m_j = multiplicities[root_index]
    if order < m_j:
        return sp.Integer(0)

    shifted_product = sp.Integer(1)
    for k, alpha_k in enumerate(ROOTS):
        if k != root_index:
            shifted_product *= (t + ROOTS[root_index] - alpha_k) ** multiplicities[k]

    return sp.expand(
        sp.Poly(shifted_product, t, domain="EX").nth(order - m_j)
    )


def verify_direct_derivative_evaluations(
    multiplicities: tuple[int, ...],
    evaluations: dict[int, list[sp.Expr]],
) -> None:
    """Independently cross-check the coefficient-extraction formula."""
    x = sp.Symbol("X")
    polynomial = sp.expand(
        sp.prod((x - alpha) ** multiplicities[j]
                for j, alpha in enumerate(ROOTS))
    )
    for order in ORDERS:
        ordinary_scaled_derivative = (
            sp.diff(polynomial, x, order) / sp.factorial(order)
        )
        for root_index, alpha in enumerate(ROOTS):
            direct = sp.expand(ordinary_scaled_derivative.subs(x, alpha))
            if sp.expand(direct - evaluations[order][root_index]) != 0:
                raise AssertionError(
                    f"direct derivative check failed: "
                    f"multiplicities={multiplicities}, order={order}, "
                    f"root_index={root_index + 1}"
                )


def primitive_integer_polynomial(poly: sp.Poly, variable: sp.Symbol
                                 ) -> tuple[sp.Poly, tuple[int, ...]]:
    """Scale a nonzero Q-polynomial to its primitive Z-polynomial."""
    if poly.is_zero:
        raise AssertionError("unexpected zero polynomial after elimination")

    rational_coefficients = [sp.Rational(poly.nth(i))
                             for i in range(poly.degree() + 1)]
    common_denominator = lcm(*(int(c.q) for c in rational_coefficients))
    integer_coefficients = [
        int(c * common_denominator) for c in rational_coefficients
    ]
    content = 0
    for coefficient in integer_coefficients:
        content = gcd(content, abs(coefficient))
    if content == 0:
        raise AssertionError("unexpected zero content")
    integer_coefficients = [c // content for c in integer_coefficients]
    if integer_coefficients[-1] < 0:
        integer_coefficients = [-c for c in integer_coefficients]

    expression = sum(c * variable**i
                     for i, c in enumerate(integer_coefficients))
    return (sp.Poly(expression, variable, domain=sp.ZZ),
            tuple(integer_coefficients))


def eliminate_order_19(e19: sp.Expr):
    """Use the linear order-19 condition to eliminate u or v."""
    linear = sp.Poly(e19, u, v, domain=sp.QQ)
    if linear.total_degree() != 1:
        raise AssertionError("the 19th Hasse derivative must be linear")

    a = linear.coeff_monomial(u)
    b = linear.coeff_monomial(v)
    c = linear.coeff_monomial(1)
    if a != 0:
        variable = v
        eliminated = "u"
        substitution = {u: -(b * v + c) / a}
    elif b != 0:
        variable = u
        eliminated = "v"
        substitution = {v: -(a * u + c) / b}
    else:
        raise AssertionError("the order-19 condition is not a genuine line")

    return variable, eliminated, (a, b, c), substitution


def reduce_to_univariate(expression: sp.Expr,
                         substitution: dict,
                         variable: sp.Symbol) -> sp.Poly:
    rational_expression = sp.cancel(expression.subs(substitution))
    numerator = sp.together(rational_expression).as_numer_denom()[0]
    return sp.Poly(sp.expand(numerator), variable, domain=sp.QQ)


def audit_partition(multiplicities: tuple[int, ...]):
    """Check all 4^3 witness choices for orders 19, 18, and 17."""
    evaluations = {
        order: [
            hasse_value_at_root(multiplicities, root_index, order)
            for root_index in range(4)
        ]
        for order in ORDERS
    }
    verify_direct_derivative_evaluations(multiplicities, evaluations)

    rows = []
    for witness_19, witness_18, witness_17 in product(range(4), repeat=3):
        variable, eliminated, line, substitution = eliminate_order_19(
            evaluations[19][witness_19]
        )
        reduced_18 = reduce_to_univariate(
            evaluations[18][witness_18], substitution, variable
        )
        reduced_17 = reduce_to_univariate(
            evaluations[17][witness_17], substitution, variable
        )

        if reduced_18.is_zero or reduced_17.is_zero:
            raise AssertionError("unexpected zero polynomial in a case")

        if reduced_18.degree() < 1 or reduced_17.degree() < 1:
            # A nonzero constant equation already makes this branch impossible.
            constant = reduced_18 if reduced_18.degree() == 0 else reduced_17
            if constant.LC() == 0:
                raise AssertionError("unexpected zero constant")
            status = "nonzero_constant"
            p18_coeffs = tuple(str(reduced_18.nth(i))
                               for i in range(reduced_18.degree() + 1))
            p17_coeffs = tuple(str(reduced_17.nth(i))
                               for i in range(reduced_17.degree() + 1))
            resultant = "constant_equation"
        else:
            integer_18, coeffs_18 = primitive_integer_polynomial(
                reduced_18, variable
            )
            integer_17, coeffs_17 = primitive_integer_polynomial(
                reduced_17, variable
            )
            resultant_value = integer_18.resultant(integer_17)
            if resultant_value == 0:
                raise AssertionError(
                    "zero resultant: this witness assignment is not excluded"
                )
            status = "nonzero_resultant"
            p18_coeffs = coeffs_18
            p17_coeffs = coeffs_17
            resultant = str(resultant_value)

        a, b, c = line
        rows.append({
            "multiplicities": "-".join(map(str, multiplicities)),
            "root_for_order_19": witness_19 + 1,
            "root_for_order_18": witness_18 + 1,
            "root_for_order_17": witness_17 + 1,
            "eliminated_variable": eliminated,
            "line_A_u_plus_B_v_plus_C": f"{a},{b},{c}",
            "order_18_reduced_coefficients_ascending": ";".join(
                map(str, p18_coeffs)
            ),
            "order_17_reduced_coefficients_ascending": ";".join(
                map(str, p17_coeffs)
            ),
            "certificate": status,
            "resultant": resultant,
        })

    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output", type=Path,
        default=Path("degree20_four_root_certificate.csv"),
        help="CSV path for the exact per-assignment certificate",
    )
    args = parser.parse_args()

    all_rows = []
    for multiplicities in PARTITIONS:
        rows = audit_partition(multiplicities)
        if len(rows) != 64:
            raise AssertionError("each partition must have exactly 64 assignments")
        all_rows.extend(rows)
        print(
            f"{multiplicities}: {len(rows)} assignments; "
            f"{sum(r['certificate'] == 'nonzero_resultant' for r in rows)} "
            "nonzero-resultant certificates"
        )

    if len(all_rows) != 320:
        raise AssertionError("expected 320 total assignments")
    if any(r["certificate"] != "nonzero_resultant" for r in all_rows):
        raise AssertionError("not every assignment was excluded")

    fieldnames = list(all_rows[0])
    with args.output.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_rows)

    print("PASS: independent ordinary-derivative cross-checks agree.")
    print(f"PASS: all {len(all_rows)} assignments have nonzero resultants.")
    print(f"Wrote exact certificate: {args.output}")


if __name__ == "__main__":
    main()
