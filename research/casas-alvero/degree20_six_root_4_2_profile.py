#!/usr/bin/env python3
"""Exact mod-19 exclusion of degree-20 six-root multiplicities (4,4,4,4,2,2).

The centroid and minimum-19-adic-valuation roots are fixed at 0 and 1.
Among the other four roots, choose the eliminated root to have minimum
multiplicity. The four Hasse equations at orders 18,17,16,15 are checked
over F_19. Only equal-multiplicity roots among the three remaining free
roots are quotiented. The four charts require 776,371,371,371 orbit checks.
"""
from __future__ import annotations

from itertools import permutations, product

import sympy as sp

P = 19
X, Y, Z = sp.symbols("x y z")
RAW_ASSIGNMENTS = tuple(product(range(6), repeat=4))
CONFIGURATIONS = (
    ((4, 4, 4, 4, 2, 2), (2, 3)),
    ((4, 2, 4, 4, 4, 2), (2, 3, 4)),
    ((2, 4, 4, 4, 4, 2), (2, 3, 4)),
    ((2, 2, 4, 4, 4, 4), (2, 3, 4)),
)
EXPECTED_ORBIT_COUNTS = (776, 371, 371, 371)


def canonical_assignments(stabilizer_roots: tuple[int, ...]) -> list[tuple[int, ...]]:
    """One representative per orbit under equal-multiplicity root relabelling."""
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


def to_modular_polynomial(expression):
    """Map a rational polynomial to F_19[x,y,z], inverting unit denominators."""
    rational_poly = sp.Poly(expression, X, Y, Z, domain=sp.QQ)
    terms = []
    for monomial, coefficient in rational_poly.terms():
        numerator, denominator = map(int, coefficient.as_numer_denom())
        value = numerator * pow(denominator, -1, P) % P
        if value:
            terms.append(value * X**monomial[0] * Y**monomial[1] * Z**monomial[2])
    return sp.expand(sum(terms, sp.Integer(0)))


def equations(multiplicities: tuple[int, ...]):
    """Compute E[j,s] = e_s(Delta_j), after eliminating the last root."""
    m = multiplicities
    last_root = sp.expand(
        -(m[1] + m[2] * X + m[3] * Y + m[4] * Z) / m[5]
    )
    roots = [sp.Integer(0), sp.Integer(1), X, Y, Z, last_root]
    result = {}
    for j in range(6):
        differences = []
        for ell in range(6):
            if ell != j:
                differences.extend([sp.expand(roots[j] - roots[ell])] * m[ell])
        elementary = [sp.Integer(1)] + [sp.Integer(0)] * 5
        for difference in differences:
            for order in range(5, 0, -1):
                elementary[order] = sp.expand(
                    elementary[order] + difference * elementary[order - 1]
                )
        for order in range(2, 6):
            result[j, order] = to_modular_polynomial(elementary[order])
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
    print("six-root multiplicity profile:", (4, 4, 4, 4, 2, 2))
    for index, result in enumerate(results):
        print(
            f"chart {index}: multiplicities={result['multiplicities']}, "
            f"orbit representatives={result['orbit_representatives']}, "
            f"unit ideals={result['unit_ideals']}, survivors={len(result['survivors'])}"
        )
    print("total exact unit-ideal checks:", sum(r["unit_ideals"] for r in results))


if __name__ == "__main__":
    main()
