#!/usr/bin/env python3
"""Independent direct-Taylor audit of the degree-20 (5,3,3,3,3,3) profile.

Unlike the primary verifier, this implementation does not build elementary
symmetric functions of the root differences. It expands
    f(alpha_j + T) = T**m_j * product_{i != j}(alpha_j-alpha_i+T)**m_i
directly in F_19[T, x, y, z], extracts the four required Hasse coefficients,
and checks all witness-orbit ideals independently.

The exact finite-field computation is conditional on the separate
19-adic minimum-valuation reduction in attack-11-six-root-5-3-profile.md.
It is not a formal proof of that valuation bridge or of the full conjecture.
Requires SymPy 1.14.0.
"""
from __future__ import annotations

from itertools import permutations, product
from math import comb

import sympy as sp
from sympy import GF, ring

PRIME = 19
ORDERS = (18, 17, 16, 15)
SYMBOLS = sp.symbols("x y z")
RAW_ASSIGNMENTS = tuple(product(range(6), repeat=4))
CONFIGURATIONS = (
    ((3, 3, 5, 3, 3, 3), (3, 4, 5), 371),
    ((3, 5, 3, 3, 3, 3), (2, 3, 4, 5), 151),
    ((5, 3, 3, 3, 3, 3), (2, 3, 4, 5), 151),
)


def canonical_orbits(stabilizer_roots: tuple[int, ...]):
    """Return canonical representatives and independently check orbit coverage."""
    actions = []
    for permuted_roots in permutations(stabilizer_roots):
        mapping = list(range(6))
        for source, target in zip(stabilizer_roots, permuted_roots):
            mapping[source] = target
        actions.append(tuple(mapping))

    representatives = sorted({
        min(tuple(action[label] for label in assignment)
            for action in actions)
        for assignment in RAW_ASSIGNMENTS
    })

    covered = {
        tuple(action[label] for label in representative)
        for representative in representatives
        for action in actions
    }
    assert covered == set(RAW_ASSIGNMENTS)
    return representatives


def as_sympy_poly(value):
    """Convert a polynomial-ring element to SymPy Poly over F_19."""
    if not value:
        return sp.Poly(0, *SYMBOLS, modulus=PRIME)
    terms = {
        monomial: int(coefficient) % PRIME
        for monomial, coefficient in value.to_dict().items()
    }
    return sp.Poly.from_dict(terms, SYMBOLS, modulus=PRIME)


def local_hasse_coefficient(ring_zero, ring_one, multiplicities, roots,
                            root_index: int, order: int):
    """Compute [T^order] f(alpha_root + T) by direct truncated convolution."""
    root_multiplicity = multiplicities[root_index]
    target = order - root_multiplicity
    if target < 0:
        return ring_zero

    coefficients = [ring_one] + [ring_zero] * target
    for other_index, other_multiplicity in enumerate(multiplicities):
        if other_index == root_index:
            continue

        delta = roots[root_index] - roots[other_index]
        factor = [
            (comb(other_multiplicity, q) % PRIME)
            * delta ** (other_multiplicity - q)
            for q in range(min(other_multiplicity, target) + 1)
        ]

        next_coefficients = [ring_zero] * (target + 1)
        for old_degree in range(target + 1):
            max_new_degree = min(len(factor) - 1, target - old_degree)
            for new_degree in range(max_new_degree + 1):
                next_coefficients[old_degree + new_degree] += (
                    coefficients[old_degree] * factor[new_degree]
                )
        coefficients = next_coefficients

    return coefficients[target]


def chart_equations(multiplicities: tuple[int, ...]):
    """Build Hasse evaluations directly from local Taylor expansions."""
    ring_context, x, y, z = ring("x,y,z", GF(PRIME))
    inverse_last_multiplicity = pow(multiplicities[5], -1, PRIME)
    last_root = -(
        multiplicities[1] + multiplicities[2] * x
        + multiplicities[3] * y + multiplicities[4] * z
    ) * inverse_last_multiplicity
    roots = [ring_context.zero, ring_context.one, x, y, z, last_root]

    evaluations = {}
    for root_index in range(6):
        for order in ORDERS:
            value = local_hasse_coefficient(
                ring_context.zero, ring_context.one, multiplicities,
                roots, root_index, order
            )
            evaluations[(root_index, order)] = as_sympy_poly(value)
    return evaluations


def check_chart(multiplicities: tuple[int, ...],
                stabilizer_roots: tuple[int, ...],
                expected_orbits: int):
    """Check every witness-orbit ideal over the residue field."""
    representatives = canonical_orbits(stabilizer_roots)
    assert len(representatives) == expected_orbits

    evaluations = chart_equations(multiplicities)
    nonunit_witnesses = []

    for witnesses in representatives:
        generators = [
            evaluations[(witness, order)]
            for witness, order in zip(witnesses, ORDERS)
        ]
        basis = sp.groebner(
            generators, *SYMBOLS, order="grevlex", modulus=PRIME
        )
        if not any(poly.total_degree() == 0 for poly in basis.polys):
            nonunit_witnesses.append(witnesses)

    assert not nonunit_witnesses, (
        multiplicities, nonunit_witnesses[:10]
    )
    return {
        "multiplicities": multiplicities,
        "orbit_representatives": len(representatives),
        "unit_ideals": len(representatives),
        "survivors": (),
    }


def run_audit():
    results = [
        check_chart(multiplicities, stabilizer, expected)
        for multiplicities, stabilizer, expected in CONFIGURATIONS
    ]
    assert [result["unit_ideals"] for result in results] == [371, 151, 151]
    assert sum(result["unit_ideals"] for result in results) == 673
    return results


if __name__ == "__main__":
    for result in run_audit():
        print(
            f"{result['multiplicities']}: "
            f"{result['unit_ideals']} direct-Taylor unit ideals"
        )
    print("PASS: all 673 independent F_19 witness systems are empty.")
