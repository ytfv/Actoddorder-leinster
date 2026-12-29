#!/usr/bin/env python3
"""Exact QQ Groebner scan using weighted-moment Hasse equations.

For the degree-20 six-root profile (1,1,2,5,5,6), the order-18,17,16,15
Hasse evaluations are replaced by their nonzero scalar multiples obtained
from weighted moments and Newton identities. The identities are audited
independently in degree20_six_root_moment_audit.py.

This is an exact algebraic computation, not a proof of upstream residue-
fibre or multiplicity-bound hypotheses.
"""
from __future__ import annotations

import argparse
from itertools import product

import sympy as sp

u, v, w = sp.symbols("u v w")
VARIABLES = (u, v, w)
PROFILE = (1, 1, 2, 5, 5, 6)
ORDERS = (18, 17, 16, 15)


def swap_equal_multiplicity_roots(assignment: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(4 if i == 3 else 3 if i == 4 else i for i in assignment)


def witness_orbit_representatives() -> list[tuple[int, ...]]:
    return sorted({
        min(assignment, swap_equal_multiplicity_roots(assignment))
        for assignment in product(range(6), repeat=len(ORDERS))
    })


def moment_equations() -> dict[int, list[sp.Expr]]:
    z = -(1 + 2*u + 5*v + 5*w) / 6
    roots = (sp.Integer(0), sp.Integer(1), u, v, w, z)
    moments = [
        sp.expand(sum(m*a**r for m, a in zip(PROFILE, roots)))
        for r in range(6)
    ]
    assert sp.expand(moments[0] - 20) == 0
    assert sp.expand(moments[1]) == 0
    mu2, mu3, mu4, mu5 = moments[2:6]

    formulas = {
        18: lambda t: 380*t**2 - mu2,
        17: lambda t: 3420*t**3 - 27*mu2*t - mu3,
        16: lambda t: 3*mu2**2 - 1836*mu2*t**2 - 136*mu3*t - 6*mu4 + 116280*t**4,
        15: lambda t: 60*mu2**2*t + 5*mu2*mu3 - 12240*mu2*t**3
                      - 1360*mu3*t**2 - 120*mu4*t - 6*mu5 + 465120*t**5,
    }
    return {
        order: [
            sp.Poly(sp.expand(formula(root)), *VARIABLES, domain=sp.QQ).as_expr()
            for root in roots
        ]
        for order, formula in formulas.items()
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shard", type=int, default=0)
    parser.add_argument("--shards", type=int, default=1)
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="optional number of systems to test in this shard",
    )
    args = parser.parse_args()
    if args.shards < 1 or not 0 <= args.shard < args.shards:
        raise SystemExit("require 0 <= --shard < --shards")

    representatives = witness_orbit_representatives()
    assert len(representatives) == 776
    selected = representatives[args.shard::args.shards]
    if args.limit is not None:
        selected = selected[:args.limit]
    equations = moment_equations()

    for index, assignment in enumerate(selected, start=1):
        generators = [
            equations[order][root]
            for order, root in zip(ORDERS, assignment)
        ]
        basis = sp.groebner(
            generators,
            *VARIABLES,
            order="grevlex",
            domain=sp.QQ,
            method="f5b",
        )
        basis_expressions = [sp.expand(poly.as_expr()) for poly in basis.polys]
        assert basis_expressions == [sp.Integer(1)], (
            f"nonempty witness system: assignment={assignment}, "
            f"basis={basis_expressions}"
        )
        if index % 10 == 0 or index == len(selected):
            print(
                f"shard {args.shard + 1}/{args.shards}: "
                f"{index}/{len(selected)} unit-ideal systems checked",
                flush=True,
            )

    print(
        f"PASS: shard {args.shard + 1}/{args.shards}; "
        f"{len(selected)} exact QQ moment-ideal bases are {{1}}.",
        flush=True,
    )


if __name__ == "__main__":
    main()
