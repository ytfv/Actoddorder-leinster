#!/usr/bin/env python3
"""Independent direct-factor / graded-lex audit for profile (2,2,4,4,4,4).

This implementation does not call the primary fixed-prime checker. It
constructs elementary symmetric polynomials by direct repeated factor
insertion, enumerates symmetry orbits by explicit permutation actions,
checks the Hasse/root-difference identity by Taylor expansion, maps rational
coefficients coefficientwise into F_19, and computes graded-lex Groebner
bases for all 1,349 systems.
"""
from __future__ import annotations

import itertools
import json
from typing import Any

import sympy as sp

X, Y, Z, T = sp.symbols("x y z t")
VARIABLES = (X, Y, Z)
PROFILE = (2, 2, 4, 4, 4, 4)
PRIME = 19
DERIVATIVE_ORDERS = (18, 17, 16, 15)
SYMMETRIC_ORDERS = (2, 3, 4, 5)
EXPECTED_CHARTS = (
    (2, 2, 4, 4, 4, 4),
    (2, 4, 2, 4, 4, 4),
    (4, 2, 2, 4, 4, 4),
    (4, 4, 2, 2, 4, 4),
)
EXPECTED_COUNTS = (151, 371, 371, 456)


def valuation_charts() -> list[tuple[int, int, int, int, int, int]]:
    """Enumerate all choices of centroid root and valuation-minimal root."""
    charts = {
        (
            PROFILE[i],
            PROFILE[j],
            *tuple(sorted(PROFILE[k] for k in range(6) if k not in (i, j))),
        )
        for i in range(6)
        for j in range(6)
        if i != j
    }
    return sorted(charts)


def canonical_witness_assignments(
    multiplicities: tuple[int, int, int, int, int, int],
) -> list[tuple[int, int, int, int]]:
    """Quotient 6^4 assignments by equal-multiplicity permutations of roots 2..5."""
    groups: dict[int, list[int]] = {}
    for root in range(2, 6):
        groups.setdefault(multiplicities[root], []).append(root)
    nontrivial_groups = [group for group in groups.values() if len(group) > 1]
    choices = [tuple(itertools.permutations(group)) for group in nontrivial_groups]

    actions = []
    for selected in itertools.product(*choices) if choices else [()]:
        action = {root: root for root in range(6)}
        for group, image in zip(nontrivial_groups, selected):
            action.update(dict(zip(group, image)))
        actions.append(action)

    return sorted({
        min(tuple(action[root] for root in assignment) for action in actions)
        for assignment in itertools.product(range(6), repeat=4)
    })


def direct_root_difference_equations(
    multiplicities: tuple[int, int, int, int, int, int],
) -> dict[tuple[int, int], sp.Poly]:
    """Build e_2,...,e_5 by inserting every repeated root difference directly."""
    _, m1, m2, m3, m4, m5 = multiplicities
    roots = (
        sp.Poly(0, *VARIABLES, domain=sp.QQ),
        sp.Poly(1, *VARIABLES, domain=sp.QQ),
        sp.Poly(X, *VARIABLES, domain=sp.QQ),
        sp.Poly(Y, *VARIABLES, domain=sp.QQ),
        sp.Poly(Z, *VARIABLES, domain=sp.QQ),
        sp.Poly(
            -(m1 + m2 * X + m3 * Y + m4 * Z) / m5,
            *VARIABLES,
            domain=sp.QQ,
        ),
    )
    zero = sp.Poly(0, *VARIABLES, domain=sp.QQ)
    one = sp.Poly(1, *VARIABLES, domain=sp.QQ)
    equations: dict[tuple[int, int], sp.Poly] = {}

    for root_index in range(6):
        elementary = [one, zero, zero, zero, zero, zero]
        for other_index in range(6):
            if other_index == root_index:
                continue
            difference = roots[root_index] - roots[other_index]
            for _ in range(multiplicities[other_index]):
                for degree in range(5, 0, -1):
                    elementary[degree] += difference * elementary[degree - 1]
        for order in SYMMETRIC_ORDERS:
            equations[root_index, order] = elementary[order]
    return equations


