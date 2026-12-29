#!/usr/bin/env python3
"""Independent moment-form audit of the degree-20 six-root Hasse equations.

The residual multiplicity profile is (1,1,2,5,5,6). We centre at the
simple centroid root 0, scale the other simple root to 1, and eliminate
z = -(1 + 2u + 5v + 5w)/6.

For each of the six possible witness roots and each Hasse order 18,17,16,15,
this script checks exactly over QQ that the weighted-moment/Newton equation
is the stated nonzero scalar multiple (2,3,24,30) of the direct Hasse
coefficient evaluation. It also audits the 5<->5 witness-orbit quotient
used by the exact Groebner scan, including its variable-swap symmetry.

This validates equation construction and orbit indexing; it does not prove
that any of the Groebner ideals is the unit ideal or discharge the upstream
multiplicity-bound and p-adic-transfer hypotheses.
"""
from __future__ import annotations

from itertools import product
from math import comb

import sympy as sp

X, u, v, w = sp.symbols("X u v w")
VARIABLES = (u, v, w)
PROFILE = (1, 1, 2, 5, 5, 6)
ORDERS = (18, 17, 16, 15)
SCALES = {18: 2, 17: 3, 16: 24, 15: 30}


def root_positions() -> tuple[sp.Expr, ...]:
    z = -(1 + 2 * u + 5 * v + 5 * w) / 6
    roots = (sp.Integer(0), sp.Integer(1), u, v, w, sp.expand(z))
    assert sp.expand(sum(m * a for m, a in zip(PROFILE, roots))) == 0
    return roots


def direct_hasse_evaluations(
    roots: tuple[sp.Expr, ...],
) -> dict[int, tuple[sp.Poly, ...]]:
    """Build H^[k]f at each root directly from the polynomial coefficients."""
    polynomial = sp.Poly(sp.Integer(1), X, domain="EX")
    for root, multiplicity in zip(roots, PROFILE):
        polynomial *= sp.Poly(X - root, X, domain="EX") ** multiplicity

    result: dict[int, tuple[sp.Poly, ...]] = {}
    for order in ORDERS:
        derivative = sp.expand(
            sum(
                coefficient * comb(power[0], order) * X ** (power[0] - order)
                for power, coefficient in polynomial.terms()
                if power[0] >= order
            )
        )
        evaluations = tuple(
            sp.Poly(sp.expand(derivative.subs(X, root)), *VARIABLES, domain=sp.QQ)
            for root in roots
        )
        result[order] = evaluations
    return result


def moment_hasse_equations(
    roots: tuple[sp.Expr, ...],
) -> dict[int, tuple[sp.Poly, ...]]:
    """Build scaled Hasse evaluations from weighted moments and Newton sums."""
    moments = [
        sp.expand(sum(m * root**r for m, root in zip(PROFILE, roots)))
        for r in range(6)
    ]
    assert sp.expand(moments[0] - 20) == 0
    assert sp.expand(moments[1]) == 0

    result: dict[int, tuple[sp.Poly, ...]] = {}
    for order in ORDERS:
        target = 20 - order
        evaluations = []
        for root in roots:
            power_sums = [sp.Integer(0)]
            for r in range(1, target + 1):
                power_sum = sum(
                    (-1) ** s * comb(r, s) * root ** (r - s) * moments[s]
                    for s in range(r + 1)
                )
                power_sums.append(sp.expand(power_sum))

            elementary = [sp.Integer(1)]
            for r in range(1, target + 1):
                numerator = sum(
                    (-1) ** (s - 1) * elementary[r - s] * power_sums[s]
                    for s in range(1, r + 1)
                )
                elementary.append(sp.cancel(numerator / r))

            scaled = sp.expand(SCALES[order] * elementary[target])
            evaluations.append(sp.Poly(scaled, *VARIABLES, domain=sp.QQ))
        result[order] = tuple(evaluations)
    return result


def swap_five_labels(assignment: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(4 if root == 3 else 3 if root == 4 else root for root in assignment)


def audit_witness_orbits() -> int:
    assignments = list(product(range(6), repeat=4))
    fixed = [a for a in assignments if swap_five_labels(a) == a]
    representatives = {min(a, swap_five_labels(a)) for a in assignments}
    assert len(assignments) == 6**4 == 1296
    assert len(fixed) == 4**4 == 256
    assert len(representatives) == 776
    assert len(representatives) == (len(assignments) + len(fixed)) // 2
    assert all(min(a, swap_five_labels(a)) in representatives for a in assignments)
    return len(representatives)


def audit_equations() -> int:
    roots = root_positions()
    direct = direct_hasse_evaluations(roots)
    moment = moment_hasse_equations(roots)
    checks = 0

    for order in ORDERS:
        for root_index in range(6):
            difference = moment[order][root_index] - SCALES[order] * direct[order][root_index]
            assert difference.is_zero, (
                f"moment/direct mismatch: order={order}, root={root_index}"
            )
            checks += 1

            swapped_direct = direct[order][root_index].as_expr().subs(
                {v: w, w: v}, simultaneous=True
            )
            swapped_moment = moment[order][root_index].as_expr().subs(
                {v: w, w: v}, simultaneous=True
            )
            if root_index in (3, 4):
                partner = 7 - root_index
                assert sp.Poly(
                    swapped_direct - direct[order][partner].as_expr(),
                    *VARIABLES,
                    domain=sp.QQ,
                ).is_zero
                assert sp.Poly(
                    swapped_moment - moment[order][partner].as_expr(),
                    *VARIABLES,
                    domain=sp.QQ,
                ).is_zero
            else:
                assert sp.Poly(
                    swapped_direct - direct[order][root_index].as_expr(),
                    *VARIABLES,
                    domain=sp.QQ,
                ).is_zero
                assert sp.Poly(
                    swapped_moment - moment[order][root_index].as_expr(),
                    *VARIABLES,
                    domain=sp.QQ,
                ).is_zero

    return checks


def main() -> None:
    checks = audit_equations()
    representatives = audit_witness_orbits()
    print(f"PASS: {checks} exact moment/direct Hasse identities over QQ.")
    print("PASS: 5<->5 root-label and variable-swap symmetry.")
    print(f"PASS: 1,296 labelled assignments reduce to {representatives} orbits.")
    print("No Groebner exclusion or upstream p-adic theorem is claimed.")


if __name__ == "__main__":
    main()
