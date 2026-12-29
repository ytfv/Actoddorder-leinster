#!/usr/bin/env python3
"""Exact six-root exclusion for degree-20 profile (4,4,3,3,3,3).

The centroid root and a minimum-valuation non-centroid root are fixed at 0
and 1. The remaining four roots are relabelled so that the eliminated root
has minimum multiplicity. Three charts are excluded modulo 19. In the fourth
chart, 770 systems are excluded modulo 29 and the six residual systems have
unit ideals over Q.
"""
from __future__ import annotations

from itertools import permutations, product

import sympy as sp

X, Y, Z = sp.symbols("x y z")
RAW_ASSIGNMENTS = tuple(product(range(6), repeat=4))
CONFIGURATIONS = (
    ((4, 4, 3, 3, 3, 3), (2, 3, 4)),
    ((4, 3, 4, 3, 3, 3), (3, 4)),
    ((3, 4, 4, 3, 3, 3), (3, 4)),
    ((3, 3, 4, 4, 3, 3), (2, 3)),
)
EXPECTED_ORBIT_COUNTS = (371, 776, 776, 776)
MODULAR_PRIMES = (19, 19, 19, 29)
EXPECTED_MODULAR_UNIT_COUNTS = (371, 776, 776, 770)
EXPECTED_RATIONAL_RESIDUALS = (
    (1, 1, 2, 2),
    (2, 3, 1, 0),
    (2, 3, 4, 0),
    (2, 3, 5, 0),
    (4, 4, 2, 2),
    (5, 5, 2, 2),
)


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


def to_modular_polynomial(expression, prime: int):
    """Map a rational polynomial to F_prime[x,y,z], inverting unit denominators."""
    rational_poly = sp.Poly(expression, X, Y, Z, domain=sp.QQ)
    terms = []
    for monomial, coefficient in rational_poly.terms():
        numerator, denominator = map(int, coefficient.as_numer_denom())
        value = numerator * pow(denominator, -1, prime) % prime
        if value:
            terms.append(value * X**monomial[0] * Y**monomial[1] * Z**monomial[2])
    return sp.expand(sum(terms, sp.Integer(0)))


def equations(multiplicities: tuple[int, ...], prime: int | None = None):
    """Compute E[j,s] = e_s(Delta_j), optionally reduced modulo prime."""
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
            value = elementary[order]
            result[j, order] = (
                value if prime is None else to_modular_polynomial(value, prime)
            )
    return roots, result


def is_unit_ideal(generators, prime: int | None = None) -> bool:
    kwargs = {} if prime is None else {"modulus": prime}
    basis = sp.groebner(generators, X, Y, Z, order="grevlex", **kwargs)
    return any(poly.total_degree() == 0 for poly in basis.polys)


def audit_configuration(index: int) -> dict:
    multiplicities, stabilizer_roots = CONFIGURATIONS[index]
    prime = MODULAR_PRIMES[index]
    _, modular_equations = equations(multiplicities, prime)
    representatives = canonical_assignments(stabilizer_roots)
    modular_survivors = []
    for witnesses in representatives:
        generators = [
            modular_equations[witnesses[0], 2],
            modular_equations[witnesses[1], 3],
            modular_equations[witnesses[2], 4],
            modular_equations[witnesses[3], 5],
        ]
        if not is_unit_ideal(generators, prime):
            modular_survivors.append(witnesses)

    rational_units = 0
    rational_survivors = []
    if index < 3:
        rational_survivors = list(modular_survivors)
    else:
        _, rational_equations = equations(multiplicities)
        for witnesses in modular_survivors:
            generators = [
                rational_equations[witnesses[0], 2],
                rational_equations[witnesses[1], 3],
                rational_equations[witnesses[2], 4],
                rational_equations[witnesses[3], 5],
            ]
            if is_unit_ideal(generators):
                rational_units += 1
            else:
                rational_survivors.append(witnesses)

    return {
        "multiplicities": list(multiplicities),
        "stabilizer_roots": list(stabilizer_roots),
        "prime": prime,
        "orbit_representatives": len(representatives),
        "modular_unit_ideals": len(representatives) - len(modular_survivors),
        "modular_survivors": modular_survivors,
        "rational_unit_ideals": rational_units,
        "rational_survivors": rational_survivors,
    }


def run_audit() -> list[dict]:
    results = [audit_configuration(index) for index in range(len(CONFIGURATIONS))]
    for index, result in enumerate(results):
        assert result["orbit_representatives"] == EXPECTED_ORBIT_COUNTS[index], result
        assert result["modular_unit_ideals"] == EXPECTED_MODULAR_UNIT_COUNTS[index], result
        assert result["rational_survivors"] == [], result
    assert results[3]["modular_survivors"] == list(EXPECTED_RATIONAL_RESIDUALS), results[3]
    assert sum(r["modular_unit_ideals"] for r in results) == 2693
    assert sum(r["rational_unit_ideals"] for r in results) == 6
    return results


def main() -> None:
    results = run_audit()
    print("six-root multiplicity profile:", (4, 4, 3, 3, 3, 3))
    for index, result in enumerate(results):
        print(
            f"chart {index}: multiplicities={result['multiplicities']}, "
            f"prime={result['prime']}, orbit representatives={result['orbit_representatives']}, "
            f"modular units={result['modular_unit_ideals']}, "
            f"rational residual units={result['rational_unit_ideals']}, "
            f"unresolved={len(result['rational_survivors'])}"
        )
    print("total modular unit ideals:", sum(r["modular_unit_ideals"] for r in results))
    print("total exact rational unit ideals:", sum(r["rational_unit_ideals"] for r in results))


if __name__ == "__main__":
    main()
