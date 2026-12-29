#!/usr/bin/env python3
"""Exact QQ Groebner exclusion of the sole six-root degree-20 profile.

The p=2,5,19 fibre census, p=17 centroid sieve, and p=3 centroid-fibre
refinement reduce the six-root case to the sorted profile (1,1,2,5,5,6). Put the simple centroid root at 0, scale the other simple
root to 1, and write the remaining roots u,v,w,z. The centroid condition
gives z=-(1+2u+5v+5w)/6.

For each of the four necessary CA conditions with Hasse orders 18,17,16,15,
choose one of the six roots as witness. For every assignment, the ideal of
the four exact Hasse-evaluation polynomials in QQ[u,v,w] has Groebner basis
{1}. The two roots of multiplicity 5 are interchangeable, so simultaneous
swapping of their witness labels identifies assignments in pairs; there are
776 orbit representatives instead of 1296.

The check uses exact rational polynomial arithmetic (SymPy F5B), not
floating-point approximations. It checks each witness assignment separately.
It does not formalize the upstream characteristic-zero-to-p-adic transfer
or the multiplicity-six input in Lean.
"""
from __future__ import annotations

import argparse
from itertools import product
from math import comb

import sympy as sp

X, u, v, w = sp.symbols("X u v w")
VARIABLES = (u, v, w)
PROFILE = (1, 1, 2, 5, 5, 6)
ORDERS = (18, 17, 16, 15)


def swap_equal_multiplicity_roots(assignment: tuple[int, ...]) -> tuple[int, ...]:
    """Swap root labels 3 and 4, whose multiplicities are both 5."""
    return tuple(4 if i == 3 else 3 if i == 4 else i for i in assignment)


def witness_orbit_representatives() -> list[tuple[int, ...]]:
    """Return canonical representatives under the 3<->4 symmetry."""
    representatives = {
        min(assignment, swap_equal_multiplicity_roots(assignment))
        for assignment in product(range(6), repeat=len(ORDERS))
    }
    result = sorted(representatives)
    assert len(result) == 776
    return result


def exact_hasse_evaluations() -> dict[int, list[sp.Expr]]:
    """Evaluate f^[k] at each root, after eliminating z by the centroid."""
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
        raise SystemExit("require 0 <= --shard < --shards")

    representatives = witness_orbit_representatives()
    selected = representatives[args.shard::args.shards]
    evaluations = exact_hasse_evaluations()

    for index, assignment in enumerate(selected, start=1):
        equations = [
            evaluations[order][root_index]
            for order, root_index in zip(ORDERS, assignment)
        ]
        basis = sp.groebner(
            equations,
            *VARIABLES,
            order="grlex",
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
        f"{len(selected)} exact QQ Groebner bases are {{1}}.",
        flush=True,
    )


if __name__ == "__main__":
    main()
