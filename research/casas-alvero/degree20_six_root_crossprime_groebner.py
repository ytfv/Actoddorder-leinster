#!/usr/bin/env python3
"""Exact QQ Gröbner checks for the cross-prime survivors in the six-root case.

The residue sieve in degree20_six_root_crossprime_witness_sieve.py intersects
the witness labels forced by the p=2,5,19,3,17 reductions.  For the remaining
multiplicity profile (1,1,2,5,5,6), only 24 assignments survive for derivative
orders 18,17,16,15.  This script checks each corresponding characteristic-zero
Hasse-evaluation ideal over QQ.

This is conditional on the upstream residue-profile sieve and its
characteristic-zero-to-p-adic transfer.  In particular, the profile reduction
currently uses the repository's provisional multiplicity-six input; this file
does not independently establish that input or solve degree 20.
"""
from __future__ import annotations

import argparse
from itertools import product

import sympy as sp

from degree20_six_root_crossprime_witness_sieve import (
    P3_A,
    P3_B,
    P17_A,
    P17_B,
    intersections,
)
from degree20_six_root_groebner_exclusion import (
    ORDERS,
    exact_hasse_evaluations,
    u,
    v,
    w,
)

LABEL_INDEX = {"C": 0, "A": 1, "B": 2, "D": 3, "E": 4, "F": 5}
INDEX_LABEL = {index: label for label, index in LABEL_INDEX.items()}

EXPECTED_MISSING = {
    ("p3=(2,18)", "p17=(3,17)"): [],
    ("p3=(2,18)", "p17=(17,2,1)"): [18],
    ("p3=(9,1,10)", "p17=(3,17)"): [10, 18],
    ("p3=(9,1,10)", "p17=(17,2,1)"): [10, 18],
}

EXPECTED_WITNESSES = {
    18: {"C"},
    17: {"B", "C"},
    16: {"A", "B", "C"},
    15: {"A", "B", "C", "F"},
}


def crossprime_survivors() -> dict[int, list[int]]:
    """Recompute the five-prime label intersections and return root indices."""
    configurations = [
        ("p3=(2,18)", P3_A, "p17=(3,17)", P17_A),
        ("p3=(2,18)", P3_A, "p17=(17,2,1)", P17_B),
        ("p3=(9,1,10)", P3_B, "p17=(3,17)", P17_A),
        ("p3=(9,1,10)", P3_B, "p17=(17,2,1)", P17_B),
    ]

    observed_missing: dict[tuple[str, str], list[int]] = {}
    valid_intersections = []
    for p3_name, p3_blocks, p17_name, p17_blocks in configurations:
        common = intersections(p3_blocks, p17_blocks)
        missing = [order for order in ORDERS if not common[order]]
        observed_missing[(p3_name, p17_name)] = missing
        if not missing:
            valid_intersections.append(common)

    assert observed_missing == EXPECTED_MISSING, observed_missing
    assert len(valid_intersections) == 1, len(valid_intersections)

    common = valid_intersections[0]
    observed = {order: set(common[order]) for order in ORDERS}
    assert observed == EXPECTED_WITNESSES, observed

    return {
        order: sorted(LABEL_INDEX[label] for label in observed[order])
        for order in ORDERS
    }


def witness_assignments() -> list[tuple[int, int, int, int]]:
    """Enumerate the exact labelled assignments left by all five primes."""
    choices = crossprime_survivors()
    assignments = list(product(*(choices[order] for order in ORDERS)))
    assert len(assignments) == 24, len(assignments)
    assert len(set(assignments)) == 24
    return assignments


def check_assignment(
    assignment: tuple[int, int, int, int],
    evaluations: dict[int, list[sp.Expr]],
) -> None:
    equations = [
        evaluations[order][root_index]
        for order, root_index in zip(ORDERS, assignment)
    ]
    basis = sp.groebner(
        equations,
        u,
        v,
        w,
        order="grevlex",
        domain=sp.QQ,
        method="f5b",
    )
    basis_expressions = [sp.expand(poly.as_expr()) for poly in basis.polys]
    assert basis_expressions == [sp.Integer(1)], (
        "nonempty six-root witness system: "
        f"assignment={tuple(INDEX_LABEL[i] for i in assignment)}, "
        f"basis={basis_expressions}"
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    args = parser.parse_args()
    if args.shards < 1 or not 0 <= args.shard < args.shards:
        raise SystemExit("require 0 <= --shard < --shards")

    assignments = witness_assignments()
    selected = assignments[args.shard :: args.shards]
    evaluations = exact_hasse_evaluations()

    print(
        f"five-prime witness sieve: {len(assignments)} assignments; "
        f"running shard {args.shard + 1}/{args.shards} "
        f"({len(selected)} systems)",
        flush=True,
    )

    for number, assignment in enumerate(selected, start=1):
        check_assignment(assignment, evaluations)
        labels = tuple(INDEX_LABEL[index] for index in assignment)
        print(
            f"PASS {number}/{len(selected)}: "
            f"(k=18,17,16,15) witnesses={labels}",
            flush=True,
        )

    print(
        f"PASS: shard {args.shard + 1}/{args.shards}; "
        f"{len(selected)} exact QQ Groebner bases are {{1}}.",
        flush=True,
    )


if __name__ == "__main__":
    main()
