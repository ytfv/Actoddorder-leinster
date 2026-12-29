#!/usr/bin/env python3
"""Exact QQ exclusion of the last degree-20 six-root profile after cross-prime pruning.

The cross-prime residue sieve forces the witness labels for Hasse orders
18, 17, 16, 15 into C, {B,C}, {A,B,C}, {A,B,C,F}, respectively.
This leaves 24 witness assignments rather than the 776 symmetry orbits in
the unpruned four-order check.  Each corresponding ideal in QQ[u,v,w] is
verified to be the unit ideal by exact SymPy Groebner computation.

This is conditional on the characteristic-zero-to-p-adic transfer and the
upstream degree-20 multiplicity/profile reductions.  It is not a proof of
the unrestricted Casas-Alvero conjecture.
"""
from __future__ import annotations

from itertools import product
from math import comb

import sympy as sp

from degree20_six_root_crossprime_witness_sieve import (
    P3_A,
    P3_B,
    P3_REJECTED,
    P17_A,
    P17_B,
    P17_REJECTED,
    intersections,
    missing_orders,
)

X, u, v, w = sp.symbols("X u v w")
VARIABLES = (u, v, w)
LABELS = ("C", "A", "B", "D", "E", "F")
PROFILE = (1, 1, 2, 5, 5, 6)
ORDERS = (18, 17, 16, 15)

# The common label intersections of the five residue models in the
# surviving p=3 / p=17 configuration.
EXPECTED_WITNESSES = {
    18: {"C"},
    17: {"B", "C"},
    16: {"A", "B", "C"},
    15: {"A", "B", "C", "F"},
}

EXPECTED_ALL_WITNESSES = {
    1: {"A", "B", "D", "E", "F"},
    2: {"B", "D", "E", "F"},
    3: {"A", "D", "E", "F"},
    4: {"D", "E", "F"},
    5: {"A", "B", "C", "F"},
    6: {"A", "B", "C", "D", "E", "F"},
    7: {"A", "B", "C", "D", "E", "F"},
    8: {"A", "B", "C", "D", "E", "F"},
    9: {"A", "B", "C", "D", "E", "F"},
    10: {"D", "E"},
    11: {"B", "D", "E", "F"},
    12: {"A", "B", "C", "D", "E", "F"},
    13: {"A", "B", "C", "D", "E", "F"},
    14: {"A", "B", "C", "D", "E", "F"},
    15: {"A", "B", "C", "F"},
    16: {"A", "B", "C"},
    17: {"B", "C"},
    18: {"C"},
    19: {"C"},
}

P5_SWAPPED = [(0, ["C", "A", "B", "F"]), (1, ["E"]), (4, ["D"])]


def check_cross_prime_pruning() -> dict[int, set[str]]:
    """Recompute and check the finite-field label restrictions."""
    # First exclude the extra centroid-linear patterns in the single-prime
    # p=3 and p=17 censuses before comparing the four remaining combinations.
    assert missing_orders(3, P3_REJECTED) == [11]
    assert missing_orders(17, P17_REJECTED) == [18]

    # The other three p=3 / p=17 combinations have an empty witness set:
    # (2,18) with (17,2,1) at order 18, and (9,1,10) at
    # orders 10 and 18 with either p=17 configuration.
    assert intersections(P3_A, P17_B)[18] == set()
    assert intersections(P3_B, P17_A)[10] == set()
    assert intersections(P3_B, P17_A)[18] == set()
    assert intersections(P3_B, P17_B)[10] == set()
    assert intersections(P3_B, P17_B)[18] == set()

    surviving = intersections(P3_A, P17_A)
    for order, expected in EXPECTED_ALL_WITNESSES.items():
        assert surviving[order] == expected, (
            f"unexpected cross-prime labels at Hasse order {order}: "
            f"{surviving[order]}"
        )
    for order, expected in EXPECTED_WITNESSES.items():
        assert surviving[order] == expected, (
            f"unexpected high-order labels at Hasse order {order}: "
            f"{surviving[order]}"
        )

    # The p=5 D/E swap must preserve the entire cross-prime table, not merely
    # the list of empty orders.
    for p3 in (P3_A, P3_B):
        for p17 in (P17_A, P17_B):
            assert intersections(p3, p17, P5_SWAPPED) == intersections(p3, p17)
    return surviving


def normalized_hasse_evaluations() -> dict[int, list[sp.Expr]]:
    """Compute f^[k] at each labelled root in the centroid normalization."""
    # C is the centroid root and A is the other simple root.  Set C=0,
    # A=1.  The centroid equation then determines F=z:
    # 1 + 2u + 5v + 5w + 6z = 0.
    z = sp.cancel(-(1 + 2 * u + 5 * v + 5 * w) / 6)
    roots = [sp.Integer(0), sp.Integer(1), u, v, w, z]
    assert sp.cancel(sum(m * r for m, r in zip(PROFILE, roots))) == 0

    polynomial = sp.Poly(
        sp.prod((X - r) ** m for r, m in zip(roots, PROFILE)),
        X,
        domain="EX",
    )
    result: dict[int, list[sp.Expr]] = {}

    for order in ORDERS:
        # Hasse derivative: (sum c_j X^j)^[k]
        #   = sum_{j>=k} binom(j,k)c_j X^(j-k).
        derivative = sp.expand(
            sum(
                coefficient * comb(power[0], order) * X ** (power[0] - order)
                for power, coefficient in polynomial.terms()
                if power[0] >= order
            )
        )
        evaluations: list[sp.Expr] = []
        for root in roots:
            value = sp.cancel(derivative.subs(X, root))
            rational_poly = sp.Poly(value, *VARIABLES, domain=sp.QQ)
            denominator, integer_poly = rational_poly.clear_denoms(convert=True)
            content, primitive_poly = integer_poly.primitive()
            assert denominator > 0 and content != 0 and not primitive_poly.is_zero
            evaluations.append(sp.expand(primitive_poly.as_expr()))
        result[order] = evaluations

    return result


def main() -> None:
    common = check_cross_prime_pruning()
    label_index = {label: i for i, label in enumerate(LABELS)}
    allowed = [
        [label_index[label] for label in sorted(common[order], key=LABELS.index)]
        for order in ORDERS
    ]
    assignments = list(product(*allowed))
    assert len(assignments) == 24, assignments

    evaluations = normalized_hasse_evaluations()
    for index, assignment in enumerate(assignments, start=1):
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
            f"nonempty witness system: assignment={assignment}, "
            f"labels={tuple(LABELS[i] for i in assignment)}, "
            f"basis={basis_expressions}"
        )
        if index % 4 == 0 or index == len(assignments):
            print(
                f"{index}/{len(assignments)} exact QQ witness systems "
                "have Groebner basis {1}",
                flush=True,
            )

    print("Cross-prime witness sets:")
    for order in ORDERS:
        print(f"  Hasse order {order}: {''.join(sorted(common[order]))}")
    print(
        "PASS: all 24 cross-prime-compatible exact QQ witness systems "
        "have unit Groebner basis."
    )


if __name__ == "__main__":
    main()
