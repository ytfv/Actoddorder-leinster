"""Reusable exact fixed-prime Hasse-system engine for six-root degree-20 slices."""
from __future__ import annotations

from itertools import permutations, product
from time import perf_counter
from typing import Any

import sympy as sp

DEGREE = 20
ROOT_COUNT = 6
DERIVATIVE_ORDERS = (18, 17, 16, 15)
ELEMENTARY_DEGREES = (2, 3, 4, 5)
VARIABLES = sp.symbols("x y z")
X, Y, Z = VARIABLES


def valuation_charts(profile: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Charts for centroid-root and minimum-valuation-root multiplicities."""
    if len(profile) != ROOT_COUNT or sum(profile) != DEGREE:
        raise ValueError("profile must have six positive parts summing to 20")
    if any(m <= 0 for m in profile):
        raise ValueError("root multiplicities must be positive")
    charts: set[tuple[int, ...]] = set()
    for centroid_multiplicity in sorted(set(profile)):
        remaining = list(profile)
        remaining.remove(centroid_multiplicity)
        for unit_multiplicity in sorted(set(remaining)):
            rest = remaining.copy()
            rest.remove(unit_multiplicity)
            charts.add((
                centroid_multiplicity,
                unit_multiplicity,
                *sorted(rest, reverse=True),
            ))
    return tuple(sorted(charts))


def symmetry_actions(multiplicities: tuple[int, ...]) -> tuple[dict[int, int], ...]:
    """Permutations of labels 2,...,5 preserving multiplicities."""
    if len(multiplicities) != ROOT_COUNT:
        raise ValueError("expected six multiplicities")
    actions = []
    for permutation in permutations(range(2, 6)):
        if all(
            multiplicities[position] == multiplicities[permutation[position - 2]]
            for position in range(2, 6)
        ):
            action = {0: 0, 1: 1}
            action.update({
                position: permutation[position - 2]
                for position in range(2, 6)
            })
            actions.append(action)
    if not actions:
        raise AssertionError("the identity action must be present")
    return tuple(actions)


def canonical_witness_assignments(
    multiplicities: tuple[int, ...],
) -> tuple[tuple[int, int, int, int], ...]:
    """Represent all 6^4 witness tuples modulo the chart stabilizer."""
    actions = symmetry_actions(multiplicities)
    representatives = {
        min(tuple(action[label] for label in assignment) for action in actions)
        for assignment in product(range(ROOT_COUNT), repeat=4)
    }
    return tuple(sorted(representatives))


def root_coordinates(
    multiplicities: tuple[int, ...], prime: int
) -> tuple[sp.Expr, ...]:
    """Coordinates (0,1,x,y,z,w), eliminating w by the weighted centroid."""
    if len(multiplicities) != ROOT_COUNT or sum(multiplicities) != DEGREE:
        raise ValueError("expected six positive multiplicities summing to 20")
    if any(m <= 0 for m in multiplicities):
        raise ValueError("root multiplicities must be positive")
    m0, m1, m2, m3, m4, m5 = multiplicities
    if m5 % prime == 0:
        raise ValueError("the eliminated multiplicity is not invertible mod p")
    w = sp.expand(-(m1 + m2 * X + m3 * Y + m4 * Z) / m5)
    return (sp.Integer(0), sp.Integer(1), X, Y, Z, w)


def polynomial_mod_prime(expression: sp.Expr, prime: int) -> sp.Poly:
    """Reduce Q[x,y,z] exactly to F_p[x,y,z], rejecting bad denominators."""
    polynomial = sp.Poly(expression, *VARIABLES, domain=sp.QQ)
    terms: dict[tuple[int, int, int], int] = {}
    for monomial, coefficient in polynomial.terms():
        numerator, denominator = map(
            int, sp.Rational(coefficient).as_numer_denom()
        )
        if denominator % prime == 0:
            raise ValueError(
                f"coefficient denominator {denominator} is not invertible mod {prime}"
            )
        value = numerator * pow(denominator, -1, prime) % prime
        if value:
            terms[monomial] = value
    return sp.Poly.from_dict(terms, VARIABLES, modulus=prime)


def hasse_root_difference_equations(
    multiplicities: tuple[int, ...], prime: int
) -> dict[tuple[int, int], sp.Poly]:
    """Return e_q(Delta_j); q=20-d for Hasse order d."""
    roots = root_coordinates(multiplicities, prime)
    result: dict[tuple[int, int], sp.Poly] = {}
    for witness in range(ROOT_COUNT):
        elementary = [sp.Integer(1)] + [sp.Integer(0)] * 5
        for other in range(ROOT_COUNT):
            if other == witness:
                continue
            difference = sp.expand(roots[witness] - roots[other])
            for _ in range(multiplicities[other]):
                for degree in range(5, 0, -1):
                    elementary[degree] = sp.expand(
                        elementary[degree] + difference * elementary[degree - 1]
                    )
        for degree in ELEMENTARY_DEGREES:
            result[witness, degree] = polynomial_mod_prime(
                elementary[degree], prime
            )
    return result


def is_unit_ideal(generators: tuple[sp.Poly, ...], prime: int) -> bool:
    """Exact Groebner unit-ideal test over F_p, not an F_p-point search."""
    basis = sp.groebner(
        generators, *VARIABLES, order="grevlex", modulus=prime
    )
    return any(polynomial.total_degree() == 0 for polynomial in basis.polys)


def check_profile(
    profile: tuple[int, ...],
    expected_orbits: dict[tuple[int, ...], int],
    prime: int = 19,
) -> tuple[dict[str, Any], ...]:
    """Check every valuation chart and witness orbit for one profile."""
    if not sp.isprime(prime):
        raise ValueError("prime must be prime")
    charts = valuation_charts(profile)
    if set(charts) != set(expected_orbits):
        raise AssertionError(
            f"chart census mismatch: got {charts}, expected {tuple(expected_orbits)}"
        )
    results: list[dict[str, Any]] = []
    for chart in charts:
        start = perf_counter()
        equations = hasse_root_difference_equations(chart, prime)
        assignments = canonical_witness_assignments(chart)
        expected = expected_orbits[chart]
        if len(assignments) != expected:
            raise AssertionError(
                f"{chart}: expected {expected} witness orbits, got {len(assignments)}"
            )
        failures = []
        for index, witnesses in enumerate(assignments):
            generators = tuple(
                equations[witness, degree]
                for witness, degree in zip(witnesses, ELEMENTARY_DEGREES)
            )
            if not is_unit_ideal(generators, prime):
                failures.append((index, witnesses))
        if failures:
            raise AssertionError(
                f"{chart}: non-unit systems found: {failures[:20]}"
            )
        result = {
            "multiplicities": chart,
            "raw_assignments": ROOT_COUNT**4,
            "symmetry_orbits": len(assignments),
            "unit_ideals": len(assignments),
            "elapsed_seconds": round(perf_counter() - start, 3),
        }
        results.append(result)
        print(
            f"chart {chart}: {result['unit_ideals']}/{result['symmetry_orbits']} "
            f"unit ideals over F_{prime} ({result['elapsed_seconds']}s)",
            flush=True,
        )
    total = sum(int(result["unit_ideals"]) for result in results)
    if total != sum(expected_orbits.values()):
        raise AssertionError("unit-ideal count does not match the orbit census")
    return tuple(results)
