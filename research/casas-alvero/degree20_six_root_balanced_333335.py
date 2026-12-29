#!/usr/bin/env python3
"""Independent fixed-prime exclusion of the degree-20 profile (5,3,3,3,3,3).

This audit intentionally uses:
* direct multiplication of the root-difference factors to form elementary
  symmetric polynomials, rather than the binomial-update recurrence;
* explicit permutation orbits of equal-multiplicity roots, rather than
  witness-mask canonicalization; and
* graded lexicographic order, independently of the common-prime runner.

All 673 chart/witness systems are checked over F_19.
"""
from __future__ import annotations

import itertools
import json
from typing import Any

import sympy as sp

X, Y, Z, T = sp.symbols("x y z t")
VARIABLES = (X, Y, Z)
PROFILE = (3, 3, 3, 3, 3, 5)
PRIME = 19
HASE_ORDERS = (18, 17, 16, 15)
SYMMETRIC_ORDERS = (2, 3, 4, 5)


def charted_profiles(
    profile: tuple[int, int, int, int, int, int] = PROFILE,
) -> list[tuple[int, int, int, int, int, int]]:
    """All centroid/minimum-valuation charts, with the four tail parts sorted."""
    if len(profile) != 6 or sum(profile) != 20 or tuple(sorted(profile)) != profile:
        raise ValueError("profile must be six nondecreasing positive parts summing to 20")
    charts = {
        (
            profile[i],
            profile[j],
            *tuple(sorted(profile[k] for k in range(6) if k not in (i, j))),
        )
        for i in range(6)
        for j in range(6)
        if i != j
    }
    return sorted(charts)


def canonical_witness_assignments(
    multiplicities: tuple[int, int, int, int, int, int],
) -> list[tuple[int, int, int, int]]:
    """Quotient the 6^4 maps by the actual stabilizer of the tail multiplicities.

    Only roots 2,...,5 of equal multiplicity may be permuted. The centroid
    root 0, normalized root 1, and all roots of different multiplicities
    remain distinguished.
    """
    stabilizer = [
        permutation
        for permutation in itertools.permutations(range(4))
        if all(
            multiplicities[2 + index] == multiplicities[2 + permutation[index]]
            for index in range(4)
        )
    ]

    def act(
        assignment: tuple[int, int, int, int],
        permutation: tuple[int, int, int, int],
    ) -> tuple[int, int, int, int]:
        return tuple(
            2 + permutation[root - 2] if root >= 2 else root
            for root in assignment
        )

    representatives = {
        min(act(assignment, permutation) for permutation in stabilizer)
        for assignment in itertools.product(range(6), repeat=4)
    }
    return sorted(representatives)


def direct_root_difference_equations(
    multiplicities: tuple[int, int, int, int, int, int],
) -> dict[tuple[int, int], sp.Poly]:
    """Compute e_s of the root-difference multiset by direct factor multiplication."""
    m0, m1, m2, m3, m4, m5 = multiplicities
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
            # Repeating this update multiplicity[other_index] times inserts
            # each copy of the root difference into the multiset.
            for _ in range(multiplicities[other_index]):
                for order in range(5, 0, -1):
                    elementary[order] += difference * elementary[order - 1]

        for symmetric_order in SYMMETRIC_ORDERS:
            equations[root_index, symmetric_order] = elementary[symmetric_order]

    return equations


def direct_hasse_identity_check() -> bool:
    """Compare root-difference e_s with direct Hasse coefficients at a sample point."""
    m = PROFILE
    values = {X: 2, Y: 3, Z: 4}
    numeric_roots = (0, 1, 2, 3, 4, -6)
    if sum(multiplicity * root for multiplicity, root in zip(m, numeric_roots)) != 0:
        return False
    if len(set(numeric_roots)) != 6:
        return False

    equations = direct_root_difference_equations(m)
    polynomial = sp.Poly(
        sp.prod(
            (T - root) ** multiplicity
            for root, multiplicity in zip(numeric_roots, m)
        ),
        T,
    )

    for root_index, root in enumerate(numeric_roots):
        shifted = sp.Poly(
            sp.expand(polynomial.as_expr().subs(T, T + root)),
            T,
        )
        for derivative_order, symmetric_order in zip(
            HASE_ORDERS, SYMMETRIC_ORDERS
        ):
            direct_coefficient = shifted.nth(derivative_order)
            root_difference_value = equations[root_index, symmetric_order].as_expr().subs(values)
            if sp.Rational(direct_coefficient) != sp.Rational(root_difference_value):
                return False

    return True


def modular_unit_ideal(
    equations: dict[tuple[int, int], sp.Poly],
    assignment: tuple[int, int, int, int],
) -> tuple[bool, int]:
    """Reduce without removing integer content and test the ideal over F_19."""
    if PRIME <= 15 or not sp.isprime(PRIME) or 20 % PRIME == 0:
        raise ArithmeticError("the chosen prime is not admissible")

    generators = []
    for index, symmetric_order in enumerate(SYMMETRIC_ORDERS):
        denominator, integer_polynomial = equations[
            assignment[index], symmetric_order
        ].clear_denoms(convert=True)
        if int(denominator) % PRIME == 0:
            raise ArithmeticError("a cleared denominator is not a unit modulo 19")
        # Do not take primitive part: integer content may vanish modulo 19.
        generators.append(
            integer_polynomial.set_domain(sp.GF(PRIME)).as_expr()
        )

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
    return is_unit, len(basis.polys)


def audit_profile() -> dict[str, Any]:
    """Check every chart and every valid witness assignment at the one prime 19."""
    if not direct_hasse_identity_check():
        raise AssertionError("direct Hasse/root-difference identity check failed")

    chart_rows = []
    systems_checked = 0
    for chart in charted_profiles():
        assignments = canonical_witness_assignments(chart)
        equations = direct_root_difference_equations(chart)
        unit_ideals = 0

        for assignment in assignments:
            is_unit, basis_size = modular_unit_ideal(equations, assignment)
            systems_checked += 1
            if not is_unit:
                raise AssertionError(
                    "non-unit ideal: "
                    f"chart={chart}, witnesses={assignment}, basis_size={basis_size}"
                )
            unit_ideals += 1

        chart_rows.append({
            "chart": list(chart),
            "canonical_assignments": len(assignments),
            "unit_ideals": unit_ideals,
        })

    return {
        "degree": 20,
        "distinct_roots": 6,
        "multiplicity_profile": list(PROFILE),
        "prime": PRIME,
        "monomial_order": "grlex",
        "charts": chart_rows,
        "systems_checked": systems_checked,
        "unit_ideals": systems_checked,
        "direct_hasse_identity": "PASS",
    }


def main() -> None:
    result = audit_profile()
    print(json.dumps(result, indent=2))
    if result["systems_checked"] != 673:
        raise SystemExit("unexpected witness-system count")
    print("PASS: the (5,3,3,3,3,3) profile is excluded at the single prime 19")


if __name__ == "__main__":
    main()