def coefficientwise_mod_prime(polynomial: sp.Poly) -> sp.Expr:
    """Map Q[x,y,z] to F_19[x,y,z] without discarding integer content."""
    terms = []
    for monomial, coefficient in polynomial.terms():
        numerator, denominator = map(int, coefficient.as_numer_denom())
        residue = numerator * pow(denominator, -1, PRIME) % PRIME
        if residue:
            terms.append(
                residue
                * X ** monomial[0]
                * Y ** monomial[1]
                * Z ** monomial[2]
            )
    return sp.expand(sum(terms, sp.Integer(0)))


def direct_hasse_identity_check() -> bool:
    """Check H^[k]f(alpha_j)=e_(20-k)(Delta_j) by exact Taylor expansion."""
    for multiplicities in EXPECTED_CHARTS:
        _, m1, m2, m3, m4, m5 = multiplicities
        last = sp.Rational(-(m1 + 2 * m2 + 3 * m3 + 5 * m4), m5)
        roots = (sp.Integer(0), sp.Integer(1), sp.Integer(2),
                 sp.Integer(3), sp.Integer(5), last)
        if len(set(roots)) != 6:
            return False
        if sum(m * root for m, root in zip(multiplicities, roots)) != 0:
            return False

        equations = direct_root_difference_equations(multiplicities)
        polynomial = sp.Poly(
            sp.prod(
                (T - root) ** multiplicity
                for root, multiplicity in zip(roots, multiplicities)
            ),
            T,
        )
        substitutions = {X: 2, Y: 3, Z: 5}

        for root_index, root in enumerate(roots):
            shifted = sp.Poly(
                sp.expand(polynomial.as_expr().subs(T, T + root)),
                T,
            )
            for derivative_order, symmetric_order in zip(
                DERIVATIVE_ORDERS, SYMMETRIC_ORDERS
            ):
                lhs = shifted.nth(derivative_order)
                rhs = equations[root_index, symmetric_order].as_expr().subs(
                    substitutions
                )
                if sp.Rational(lhs) != sp.Rational(rhs):
                    return False
    return True


def run_independent_audit() -> dict[str, Any]:
    """Check every witness orbit at the single prime 19 in graded-lex order."""
    charts = valuation_charts()
    if tuple(charts) != EXPECTED_CHARTS:
        raise AssertionError(f"unexpected charts: {charts}")
    if not direct_hasse_identity_check():
        raise AssertionError("direct Hasse/Taylor identity check failed")

    chart_rows = []
    systems_checked = 0
    for chart, expected_count in zip(charts, EXPECTED_COUNTS):
        assignments = canonical_witness_assignments(chart)
        if len(assignments) != expected_count:
            raise AssertionError(
                f"wrong orbit count for {chart}: {len(assignments)}"
            )
        equations = direct_root_difference_equations(chart)
        unit_count = 0

        for witnesses in assignments:
            generators = [
                coefficientwise_mod_prime(equations[witnesses[index], order])
                for index, order in enumerate(SYMMETRIC_ORDERS)
            ]
            basis = sp.groebner(
                generators,
                *VARIABLES,
                order="grlex",
                modulus=PRIME,
            )
            is_unit = any(
                polynomial.total_degree() == 0 and polynomial.as_expr() != 0
                for polynomial in basis.polys
            )
            systems_checked += 1
            if not is_unit:
                raise AssertionError(
                    f"non-unit ideal: chart={chart}, witnesses={witnesses}"
                )
            unit_count += 1

        chart_rows.append({
            "chart": list(chart),
            "witness_orbits": len(assignments),
            "unit_ideals": unit_count,
        })

    if systems_checked != 1349:
        raise AssertionError(f"expected 1,349 systems, found {systems_checked}")
    return {
        "multiplicity_profile": list(PROFILE),
        "prime": PRIME,
        "monomial_order": "grlex",
        "direct_hasse_identity": "PASS",
        "charts": chart_rows,
        "systems_checked": systems_checked,
        "unit_ideals": systems_checked,
    }


def main() -> None:
    result = run_independent_audit()
    print(json.dumps(result, indent=2))
    print("PASS: all 1,349 systems are unit ideals over F_19 (grlex)")


if __name__ == "__main__":
    main()
