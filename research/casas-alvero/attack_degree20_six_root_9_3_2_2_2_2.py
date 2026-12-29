#!/usr/bin/env python3
"""Fixed-prime exact exclusion test for the six-root profile (9,3,2,2,2,2).

The code enumerates every valuation-normalized chart and every assignment of
the Hasse witnesses for orders 18,17,16,15, modulo the equal-multiplicity
root symmetries.  It computes exact Groebner bases over GF(19); the expected
result is the unit ideal in all 2,562 systems.

This is a computer-assisted proof of one multiplicity profile only.  The
characteristic-zero transfer argument and its hypotheses are recorded in
attack-11-six-root-9-3-2-2-2-2-profile.md.
"""
from __future__ import annotations

import argparse
from itertools import permutations, product
from time import perf_counter

import sympy as sp

PROFILE = (9, 3, 2, 2, 2, 2)
PRIME = 19
DEGREES = (18, 17, 16, 15)
ELEMENTARY_DEGREES = (2, 3, 4, 5)
VARIABLES = sp.symbols("x y z")
X, Y, Z = VARIABLES
T = sp.Symbol("T")

# The expected orbit counts are a regression guard for the chart and
# stabilizer enumeration, not assumptions in the Groebner computations.
EXPECTED_ORBITS = {
    (2, 2, 9, 3, 2, 2): 776,
    (2, 3, 9, 2, 2, 2): 371,
    (2, 9, 3, 2, 2, 2): 371,
    (3, 2, 9, 2, 2, 2): 371,
    (3, 9, 2, 2, 2, 2): 151,
    (9, 2, 3, 2, 2, 2): 371,
    (9, 3, 2, 2, 2, 2): 151,
}


def valuation_charts() -> tuple[tuple[int, ...], ...]:
    """All charts (centroid multiplicity, unit-root multiplicity, sorted rest).

    Root 0 is the centroid, root 1 is a non-centroid root normalized to 1,
    and roots 2,...,5 are the remaining coordinates.  The unit-root
    multiplicity is not required to be maximal: it is chosen by minimum
    19-adic valuation in the descent argument.
    """
    charts: set[tuple[int, ...]] = set()
    for centroid_multiplicity in sorted(set(PROFILE)):
        remaining = list(PROFILE)
        remaining.remove(centroid_multiplicity)
        for unit_multiplicity in sorted(set(remaining)):
            rest = remaining.copy()
            rest.remove(unit_multiplicity)
            chart = (
                centroid_multiplicity,
                unit_multiplicity,
                *sorted(rest, reverse=True),
            )
            charts.add(chart)
    result = tuple(sorted(charts))
    if set(result) != set(EXPECTED_ORBITS):
        raise AssertionError(f"unexpected valuation charts: {result}")
    return result


def symmetry_actions(
    multiplicities: tuple[int, ...],
) -> tuple[dict[int, int], ...]:
    """Permutations of roots 2,...,5 preserving their multiplicities.

    The centroid root 0 and normalized root 1 must stay fixed.  These are
    precisely the relabellings that preserve the chart and its equations.
    """
    actions = []
    for permutation in permutations(range(2, 6)):
        if all(
            multiplicities[position] == multiplicities[permutation[position - 2]]
            for position in range(2, 6)
        ):
            action = {0: 0, 1: 1}
            action.update(
                {position: permutation[position - 2] for position in range(2, 6)}
            )
            actions.append(action)
    if not actions:
        raise AssertionError("the identity symmetry must be present")
    return tuple(actions)


def canonical_witness_assignments(
    multiplicities: tuple[int, ...],
) -> tuple[tuple[int, int, int, int], ...]:
    """One representative for each orbit of 6^4 labelled witness choices."""
    actions = symmetry_actions(multiplicities)
    representatives = {
        min(tuple(action[label] for label in assignment) for action in actions)
        for assignment in product(range(6), repeat=4)
    }
    return tuple(sorted(representatives))


def root_coordinates(
    multiplicities: tuple[int, ...],
) -> tuple[sp.Expr, ...]:
    """Coordinates (0,1,x,y,z,w) after the weighted-centroid equation."""
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("expected six multiplicities summing to degree 20")
    if max(multiplicities) > 9 or min(multiplicities) <= 0:
        raise ValueError("unexpected multiplicity profile")
    m0, m1, m2, m3, m4, m5 = multiplicities
    if m5 % PRIME == 0:
        raise ValueError("the eliminated multiplicity must be invertible mod 19")
    w = sp.expand(-(m1 + m2 * X + m3 * Y + m4 * Z) / m5)
    return (sp.Integer(0), sp.Integer(1), X, Y, Z, w)


