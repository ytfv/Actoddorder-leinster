#!/usr/bin/env python3
"""Exact mod-19 exclusion of degree-20 six-root multiplicities (4,4,3,3,3,3).

The centroid root is translated to 0. A non-centroid root of minimum
19-adic valuation is normalized to 1; it is not assumed to be a Hasse
witness. Equal-multiplicity permutations among the other four roots are the
only symmetry reductions. The four Hasse equations have orders 18,17,16,15.

The four charts contain 456, 371, 371 and 151 witness-orbit representatives.
Every ideal is the unit ideal over F_19. Requires SymPy 1.14.0.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import permutations, product

import sympy as sp

PRIME = 19
X, Y, Z = sp.symbols("x y z")
PROFILE = (4, 4, 3, 3, 3, 3)
EXPECTED_CHARTS = (
    (3, 3, 3, 3, 4, 4),
    (3, 4, 3, 3, 3, 4),
    (4, 3, 3, 3, 3, 4),
    (4, 4, 3, 3, 3, 3),
)
EXPECTED_ORBIT_COUNTS = (456, 371, 371, 151)


def valuation_charts(
    profile: tuple[int, int, int, int, int, int] = PROFILE,
) -> tuple[tuple[int, int, int, int, int, int], ...]:
    """Enumerate centroid-root/minimum-valuation-root charts completely.

    Root 0 is the order-19 centroid and is translated to 0. Root 1 is any
    nonzero root attaining the minimum p-adic valuation and is scaled to 1.
    The remaining root multiplicities are sorted because those four labels
    are still interchangeable before their geometric coordinates are chosen.
    """
    if len(profile) != 6 or sum(profile) != 20 or min(profile) < 1:
        raise ValueError("profile must consist of six positive parts summing to 20")
    charts = set()
    for centroid_index in range(6):
        remaining = list(profile)
        centroid_multiplicity = remaining.pop(centroid_index)
        for minimum_index in range(5):
            noncentroid = list(remaining)
            minimum_multiplicity = noncentroid.pop(minimum_index)
            charts.add((centroid_multiplicity, minimum_multiplicity, *sorted(noncentroid)))
    return tuple(sorted(charts))


def equal_multiplicity_groups(
    multiplicities: tuple[int, int, int, int, int, int],
) -> tuple[tuple[int, ...], ...]:
    """Return the permutation blocks among free root labels 2,...,5."""
    by_multiplicity: dict[int, list[int]] = defaultdict(list)
    for root in range(2, 6):
        by_multiplicity[multiplicities[root]].append(root)
    return tuple(
        tuple(roots)
        for roots in by_multiplicity.values()
        if len(roots) > 1
    )


def symmetry_actions(
    groups: tuple[tuple[int, ...], ...],
) -> tuple[dict[int, int], ...]:
    """Build the direct product of symmetric groups on equal-mass roots."""
    permutation_choices = [tuple(permutations(group)) for group in groups]
    selections = product(*permutation_choices) if permutation_choices else [()]
    actions = []
    for selected in selections:
        action = {root: root for root in range(6)}
        for group, image in zip(groups, selected):
            action.update(zip(group, image))
        actions.append(action)
    return tuple(actions)


def canonical_witness_assignments(
    groups: tuple[tuple[int, ...], ...],
) -> tuple[tuple[int, int, int, int], ...]:
    """One representative per orbit of four independent witness labels."""
    actions = symmetry_actions(groups)
    representatives = {
        min(tuple(action[label] for label in assignment) for action in actions)
        for assignment in product(range(6), repeat=4)
    }
    return tuple(sorted(representatives))


def to_modular_polynomial(expression: sp.Expr) -> sp.Expr:
    """Reduce a rational polynomial coefficientwise into F_19[x,y,z]."""
    rational_poly = sp.Poly(expression, X, Y, Z, domain=sp.QQ)
    terms = []
    for monomial, coefficient in rational_poly.terms():
        numerator, denominator = map(int, coefficient.as_numer_denom())
        residue = numerator * pow(denominator, -1, PRIME) % PRIME
        if residue:
            terms.append(residue * X**monomial[0] * Y**monomial[1] * Z**monomial[2])
    return sp.expand(sum(terms, sp.Integer(0)))


def root_difference_equations(
    multiplicities: tuple[int, int, int, int, int, int],
) -> tuple[list[sp.Expr], dict[tuple[int, int], sp.Expr]]:
    """Return E[j,q]=e_q(Delta_j), after the weighted-centroid elimination."""
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("expected six positive multiplicities summing to 20")
    if any(not 0 < m <= 15 for m in multiplicities):
        raise ValueError("six-root multiplicities must lie in 1,...,15")

    _m0, m1, m2, m3, m4, m5 = multiplicities
    if m5 % PRIME == 0:
        raise ValueError("eliminated multiplicity must be invertible modulo 19")
    last_root = sp.expand(
        -(m1 + m2 * X + m3 * Y + m4 * Z) / m5
    )
    roots = [sp.Integer(0), sp.Integer(1), X, Y, Z, last_root]

    equations: dict[tuple[int, int], sp.Expr] = {}
    for witness in range(6):
        differences = [
            sp.expand(roots[witness] - roots[other])
            for other in range(6)
            if other != witness
            for _ in range(multiplicities[other])
        ]
        elementary = [sp.Integer(1)] + [sp.Integer(0)] * 5
        for difference in differences:
            for degree in range(5, 0, -1):
                elementary[degree] = sp.expand(
                    elementary[degree] + difference * elementary[degree - 1]
                )
        for degree in range(2, 6):
            equations[witness, degree] = to_modular_polynomial(elementary[degree])
    return roots, equations


def check_chart(
    multiplicities: tuple[int, int, int, int, int, int],
) -> dict[str, object]:
    groups = equal_multiplicity_groups(multiplicities)
    assignments = canonical_witness_assignments(groups)
    _roots, equations = root_difference_equations(multiplicities)
    survivors = []
    for witnesses in assignments:
        generators = (
            equations[witnesses[0], 2],  # Hasse order 18
            equations[witnesses[1], 3],  # Hasse order 17
            equations[witnesses[2], 4],  # Hasse order 16
            equations[witnesses[3], 5],  # Hasse order 15
        )
        basis = sp.groebner(generators, X, Y, Z, order="grevlex", modulus=PRIME)
        if not any(not polynomial.is_zero and polynomial.total_degree() == 0
                   for polynomial in basis.polys):
            survivors.append(witnesses)
    return {
        "multiplicities": multiplicities,
        "permutation_groups": groups,
        "orbit_representatives": len(assignments),
        "unit_ideals": len(assignments) - len(survivors),
        "survivors": survivors,
    }


def run_audit() -> tuple[dict[str, object], ...]:
    charts = valuation_charts()
    if charts != EXPECTED_CHARTS:
        raise AssertionError(f"unexpected valuation charts: {charts}")
    results = tuple(check_chart(chart) for chart in charts)
    counts = tuple(result["orbit_representatives"] for result in results)
    if counts != EXPECTED_ORBIT_COUNTS:
        raise AssertionError(f"unexpected witness-orbit counts: {counts}")
    if any(result["unit_ideals"] != result["orbit_representatives"]
           or result["survivors"] for result in results):
        raise AssertionError("at least one witness ideal was not the unit ideal")
    if sum(result["unit_ideals"] for result in results) != 1349:
        raise AssertionError("expected exactly 1,349 unit-ideal certificates")
    return results


def main() -> None:
    results = run_audit()
    print("prime:", PRIME)
    print("multiplicity profile:", PROFILE)
    for index, result in enumerate(results):
        print(
            f"chart {index}: multiplicities={result['multiplicities']}, "
            f"groups={result['permutation_groups']}, "
            f"orbits={result['orbit_representatives']}, "
            f"unit ideals={result['unit_ideals']}, "
            f"survivors={len(result['survivors'])}"
        )
    print("total exact unit-ideal checks:", sum(r["unit_ideals"] for r in results))
    print("PASS: the six-root profile (4,4,3,3,3,3) is excluded")


if __name__ == "__main__":
    main()
