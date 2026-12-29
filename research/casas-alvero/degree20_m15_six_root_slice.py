#!/usr/bin/env python3
"""Exact degree-20 exclusion for the six-root multiplicity profile (15,1^5).

There are two possible positions for the order-19 centroid root:
it is either simple or the unique root of multiplicity 15. Both normalized
configurations are checked, with every Hasse-witness assignment included.
All Gröbner calculations are exact over QQ.
"""
from __future__ import annotations

from itertools import product

import sympy as sp

DEGREE = 20
CONFIGURATIONS = (
    ("centroid_simple", (1, 15, 1, 1, 1, 1)),
    ("centroid_multiplicity_15", (15, 1, 1, 1, 1, 1)),
)
VARIABLES = sp.symbols("x y z")
ORDERS = (15, 16, 17, 18)


def root_coordinates(multiplicities: tuple[int, ...]) -> tuple[sp.Poly, ...]:
    """Return (0, 1, x, y, z, w) after solving the centroid equation."""
    if len(multiplicities) != 6 or sum(multiplicities) != DEGREE:
        raise ValueError("expected six positive multiplicities summing to 20")
    x, y, z = VARIABLES
    _, m1, m2, m3, m4, m5 = multiplicities
    w = -(m1 + m2 * x + m3 * y + m4 * z) / m5
    return tuple(
        sp.Poly(value, *VARIABLES, domain=sp.QQ)
        for value in (0, 1, x, y, z, w)
    )


def elementary_difference_polynomial(
    roots: tuple[sp.Poly, ...],
    multiplicities: tuple[int, ...],
    witness: int,
    order: int,
) -> sp.Poly:
    """Compute e_order of the multiset of root differences at one root."""
    if not 0 <= witness < 6:
        raise ValueError("witness index must lie in range(6)")
    if not 0 <= order <= 5:
        raise ValueError("only elementary-symmetric orders 0 through 5 occur")

    zero = sp.Poly(0, *VARIABLES, domain=sp.QQ)
    coefficients = [sp.Poly(1, *VARIABLES, domain=sp.QQ)] + [
        zero for _ in range(order)
    ]
    for other, multiplicity in enumerate(multiplicities):
        if other == witness:
            continue
        difference = roots[witness] - roots[other]
        for _ in range(multiplicity):
            # Descending update prevents reusing the same difference twice.
            for degree in range(order, 0, -1):
                coefficients[degree] = (
                    coefficients[degree] + difference * coefficients[degree - 1]
                )
    return coefficients[order]


def canonical_witness_orbits() -> list[tuple[int, int, int, int]]:
    """Represent all 6^4 assignments modulo permutations of roots 2,3,4,5.

    Roots 0 and 1 are fixed (the centroid and the scaled non-centroid root).
    The other four roots are all simple in both configurations, so their
    labels may be permuted. First-occurrence relabelling selects one
    representative from each S_4 orbit.
    """
    def canonicalise(assignment: tuple[int, ...]) -> tuple[int, ...]:
        relabel: dict[int, int] = {}
        next_label = 2
        result = []
        for root in assignment:
            if root in (0, 1):
                result.append(root)
            else:
                if root not in relabel:
                    relabel[root] = next_label
                    next_label += 1
                result.append(relabel[root])
        return tuple(result)

    return sorted(
        {canonicalise(a) for a in product(range(6), repeat=4)}
    )


def exact_generators(
    assignment: tuple[int, int, int, int],
    equations: dict[tuple[int, int], sp.Poly],
) -> list[sp.Poly]:
    """Witness tuple is (j_15,j_16,j_17,j_18)."""
    j15, j16, j17, j18 = assignment
    return [
        equations[j15, 5],  # Hasse order 15: e_5
        equations[j16, 4],  # Hasse order 16: e_4
        equations[j17, 3],  # Hasse order 17: e_3
        equations[j18, 2],  # Hasse order 18: e_2
    ]


def run_exact_exclusion() -> dict[str, int]:
    assignments = canonical_witness_orbits()
    if len(assignments) != 151:
        raise AssertionError(f"expected 151 witness orbits, got {len(assignments)}")

    checked = 0
    unit_ideals = 0
    unresolved = []
    for configuration_name, multiplicities in CONFIGURATIONS:
        roots = root_coordinates(multiplicities)
        equations = {
            (root, order): elementary_difference_polynomial(
                roots, multiplicities, root, order
            )
            for root in range(6)
            for order in range(2, 6)
        }
        for assignment in assignments:
            generators = exact_generators(assignment, equations)
            if any(poly.is_zero for poly in generators):
                unresolved.append((configuration_name, assignment, "zero generator"))
                continue
            # Exact Buchberger/F5 computation over QQ, not a modular heuristic.
            basis = sp.groebner(
                [poly.as_expr() for poly in generators],
                *VARIABLES,
                order="grevlex",
                domain=sp.QQ,
                method="f5b",
            )
            checked += 1
            if len(basis.polys) == 1 and basis.polys[0].as_expr() == 1:
                unit_ideals += 1
            else:
                unresolved.append(
                    (configuration_name, assignment, [p.as_expr() for p in basis.polys])
                )

    expected = len(CONFIGURATIONS) * len(assignments)
    if unresolved:
        raise AssertionError(
            f"{len(unresolved)} witness orbits not excluded; "
            f"first cases: {unresolved[:3]}"
        )
    if checked != expected or unit_ideals != expected:
        raise AssertionError("the exact scan did not cover all witness orbits")

    return {
        "centroid_placements": len(CONFIGURATIONS),
        "labelled_witness_assignments": len(CONFIGURATIONS) * 6**4,
        "symmetry_orbits": expected,
        "exact_QQ_groebner_checks": checked,
        "unit_ideals": unit_ideals,
        "unresolved": 0,
    }


if __name__ == "__main__":
    for name, value in run_exact_exclusion().items():
        print(f"{name}: {value}")
    print("PASS: the six-root multiplicity profile (15,1,1,1,1,1) is excluded")
