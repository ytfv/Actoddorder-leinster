#!/usr/bin/env python3
"""Exact finite-field pilot for one six-root valuation-normalized chart.

This is deliberately a pilot, not a six-root exclusion. It tests the chart
m=(1,1,2,5,5,6), roots (0,1,x,y,z,w), with the centroid eliminating w,
against every symmetry-reduced assignment of Hasse witnesses of orders
18,17,16,15. It computes exact Groebner bases over F_17 and F_19.

Expected regression counts from an independent exact run:
  p=17: 156 proper witness ideals, 620 unit ideals.
  p=19: 776 proper witness ideals,   0 unit ideals.
  p=23: assignment (0,0,1,1) has a common zero (x,y,z)=(13,21,21).

A proper ideal here means only that this one modular chart does not provide
a unit-ideal certificate for that assignment. It is not a CA counterexample.
Conversely, unit ideals for this chart do not establish the fixed-prime
transfer theorem; all 1,038 valuation-normalized charts are required.
"""
from __future__ import annotations

import sympy as sp

from degree20_six_root_setup import (
    canonical_witness_assignments,
    equations_for_assignment,
)

PROFILE = (1, 1, 2, 5, 5, 6)
ORDERS = (18, 17, 16, 15)


def scan(prime: int) -> tuple[int, int]:
    x, y, z = sp.symbols("x y z")
    assignments = canonical_witness_assignments(PROFILE)
    if len(assignments) != 776:
        raise AssertionError(f"expected 776 witness orbits, got {len(assignments)}")

    unit = 0
    proper = 0
    for number, assignment in enumerate(assignments, start=1):
        equations = equations_for_assignment(
            PROFILE, assignment, prime, (x, y, z)
        )
        basis = sp.groebner(
            [equation.as_expr() for equation in equations],
            x, y, z,
            modulus=prime,
            order="grevlex",
        )
        is_unit = len(basis.polys) == 1 and basis.polys[0].as_expr() == 1
        if is_unit:
            unit += 1
        else:
            proper += 1
        if number % 100 == 0:
            print(
                f"p={prime}: {number}/776 checked; "
                f"unit={unit}, proper={proper}",
                flush=True,
            )

    print(f"p={prime}: final unit={unit}, proper={proper}", flush=True)
    return unit, proper


def main() -> None:
    expected = {17: (620, 156), 19: (0, 776)}
    for prime in (17, 19):
        result = scan(prime)
        if result != expected[prime]:
            raise AssertionError(
                f"p={prime}: expected {expected[prime]}, obtained {result}"
            )

    # One exact positive-characteristic witness is enough to rule out p=23
    # as the common prime for this chart.
    x, y, z = sp.symbols("x y z")
    assignment = (0, 0, 1, 1)
    equations = equations_for_assignment(PROFILE, assignment, 23, (x, y, z))
    point = {x: 13, y: 21, z: 21}
    values = [int(equation.as_expr().subs(point)) % 23 for equation in equations]
    if values != [0, 0, 0, 0]:
        raise AssertionError(f"p=23 point check failed: {values}")
    print("p=23: assignment (0,0,1,1) has exact F_23 point (13,21,21).")
    print("PASS: finite-field pilot regressions reproduced.")


if __name__ == "__main__":
    main()
