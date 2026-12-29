#!/usr/bin/env python3
"""Exact mod-19 exclusion of the degree-20 six-root profile (10,2,2,2,2,2).

Root 1 is the minimum-19-adic-valuation non-centroid root. It is not assumed
to be a derivative witness. The only symmetry reduction fixes roots 0 and 1
and permutes roots of equal multiplicity among roots 2,...,5.

Four necessary Hasse-witness equations (orders 18,17,16,15) are checked over
F_19. The three multiplicity charts require 151, 151 and 371 orbit
representatives, respectively. Every ideal is the unit ideal.

Requires SymPy 1.14.0. This is computer-assisted and not yet formalized in Lean.
"""
from __future__ import annotations

from itertools import permutations, product

import sympy as sp

P = 19
X, Y, Z = sp.symbols("x y z")
RAW_ASSIGNMENTS = tuple(product(range(6), repeat=4))

# Each tuple is (centroid multiplicity, minimum-valuation-root multiplicity,
# multiplicities on roots 2,...,5). Root 5 is eliminated by the centroid sum.
CONFIGURATIONS = (
    ((10, 2, 2, 2, 2, 2), (2, 3, 4, 5)),
    ((2, 10, 2, 2, 2, 2), (2, 3, 4, 5)),
    ((2, 2, 10, 2, 2, 2), (3, 4, 5)),
)
EXPECTED_ORBIT_COUNTS = (151, 151, 371)


def canonical_assignments(stabilizer_roots: tuple[int, ...]) -> list[tuple[int, ...]]:
    """One representative per orbit under equal-multiplicity root relabelling.

    The centroid root 0 and minimum-valuation root 1 are fixed. The listed
    stabilizer roots all have equal multiplicity, so their permutations act
    by invertible affine changes of the three free centroid coordinates.
    """
    actions = []
    for permuted_roots in permutations(stabilizer_roots):
        mapping = {root: root for root in range(6)}
        mapping.update(dict(zip(stabilizer_roots, permuted_roots)))
        actions.append(mapping)
    representatives = {
        min(tuple(action[witness] for witness in raw) for action in actions)
        for raw in RAW_ASSIGNMENTS
    }
    return sorted(representatives)


def equations(multiplicities: tuple[int, ...]):
    """Compute E[j,s] = e_s(Delta_j), after eliminating the last root."""
    m = multiplicities
    # The weighted centroid is root 0 = 0 and the valuation-minimal root is 1.
    # The centroid identity sum_i m_i * alpha_i = 0 eliminates root 5.
    last_root = sp.expand(
        -(m[1] + m[2] * X + m[3] * Y + m[4] * Z) / m[5]
    )
    roots = [sp.Integer(0), sp.Integer(1), X, Y, Z, last_root]

    result = {}
    for j in range(6):
        differences = []
        for ell in range(6):
            if ell != j:
                differences.extend(
                    [sp.expand(roots[j] - roots[ell])] * m[ell]
                )
        elementary = [sp.Integer(1)] + [sp.Integer(0)] * 5
        for difference in differences:
            for order in range(5, 0, -1):
                elementary[order] = sp.expand(
                    elementary[order] + difference * elementary[order - 1]
                )
        for order in range(2, 6):
            result[j, order] = sp.Poly(
                elementary[order], X, Y, Z, modulus=P
            ).as_expr()
    return roots, result


def check_configuration(index: int) -> dict:
    multiplicities, stabilizer_roots = CONFIGURATIONS[index]
    _, E = equations(multiplicities)
    representatives = canonical_assignments(stabilizer_roots)
    survivors = []

    for witnesses in representatives:
        # Orders 18,17,16,15 correspond to e_2,e_3,e_4,e_5 respectively.
        generators = [
            E[witnesses[0], 2],
            E[witnesses[1], 3],
            E[witnesses[2], 4],
            E[witnesses[3], 5],
        ]
        basis = sp.groebner(
            generators, X, Y, Z, order="grevlex", modulus=P
        )
        if not any(poly.total_degree() == 0 for poly in basis.polys):
            survivors.append(witnesses)

    return {
        "multiplicities": list(multiplicities),
        "stabilizer_roots": list(stabilizer_roots),
        "raw_assignments": len(RAW_ASSIGNMENTS),
        "orbit_representatives": len(representatives),
        "unit_ideals": len(representatives) - len(survivors),
        "survivors": survivors,
    }


def check_all() -> list[dict]:
    results = [check_configuration(index) for index in range(len(CONFIGURATIONS))]
    for result, expected in zip(results, EXPECTED_ORBIT_COUNTS):
        assert result["orbit_representatives"] == expected, result
        assert result["unit_ideals"] == expected and not result["survivors"], result
    return results


def main() -> None:
    results = check_all()
    print("prime:", P)
    print("six-root multiplicity profile:", (10, 2, 2, 2, 2, 2))
    print("raw labelled witness assignments per chart:", len(RAW_ASSIGNMENTS))
    for index, result in enumerate(results):
        print(
            f"chart {index}: multiplicities={result['multiplicities']}, "
            f"orbit representatives={result['orbit_representatives']}, "
            f"unit ideals={result['unit_ideals']}, survivors={len(result['survivors'])}"
        )
    print("total exact unit-ideal checks:", sum(r["unit_ideals"] for r in results))


if __name__ == "__main__":
    main()
