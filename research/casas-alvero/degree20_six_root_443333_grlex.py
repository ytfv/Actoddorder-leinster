#!/usr/bin/env python3
"""Independent graded-lex audit of the (4,4,3,3,3,3) degree-20 profile.

This is a separate SymPy implementation of the profile-specific finite-field
certificate. It builds elementary symmetric polynomials by direct repeated
factor insertion, enumerates witness orbits by explicit stabilizer actions,
checks the Hasse/root-difference identity by direct Taylor expansion, and
uses graded lexicographic order (the primary PR uses grevlex).
"""
from __future__ import annotations

import itertools
import json
from typing import Any

import sympy as sp

X, Y, Z, T = sp.symbols("x y z t")
VARIABLES = (X, Y, Z)
PROFILE = (3, 3, 3, 3, 4, 4)
PRIME = 19
DERIVATIVE_ORDERS = (18, 17, 16, 15)
SYMMETRIC_ORDERS = (2, 3, 4, 5)


def valuation_charts() -> list[tuple[int, int, int, int, int, int]]:
    """Enumerate every centroid/minimum-valuation multiplicity chart."""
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
    """Use only permutations of free roots having equal multiplicity."""
    stabilizer = [
        permutation
        for permutation in itertools.permutations(range(4))
        if all(
            multiplicities[2 + index] == multiplicities[2 + permutation[index]]
            for index in range(4)
        )
    ]

    def act(assignment: tuple[int, int, int, int], permutation: tuple[int, ...]):
        return tuple(
            2 + permutation[root - 2] if root >= 2 else root
            for root in assignment
        )

    return sorted({
        min(act(assignment, permutation) for permutation in stabilizer)
        for assignment in itertools.product(range(6), repeat=4)
    })


def direct_root_difference_equations(
    multiplicities: tuple[int, int, int, int, int, int],
) -> dict[tuple[int, int], sp.Poly]:
    """Form e_2,...,e_5 by inserting each repeated root difference individually."""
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
                for order in range(5, 0, -1):
                    elementary[order] += difference * elementary[order - 1]
        for order in SYMMETRIC_ORDERS:
            equations[root_index, order] = elementary[order]

    return equations


def direct_hasse_identity_check() -> bool:
    """Check all six root identities by expanding f(alpha_j+T) directly."""
    sample_roots = (0, 1, 2, 3, 4, sp.Rational(-17, 2))
    if sum(m * root for m, root in zip(PROFILE, sample_roots)) != 0:
        return False
    if len(set(sample_roots)) != 6:
        return False

    equations = direct_root_difference_equations(PROFILE)
    polynomial = sp.Poly(
        sp.prod(
            (T - root) ** multiplicity
            for root, multiplicity in zip(sample_roots, PROFILE)
        ),
        T,
    )

    for root_index, root in enumerate(sample_roots):
        shifted = sp.Poly(
            sp.expand(polynomial.as_expr().subs(T, T + root)),
            T,
        )
        for derivative_order, symmetric_order in zip(
            DERIVATIVE_ORDERS,
            SYMMETRIC_ORDERS,
        ):
            direct = shifted.nth(derivative_order)
            root_difference = equations[root_index, symmetric_order].as_expr().subs(
                {X: 2, Y: 3, Z: 4}
            )
            if sp.Rational(direct) != sp.Rational(root_difference):
                return False
    return True


def modular_unit_ideal(
    equations: dict[tuple[int, int], sp.Poly],
    witnesses: tuple[int, int, int, int],
) -> tuple[bool, int]:
    """Reduce via unit denominator clearing and test the ideal over F_19."""
    generators = []
    for index, symmetric_order in enumerate(SYMMETRIC_ORDERS):
        denominator, integer_polynomial = equations[
            witnesses[index], symmetric_order
        ].clear_denoms(convert=True)
        if int(denominator) % PRIME == 0:
            raise ArithmeticError("denominator not invertible modulo 19")
        # Keep all integer content: reducing a primitive part could change
        # a polynomial that vanishes identically modulo 19.
        generators.append(
            integer_polynomial.set_domain(sp.GF(PRIME)).as_expr()
        )

    basis = sp.groebner(
        generators,
        *VARIABLES,
        order="grlex",
        modulus=PRIME,
    )
    unit = any(
        polynomial.total_degree() == 0 and polynomial.as_expr() != 0
        for polynomial in basis.polys
    )
    return unit, len(basis.polys)


def run_independent_audit() -> dict[str, Any]:
    """Recheck all 1,349 systems across the four charts at a single prime."""
    charts = valuation_charts()
    expected_charts = [
        (3, 3, 3, 3, 4, 4),
        (3, 4, 3, 3, 3, 4),
        (4, 3, 3, 3, 3, 4),
        (4, 4, 3, 3, 3, 3),
    ]
    if charts != expected_charts:
        raise AssertionError(f"unexpected charts: {charts}")
    if not direct_hasse_identity_check():
        raise AssertionError("direct Hasse/Taylor identity check failed")

    chart_rows = []
    checked = 0
    for chart in charts:
        assignments = canonical_witness_assignments(chart)
        equations = direct_root_difference_equations(chart)
        units = 0
        for witnesses in assignments:
            is_unit, basis_size = modular_unit_ideal(equations, witnesses)
            checked += 1
            if not is_unit:
                raise AssertionError(
                    f"non-unit ideal: chart={chart}, witnesses={witnesses}, "
                    f"basis_size={basis_size}"
                )
            units += 1
        chart_rows.append({
            "chart": list(chart),
            "witness_orbits": len(assignments),
            "unit_ideals": units,
        })

    if checked != 1349:
        raise AssertionError(f"expected 1,349 systems, checked {checked}")
    return {
        "profile": list(PROFILE),
        "prime": PRIME,
        "monomial_order": "grlex",
        "direct_hasse_identity": "PASS",
        "charts": chart_rows,
        "systems_checked": checked,
        "unit_ideals": checked,
    }


def main() -> None:
    result = run_independent_audit()
    print(json.dumps(result, indent=2))
    print("PASS: independent graded-lex audit confirms all 1,349 ideals over F_19")


if __name__ == "__main__":
    main()