def polynomial_mod_prime(expression: sp.Expr) -> sp.Poly:
    """Reduce a rational polynomial to GF(19), rejecting bad denominators."""
    polynomial = sp.Poly(expression, *VARIABLES, domain=sp.QQ)
    terms: dict[tuple[int, int, int], int] = {}
    for monomial, coefficient in polynomial.terms():
        numerator, denominator = map(
            int, sp.Rational(coefficient).as_numer_denom()
        )
        if denominator % PRIME == 0:
            raise ValueError(
                f"coefficient denominator {denominator} is not invertible mod {PRIME}"
            )
        value = numerator * pow(denominator, -1, PRIME) % PRIME
        if value:
            terms[monomial] = value
    return sp.Poly.from_dict(terms, VARIABLES, modulus=PRIME)


def hasse_root_difference_equations(
    multiplicities: tuple[int, ...],
) -> dict[tuple[int, int], sp.Poly]:
    """Return E[j,q]=e_q(Delta_j) for j=0,...,5 and q=2,...,5.

    If alpha_j is a root with multiplicity m_j, then
      f(alpha_j+T) = T^m_j * product_{l != j}
                    (alpha_j-alpha_l+T)^m_l.
    Hence H^[d]f(alpha_j)=e_(20-d)(Delta_j) whenever d >= m_j.
    """
    roots = root_coordinates(multiplicities)
    result: dict[tuple[int, int], sp.Poly] = {}
    for witness in range(6):
        elementary = [sp.Integer(1)] + [sp.Integer(0)] * 5
        for other in range(6):
            if other == witness:
                continue
            difference = sp.expand(roots[witness] - roots[other])
            for _ in range(multiplicities[other]):
                for degree in range(5, 0, -1):
                    elementary[degree] = sp.expand(
                        elementary[degree] + difference * elementary[degree - 1]
                    )
        for degree in ELEMENTARY_DEGREES:
            result[witness, degree] = polynomial_mod_prime(elementary[degree])
    return result


def assignment_generators(
    equations: dict[tuple[int, int], sp.Poly],
    witnesses: tuple[int, int, int, int],
) -> tuple[sp.Poly, ...]:
    """Equations for Hasse orders 18,17,16,15, in that order."""
    return tuple(
        equations[witness, elementary_degree]
        for witness, elementary_degree in zip(witnesses, ELEMENTARY_DEGREES)
    )


def is_unit_ideal(generators: tuple[sp.Poly, ...]) -> bool:
    """Exact Groebner check over GF(19), not a finite-field point search."""
    basis = sp.groebner(
        generators, *VARIABLES, order="grevlex", modulus=PRIME
    )
    return any(polynomial.total_degree() == 0 for polynomial in basis.polys)


def check_chart(multiplicities: tuple[int, ...]) -> dict[str, object]:
    """Check every witness orbit in a single valuation chart."""
    equations = hasse_root_difference_equations(multiplicities)
    assignments = canonical_witness_assignments(multiplicities)
    expected = EXPECTED_ORBITS[multiplicities]
    if len(assignments) != expected:
        raise AssertionError(
            f"{multiplicities}: expected {expected} witness orbits, got {len(assignments)}"
        )

    failures = []
    for index, witnesses in enumerate(assignments):
        if not is_unit_ideal(assignment_generators(equations, witnesses)):
            failures.append((index, witnesses))
    if failures:
        raise AssertionError(
            f"{multiplicities}: non-unit witness systems: {failures[:20]}"
        )
    return {
        "multiplicities": multiplicities,
        "raw_assignments": 6**4,
        "symmetry_orbits": len(assignments),
        "unit_ideals": len(assignments),
    }


def check_all() -> tuple[dict[str, object], ...]:
    """Run all seven charts; one common prime is used throughout."""
    results = []
    for chart in valuation_charts():
        start = perf_counter()
        result = check_chart(chart)
        result["elapsed_seconds"] = round(perf_counter() - start, 3)
        results.append(result)
        print(
            f"chart {chart}: {result['symmetry_orbits']} / "
            f"{result['unit_ideals']} unit ideals "
            f"({result['elapsed_seconds']}s)",
            flush=True,
        )
    if sum(int(result["unit_ideals"]) for result in results) != 2562:
        raise AssertionError("the total number of unit-ideal checks is not 2,562")
    return tuple(results)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--chart",
        type=int,
        choices=range(7),
        help="run only one of the seven charts (for local debugging)",
    )
    args = parser.parse_args()

    if args.chart is not None:
        chart = valuation_charts()[args.chart]
        result = check_chart(chart)
        print(result)
        return

    results = check_all()
    print("prime:", PRIME)
    print("profile:", PROFILE)
    print("valuation charts:", len(results))
    print("total symmetry-reduced systems:", sum(int(r["symmetry_orbits"]) for r in results))
    print("total exact unit ideals:", sum(int(r["unit_ideals"]) for r in results))


if __name__ == "__main__":
    main()
