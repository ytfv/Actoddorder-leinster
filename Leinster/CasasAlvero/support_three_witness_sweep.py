#!/usr/bin/env python3
"""Exact finite-field Groebner sweep for the degree-20 support-size-three CA case.

Requires SymPy 1.14.0. This is a research computation, not a Lean proof.
For S={m1<m2<m3} subset {2,...,19}, the active Hasse orders are
20-m1, 20-m2, 20-m3. Each is assigned a distinct nonzero witness root.
The triangular recurrence is Marashdeh, Theorem 4.1.

See SupportThreeWitnessSweep.md for the p-adic descent argument and scope.
"""
from __future__ import annotations

import argparse
import csv
import itertools
from collections import Counter
from pathlib import Path

import sympy as sp

DEGREE = 20
PRIMES = (5, 2, 3, 11, 13)
U, V = sp.symbols("u v")
PERMUTATIONS = tuple(itertools.permutations((1, 2, 3)))


def scenario_polynomials(support: tuple[int, int, int],
                         sigma: tuple[int, int, int]) -> list[sp.Expr]:
    """Construct the three root equations in Z[u,v] for one assignment."""
    theta = {1: sp.Integer(1), 2: U, 3: V}
    coeffs: dict[int, sp.Expr] = {0: sp.Integer(1)}

    for m_k, witness_label in zip(support, sigma):
        root = theta[witness_label]
        coeffs[m_k] = sp.expand(
            -sum(
                sp.binomial(DEGREE - m_i, m_k - m_i)
                * a_i
                * root ** (m_k - m_i)
                for m_i, a_i in coeffs.items()
            )
        )

    return [
        sp.expand(
            sum(a_i * root ** (DEGREE - m_i) for m_i, a_i in coeffs.items())
        )
        for root in (sp.Integer(1), U, V)
    ]


def unit_ideal(equations: list[sp.Expr], prime: int, method: str) -> bool:
    """Return whether the equations generate (1) in F_prime[u,v]."""
    basis = sp.groebner(
        equations, U, V, order="grevlex", domain=sp.GF(prime), method=method
    )
    return len(basis.polys) == 1 and basis.polys[0].as_expr() == 1


def support_excluded(support: tuple[int, int, int],
                     prime: int, method: str) -> bool:
    """Check all six bijections for a fixed support and prime."""
    return all(
        unit_ideal(scenario_polynomials(support, sigma), prime, method)
        for sigma in PERMUTATIONS
    )


def find_prime(support: tuple[int, int, int], method: str) -> int | None:
    """Return the first tested prime that excludes all six assignments."""
    for prime in PRIMES:
        if support_excluded(support, prime, method):
            return prime
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--method", choices=("f5b", "buchberger", "both"), default="both",
        help="SymPy Groebner algorithm(s) used for each finite-field check",
    )
    parser.add_argument(
        "--csv", type=Path, default=Path("support_three_witness_prime_table.csv"),
        help="write the first successful prime for each support to this path",
    )
    args = parser.parse_args()

    methods = ("f5b", "buchberger") if args.method == "both" else (args.method,)
    supports = list(itertools.combinations(range(2, DEGREE), 3))
    selected: dict[tuple[int, int, int], int] = {}

    for method in methods:
        table: dict[tuple[int, int, int], int] = {}
        unresolved: list[tuple[int, int, int]] = []
        for support in supports:
            prime = find_prime(support, method)
            if prime is None:
                unresolved.append(support)
            else:
                table[support] = prime

        if unresolved:
            print(f"FAIL [{method}]: {len(unresolved)} supports unresolved")
            print("First unresolved supports:", unresolved[:20])
            return 1

        counts = Counter(table.values())
        print(f"PASS [{method}]: all {len(supports)} supports excluded")
        print("  first-prime counts:", ", ".join(
            f"{prime}:{counts[prime]}" for prime in PRIMES
        ))
        if not selected:
            selected = table
        elif table != selected:
            print("FAIL: the two algorithms selected different prime tables")
            return 2

    args.csv.parent.mkdir(parents=True, exist_ok=True)
    with args.csv.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(("m1", "m2", "m3", "prime"))
        for support in supports:
            writer.writerow((*support, selected[support]))

    print(f"Wrote {len(selected)} support entries to {args.csv}")
    print("Unit-ideal systems checked per method:", len(supports) * len(PERMUTATIONS))
    print("No explicit Bezout identities are emitted by this script.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
