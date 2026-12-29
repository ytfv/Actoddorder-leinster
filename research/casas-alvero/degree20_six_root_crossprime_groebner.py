#!/usr/bin/env python3
"""Cross-prime constrained exact Groebner exclusion of the final degree-20 six-root profile.

The five-prime witness-label sieve restricts the witnesses at Hasse orders
18,17,16,15 to C; {B,C}; {A,B,C}; {A,B,C,F}, respectively. This leaves
only 24 systems, each of which has unit ideal in QQ[u,v,w].

This is a compact, independent constrained check alongside the broader
776-system unrestricted witness-assignment certificate. It still depends
on the characteristic-zero-to-p-adic transfer and the upstream profile
and residue-partition arguments.
"""
from __future__ import annotations

from itertools import product
import argparse
from math import comb

import sympy as sp

from degree20_six_root_crossprime_witness_sieve import (
    P3_A,
    P17_A,
    intersections,
)

X, u, v, w = sp.symbols("X u v w")
VARIABLES = (u, v, w)
PROFILE = (1, 1, 2, 5, 5, 6)
ORDERS = (18, 17, 16, 15)
LABELS = ("C", "A", "B", "D", "E", "F")
LABEL_INDEX = {label: index for index, label in enumerate(LABELS)}
EXPECTED_LABELS = {
    18: {"C"},
    17: {"B", "C"},
    16: {"A", "B", "C"},
    15: {"A", "B", "C", "F"},
}

P5_SWAPPED = [
    (0, ["C", "A", "B", "F"]),
    (1, ["E"]),
    (4, ["D"]),
]


def forced_witness_labels() -> dict[int, set[str]]:
    """Read the surviving five-prime label intersections and check the swap."""
    ordinary = intersections(P3_A, P17_A)
    swapped = intersections(P3_A, P17_A, P5_SWAPPED)
    result = {order: set(ordinary[order]) for order in ORDERS}
    swapped_result = {order: set(swapped[order]) for order in ORDERS}
    assert result == EXPECTED_LABELS, (result, EXPECTED_LABELS)
    assert swapped_result == EXPECTED_LABELS, (swapped_result, EXPECTED_LABELS)
    return result


def exact_hasse_evaluations() -> dict[int, list[sp.Expr]]:
    """Evaluate f^[k] at the six roots in the centred three-variable chart."""
    m0, m1, m2, m3, m4, m5 = PROFILE
    z = sp.cancel(-(m1 + m2 * u + m3 * v + m4 * w) / m5)
    roots = [sp.Integer(0), sp.Integer(1), u, v, w, z]
    assert sp.cancel(sum(m * a for m, a in zip(PROFILE, roots))) == 0

    polynomial = sp.Poly(
        sp.prod((X - a) ** m for a, m in zip(roots, PROFILE)),
        X,
        domain="EX",
    )
    result: dict[int, list[sp.Expr]] = {}

    for order in ORDERS:
        derivative = sp.expand(
            sum(
                coefficient * comb(power[0], order) * X ** (power[0] - order)
                for power, coefficient in polynomial.terms()
                if power[0] >= order
            )
        )
        evaluations = []
        for root in roots:
            value = sp.cancel(derivative.subs(X, root))
            rational_poly = sp.Poly(value, *VARIABLES, domain=sp.QQ)
            denominator, integer_poly = rational_poly.clear_denoms(convert=True)
            content, primitive_poly = integer_poly.primitive()
            assert denominator > 0 and content != 0 and not primitive_poly.is_zero
            evaluations.append(primitive_poly.as_expr())
        result[order] = evaluations

    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    args = parser.parse_args()
    if args.shards < 1 or not 0 <= args.shard < args.shards:
        parser.error("--shards must be positive and --shard must be in range")
    label_sets = forced_witness_labels()
    allowed = {
        order: sorted(LABEL_INDEX[label] for label in label_sets[order])
        for order in ORDERS
    }
    all_assignments = list(product(*(allowed[order] for order in ORDERS)))
    assert len(all_assignments) == 24
    assignments = [
        assignment for index, assignment in enumerate(all_assignments)
        if index % args.shards == args.shard
    ]
    assert assignments
    print(
        f"Shard {args.shard + 1}/{args.shards}: "
        f"{len(assignments)} of {len(all_assignments)} systems",
        flush=True,
    )

    evaluations = exact_hasse_evaluations()
    for checked, assignment in enumerate(assignments, start=1):
        equations = [
            evaluations[order][root_index]
            for order, root_index in zip(ORDERS, assignment)
        ]
        basis = sp.groebner(
            equations,
            *VARIABLES,
            order="grevlex",
            domain=sp.QQ,
            method="f5b",
        )
        basis_expressions = [sp.expand(poly.as_expr()) for poly in basis.polys]
        assert basis_expressions == [sp.Integer(1)], (
            f"nonempty constrained witness system: "
            f"assignment={assignment}, basis={basis_expressions}"
        )
        if checked % 4 == 0 or checked == len(assignments):
            print(
                f"shard {args.shard + 1}/{args.shards}: "
                f"{checked}/{len(assignments)} constrained systems have unit ideal",
                flush=True,
            )

    print(
        f"PASS: shard {args.shard + 1}/{args.shards} "
        f"checked {len(assignments)} exact QQ Groebner systems; all are {{1}}."
    )
    print("Witness sets used: 18:C; 17:BC; 16:ABC; 15:ABCF.")
    print("This excludes the six-root profile subject to the stated upstream inputs.")


if __name__ == "__main__":
    main()
