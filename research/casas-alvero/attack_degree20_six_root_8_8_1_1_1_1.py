#!/usr/bin/env python3
"""Mixed F_31 / Q exact exclusion for the degree-20 profile (8,8,1,1,1,1).

For each of the 1,349 symmetry-reduced Hasse-witness systems, either:
  * its ideal is the unit ideal over F_31, with one common prime across all
    charts and assignments; or
  * its ideal is already the unit ideal over Q.

The rational cases are checked only where the F_31 ideal is non-unit.
"""
from __future__ import annotations

from typing import Any

import sympy as sp

from degree20_six_root_fixed_prime import (
    ELEMENTARY_DEGREES,
    VARIABLES,
    canonical_witness_assignments,
    hasse_root_difference_equations,
    root_coordinates,
    valuation_charts,
)

PROFILE = (8, 8, 1, 1, 1, 1)
PRIME = 31
EXPECTED_ORBITS = {
    (1, 1, 8, 8, 1, 1): 456,
    (1, 8, 8, 1, 1, 1): 371,
    (8, 1, 8, 1, 1, 1): 371,
    (8, 8, 1, 1, 1, 1): 151,
}
EXPECTED_MODULAR_UNITS = {
    (1, 1, 8, 8, 1, 1): 444,
    (1, 8, 8, 1, 1, 1): 359,
    (8, 1, 8, 1, 1, 1): 367,
    (8, 8, 1, 1, 1, 1): 149,
}


def rational_hasse_root_difference_equations(
    multiplicities: tuple[int, ...],
) -> dict[tuple[int, int], sp.Poly]:
    """Build the same root-difference equations over Q, before reduction."""
    roots = root_coordinates(multiplicities, PRIME)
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
            result[witness, degree] = sp.Poly(
                elementary[degree], *VARIABLES, domain=sp.QQ
            )
    return result


def is_unit_over_q(generators: tuple[sp.Poly, ...]) -> bool:
    """Exact characteristic-zero unit-ideal test."""
    basis = sp.groebner(
        generators, *VARIABLES, order="grevlex", domain=sp.QQ
    )
    return any(
        polynomial.total_degree() == 0 and polynomial.as_expr() != 0
        for polynomial in basis.polys
    )


def check_profile() -> tuple[dict[str, Any], ...]:
    """Exhaust every chart and witness orbit using the mixed certificate."""
    if not sp.isprime(PRIME) or PRIME <= 15 or 20 % PRIME == 0:
        raise AssertionError("the fixed prime must be prime, exceed 15, and not divide 20")

    charts = valuation_charts(PROFILE)
    if set(charts) != set(EXPECTED_ORBITS):
        raise AssertionError(f"unexpected chart census: {charts}")

    results = []
    for chart in charts:
        assignments = canonical_witness_assignments(chart)
        if len(assignments) != EXPECTED_ORBITS[chart]:
            raise AssertionError(
                f"{chart}: expected {EXPECTED_ORBITS[chart]} witness orbits, "
                f"got {len(assignments)}"
            )

        modular_equations = hasse_root_difference_equations(chart, PRIME)
        rational_equations = rational_hasse_root_difference_equations(chart)
        modular_units = 0
        rational_units = 0
        unresolved = []

        for witnesses in assignments:
            modular_generators = tuple(
                modular_equations[witness, degree]
                for witness, degree in zip(witnesses, ELEMENTARY_DEGREES)
            )
            modular_basis = sp.groebner(
                modular_generators,
                *VARIABLES,
                order="grevlex",
                modulus=PRIME,
            )
            modular_unit = any(
                polynomial.total_degree() == 0
                and polynomial.as_expr() != 0
                for polynomial in modular_basis.polys
            )
            if modular_unit:
                modular_units += 1
                continue

            rational_generators = tuple(
                rational_equations[witness, degree]
                for witness, degree in zip(witnesses, ELEMENTARY_DEGREES)
            )
            if is_unit_over_q(rational_generators):
                rational_units += 1
            else:
                unresolved.append(witnesses)

        if unresolved:
            raise AssertionError(
                f"{chart}: mixed certificate leaves witness systems {unresolved[:20]}"
            )
        if modular_units != EXPECTED_MODULAR_UNITS[chart]:
            raise AssertionError(
                f"{chart}: expected {EXPECTED_MODULAR_UNITS[chart]} F_31 units, "
                f"got {modular_units}"
            )
        if rational_units != EXPECTED_ORBITS[chart] - EXPECTED_MODULAR_UNITS[chart]:
            raise AssertionError(
                f"{chart}: unexpected rational unit count {rational_units}"
            )

        result = {
            "chart": chart,
            "witness_orbits": len(assignments),
            "F31_unit_ideals": modular_units,
            "Q_unit_ideals": rational_units,
            "unresolved": 0,
        }
        results.append(result)
        print(
            f"chart {chart}: {modular_units} F_31 units + "
            f"{rational_units} Q units = {len(assignments)} / "
            f"{len(assignments)}",
            flush=True,
        )

    total_modular = sum(int(row["F31_unit_ideals"]) for row in results)
    total_rational = sum(int(row["Q_unit_ideals"]) for row in results)
    if (total_modular, total_rational) != (1319, 30):
        raise AssertionError(
            f"unexpected global split: F_31={total_modular}, Q={total_rational}"
        )
    print(
        f"PASS: {total_modular} common-prime F_31 unit ideals + "
        f"{total_rational} exact Q unit ideals = 1,349"
    )
    return tuple(results)


if __name__ == "__main__":
    check_profile()
