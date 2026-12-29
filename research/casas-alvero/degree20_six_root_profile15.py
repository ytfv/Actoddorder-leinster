#!/usr/bin/env python3
"""Exact finite-field pilot for one degree-20 six-root multiplicity profile.

We study the multiplicity profile (15,1,1,1,1,1). After translating the
order-19 Hasse witness (the weighted centroid) to zero and scaling a
minimum-valuation nonzero root to one, there are three ordered multiplicity
configurations, according as the centroid has multiplicity 15 or 1 and the
normalizing root has multiplicity 1 or 15.

For each configuration we screen raw witness assignments for orders
18,17,16,15 in which at least three distinct non-centroid roots occur.
The remaining assignments are deliberately NOT claimed to be excluded.
"""
from __future__ import annotations

import argparse
import json
from itertools import product
from typing import Iterable

import sympy as sp

X, Y, Z = sp.symbols("x y z")

CONFIGURATIONS = (
    (1, 1, 1, 1, 1, 15),
    (1, 15, 1, 1, 1, 1),
    (15, 1, 1, 1, 1, 1),
)

PRIMES = {
    (1, 1, 1, 1, 1, 15): (23, 17),
    (1, 15, 1, 1, 1, 1): (17, 23),
    (15, 1, 1, 1, 1, 1): (17, 19),
}


def witness_assignments() -> tuple[tuple[int, int, int, int], ...]:
    """Raw (j18,j17,j16,j15) assignments using >=3 distinct nonzero roots."""
    return tuple(
        w for w in product(range(6), repeat=4)
        if len(set(w) - {0}) >= 3
    )


def _root_polynomials(
    multiplicities: tuple[int, ...], prime: int
) -> list[sp.Poly]:
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("expected six positive multiplicities summing to 20")
    if min(multiplicities) <= 0 or prime <= max(multiplicities):
        raise ValueError("the prime must exceed every positive multiplicity")

    _, m1, m2, m3, m4, m5 = multiplicities
    inv_m5 = pow(m5, -1, prime)
    w = -(m1 + m2 * X + m3 * Y + m4 * Z) * inv_m5

    return [
        sp.Poly(0, X, Y, Z, modulus=prime),
        sp.Poly(1, X, Y, Z, modulus=prime),
        sp.Poly(X, X, Y, Z, modulus=prime),
        sp.Poly(Y, X, Y, Z, modulus=prime),
        sp.Poly(Z, X, Y, Z, modulus=prime),
        sp.Poly(w, X, Y, Z, modulus=prime),
    ]


def _elementary_at_root(
    multiplicities: tuple[int, ...],
    roots: list[sp.Poly],
    root_index: int,
    degree: int,
) -> sp.Poly:
    prime = int(roots[0].get_modulus())
    zero = sp.Poly(0, X, Y, Z, modulus=prime)
    one = sp.Poly(1, X, Y, Z, modulus=prime)
    elementary = [one] + [zero] * degree

    for other in range(6):
        if other == root_index:
            continue
        difference = roots[root_index] - roots[other]
        for _ in range(multiplicities[other]):
            for k in range(degree, 0, -1):
                elementary[k] = elementary[k] + difference * elementary[k - 1]
    return elementary[degree]


def _configuration_equations(
    multiplicities: tuple[int, ...], prime: int
) -> dict[tuple[int, int], sp.Poly]:
    roots = _root_polynomials(multiplicities, prime)
    return {
        (j, s): _elementary_at_root(multiplicities, roots, j, s)
        for s in (2, 3, 4, 5)
        for j in range(6)
    }


def _unit_ideal(equations: Iterable[sp.Poly], prime: int) -> bool:
    basis = sp.groebner(
        [equation.as_expr() for equation in equations],
        X, Y, Z,
        modulus=prime,
        order="grevlex",
    )
    return any(poly.as_expr() == 1 for poly in basis.polys)


def screen_configuration(
    multiplicities: tuple[int, ...],
    primes: tuple[int, ...],
) -> tuple[dict[int, int], dict[tuple[int, ...], int], list[tuple[int, ...]]]:
    """Screen all 720 selected witness assignments by exact Groebner bases."""
    assignments = witness_assignments()
    if len(assignments) != 720:
        raise AssertionError("the selected witness slice should have 720 cases")

    remaining = list(assignments)
    certificates: dict[tuple[int, ...], int] = {}
    counts: dict[int, int] = {}

    for prime in primes:
        equations = _configuration_equations(multiplicities, prime)
        survivors = []
        for witnesses in remaining:
            conditions = (
                equations[(witnesses[0], 2)],  # Hasse order 18
                equations[(witnesses[1], 3)],  # Hasse order 17
                equations[(witnesses[2], 4)],  # Hasse order 16
                equations[(witnesses[3], 5)],  # Hasse order 15
            )
            if _unit_ideal(conditions, prime):
                certificates[witnesses] = prime
            else:
                survivors.append(witnesses)
        counts[prime] = len(remaining) - len(survivors)
        remaining = survivors
        if not remaining:
            break

    return counts, certificates, remaining


def run_pilot():
    results = {}
    for multiplicities in CONFIGURATIONS:
        counts, certificates, survivors = screen_configuration(
            multiplicities, PRIMES[multiplicities]
        )
        results[multiplicities] = {
            "counts": counts,
            "certificates": certificates,
            "survivors": survivors,
        }
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", help="write per-assignment prime certificates")
    args = parser.parse_args()

    results = run_pilot()
    total = 0
    for multiplicities, result in results.items():
        count = len(result["certificates"])
        total += count
        print(
            f"{multiplicities}: excluded={result['counts']}, "
            f"certificates={count}, survivors={len(result['survivors'])}"
        )
    print(f"total selected witness systems: {total}/2160")

    if total != 2160 or any(r["survivors"] for r in results.values()):
        raise SystemExit("six-root pilot is incomplete")

    if args.json:
        rows = []
        for multiplicities, result in results.items():
            for witnesses, prime in sorted(result["certificates"].items()):
                rows.append({
                    "multiplicities_at_roots_0_1_x_y_z_w": list(multiplicities),
                    "witnesses_for_orders_18_17_16_15": list(witnesses),
                    "prime": prime,
                })
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(rows, handle, indent=2)
            handle.write("\n")
        print(f"wrote {args.json}")


if __name__ == "__main__":
    main()
