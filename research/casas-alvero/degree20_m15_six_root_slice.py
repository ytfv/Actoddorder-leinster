#!/usr/bin/env python3
"""Exact degree-20 exclusion for one six-root multiplicity stratum.

The fixed configuration is (m_0,...,m_5)=(1,15,1,1,1,1):
the centroid root is simple, the unique multiplicity-15 root is scaled to 1,
and the four remaining roots are simple. All calculations are over QQ.
"""
from __future__ import annotations

from itertools import product

import sympy as sp

DEGREE = 20
MULTIPLICITIES = (1, 15, 1, 1, 1, 1)
VARIABLES = sp.symbols("x y z")
ORDERS = (15, 16, 17, 18)


def root_coordinates():
    """Return (0, 1, x, y, z, w) after solving the centroid equation."""
    x, y, z = VARIABLES
    # 1*0 + 15*1 + x + y + z + w = 0.
    w = -15 - x - y - z
    return tuple(
        sp.Poly(value, *VARIABLES, domain=sp.QQ)
        for value in (0, 1, x, y, z, w)
    )


def elementary_difference_polynomial(
    roots: tuple[sp.Poly, ...], witness: int, order: int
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
    for other, multiplicity in enumerate(MULTIPLICITIES):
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

    Roots 0 and 1 are fixed (the centroid and the multiplicity-15 root).
    The other four roots all have multiplicity one, so their labels may be
    permuted. First-occurrence relabelling gives a canonical representative.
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
    roots = root_coordinates()
    equations = {
        (root, order): elementary_difference_polynomial(roots, root, order)
        for root in range(6)
        for order in range(2, 6)
    }
    assignments = canonical_witness_orbits()
    if len(assignments) != 151:
        raise AssertionError(f"expected 151 witness orbits, got {len(assignments)}")

    checked = 0
    unit_ideals = 0
    unresolved = []
    for assignment in assignments:
        generators = exact_generators(assignment, equations)
        if any(poly.is_zero for poly in generators):
            unresolved.append((assignment, "zero generator"))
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
                (assignment, [p.as_expr() for p in basis.polys])
            )

    if unresolved:
        raise AssertionError(
            f"{len(unresolved)} witness orbits not excluded; "
            f"first cases: {unresolved[:3]}"
        )
    if checked != 151 or unit_ideals != 151:
        raise AssertionError("the exact scan did not cover all 151 witness orbits")

    return {
        "labelled_witness_assignments": 6**4,
        "symmetry_orbits": len(assignments),
        "exact_QQ_groebner_checks": checked,
        "unit_ideals": unit_ideals,
        "unresolved": 0,
    }


if __name__ == "__main__":
    for name, value in run_exact_exclusion().items():
        print(f"{name}: {value}")
    print("PASS: this centroid-simple six-root multiplicity stratum is excluded")
