#!/usr/bin/env python3
"""Exact degree-20 exclusion audit for the six-root profile (6,6,2,2,2,2).

The order-19 Hasse derivative puts the weighted centroid at a root. A root
of minimum 19-adic valuation among the other five roots is then scaled to 1.
There are four multiplicity charts. For each chart, this script enumerates
all witness assignments for Hasse orders 18,17,16,15 modulo permutations of
roots with equal multiplicity, and computes exact Groebner bases over F_19.

This profile-specific argument does not assume a global maximum-root-
multiplicity theorem. The finite-field scan is computer-assisted and is not
a Lean formalisation of the whole characteristic-zero descent.
"""
from __future__ import annotations

import argparse
import csv
from itertools import permutations, product
from pathlib import Path

import sympy as sp

DEGREE = 20
PRIME = 19
ORDERS = (18, 17, 16, 15)
RAW_ASSIGNMENTS = tuple(product(range(6), repeat=4))

# Root order is (centroid, valuation-minimal root, x, y, z, w).
# Every chart has m_5=2, so centroid elimination only divides by a 19-adic
# unit. The four charts exhaust the multiplicity of the centroid and of the
# valuation-minimal non-centroid root.
CHARTS = (
    (6, 6, 2, 2, 2, 2),
    (6, 2, 6, 2, 2, 2),
    (2, 6, 6, 2, 2, 2),
    (2, 2, 6, 6, 2, 2),
)
EXPECTED_ORBIT_COUNTS = (151, 371, 371, 456)
VARIABLES = sp.symbols("x y z")


def stabilizer_actions(
    multiplicities: tuple[int, int, int, int, int, int],
) -> tuple[tuple[int, ...], ...]:
    """Permutations of free root labels 2,...,5 preserving multiplicity."""
    actions = []
    for permutation in permutations(range(2, 6)):
        if all(
            multiplicities[index] == multiplicities[permutation[index - 2]]
            for index in range(2, 6)
        ):
            actions.append((0, 1, *permutation))
    return tuple(actions)


def canonical_assignments(
    multiplicities: tuple[int, int, int, int, int, int],
) -> tuple[tuple[int, int, int, int], ...]:
    """Represent all 6^4 witness tuples modulo the chart stabilizer."""
    actions = stabilizer_actions(multiplicities)
    representatives = {
        min(tuple(action[label] for label in assignment)
            for action in actions)
        for assignment in RAW_ASSIGNMENTS
    }
    return tuple(sorted(representatives))


def root_positions(
    multiplicities: tuple[int, int, int, int, int, int],
    prime: int = PRIME,
    variables=VARIABLES,
) -> list[sp.Poly]:
    """Coordinates (0,1,x,y,z,w), with w eliminated by the centroid."""
    if len(multiplicities) != 6 or sum(multiplicities) != DEGREE:
        raise ValueError("expected six positive multiplicities summing to 20")
    if prime <= max(multiplicities):
        raise ValueError("prime must exceed every root multiplicity")
    x, y, z = variables
    _, m1, m2, m3, m4, m5 = multiplicities
    inverse = pow(m5, -1, prime)
    w = sp.Poly(
        -(m1 + m2 * x + m3 * y + m4 * z) * inverse,
        *variables,
        modulus=prime,
    )
    return [
        sp.Poly(0, *variables, modulus=prime),
        sp.Poly(1, *variables, modulus=prime),
        sp.Poly(x, *variables, modulus=prime),
        sp.Poly(y, *variables, modulus=prime),
        sp.Poly(z, *variables, modulus=prime),
        w,
    ]


def hasse_witness_equation(
    multiplicities: tuple[int, int, int, int, int, int],
    witness_root: int,
    derivative_order: int,
    prime: int = PRIME,
    variables=VARIABLES,
) -> sp.Poly:
    """Compute H^[k]f(alpha_j)=e_(20-k)(Delta_j) over F_p[x,y,z]."""
    if not 0 <= witness_root < 6:
        raise ValueError("witness root must lie in range(6)")
    if derivative_order not in ORDERS:
        raise ValueError(f"derivative order must be one of {ORDERS}")
    if derivative_order < multiplicities[witness_root]:
        raise ValueError("Hasse order must be at least the witness-root multiplicity")

    target = DEGREE - derivative_order
    roots = root_positions(multiplicities, prime, variables)
    generators = roots[0].gens
    zero = sp.Poly(0, *generators, modulus=prime)
    elementary = [sp.Poly(1, *generators, modulus=prime)] + [
        zero for _ in range(target)
    ]

    for other_root in range(6):
        if other_root == witness_root:
            continue
        difference = roots[witness_root] - roots[other_root]
        for _ in range(multiplicities[other_root]):
            # Descending update is the elementary-symmetric recurrence.
            for degree in range(target, 0, -1):
                elementary[degree] += difference * elementary[degree - 1]
    return elementary[target]


def equations_for_assignment(
    multiplicities: tuple[int, int, int, int, int, int],
    witnesses: tuple[int, int, int, int],
    prime: int = PRIME,
    variables=VARIABLES,
) -> tuple[sp.Poly, ...]:
    """Necessary Hasse equations, ordered 18,17,16,15."""
    if len(witnesses) != 4:
        raise ValueError("four witness labels are required")
    return tuple(
        hasse_witness_equation(
            multiplicities, witness, order, prime, variables
        )
        for order, witness in zip(ORDERS, witnesses)
    )


def direct_taylor_coefficient(
    multiplicities: tuple[int, int, int, int, int, int],
    witness_root: int,
    derivative_order: int,
    prime: int = PRIME,
    variables=VARIABLES,
) -> sp.Poly:
    """Build [T^k]f(alpha_j+T) directly by truncated polynomial products."""
    roots = root_positions(multiplicities, prime, variables)
    target = derivative_order - multiplicities[witness_root]
    generators = roots[0].gens
    zero = sp.Poly(0, *generators, modulus=prime)
    one = sp.Poly(1, *generators, modulus=prime)
    coefficients = [one] + [zero for _ in range(target)]

    for other_root in range(6):
        if other_root == witness_root:
            continue
        difference = roots[witness_root] - roots[other_root]
        factor = [
            sp.Poly(
                sp.binomial(multiplicities[other_root], power)
                * difference.as_expr() ** (multiplicities[other_root] - power),
                *generators,
                modulus=prime,
            )
            for power in range(min(multiplicities[other_root], target) + 1)
        ]
        updated = [zero for _ in range(target + 1)]
        for left_power, left_coefficient in enumerate(coefficients):
            for right_power, right_coefficient in enumerate(factor):
                if left_power + right_power <= target:
                    updated[left_power + right_power] += (
                        left_coefficient * right_coefficient
                    )
        coefficients = updated
    return coefficients[target]


def is_unit_ideal(
    equations: tuple[sp.Poly, ...],
    prime: int,
    method: str,
) -> tuple[bool, int]:
    """Return whether a finite-field Groebner basis is exactly {1}."""
    basis = sp.groebner(
        [equation.as_expr() for equation in equations],
        *VARIABLES,
        order="grevlex",
        modulus=prime,
        method=method,
    )
    is_unit = (
        len(basis.polys) == 1
        and basis.polys[0].as_expr() == 1
    )
    return is_unit, len(basis.polys)


def run_audit(
    prime: int = PRIME,
    method: str = "f5b",
    csv_path: Path | None = None,
) -> list[dict[str, object]]:
    """Check every chart and every witness orbit with an exact Groebner basis."""
    rows: list[dict[str, object]] = []
    total = 0

    for chart_number, multiplicities in enumerate(CHARTS, start=1):
        assignments = canonical_assignments(multiplicities)
        expected = EXPECTED_ORBIT_COUNTS[chart_number - 1]
        if len(assignments) != expected:
            raise AssertionError(
                f"chart {chart_number}: expected {expected} orbit reps, "
                f"obtained {len(assignments)}"
            )

        unit_count = 0
        failures = []
        for position, witnesses in enumerate(assignments, start=1):
            equations = equations_for_assignment(
                multiplicities, witnesses, prime
            )
            unit, basis_size = is_unit_ideal(equations, prime, method)
            total += 1
            unit_count += int(unit)
            rows.append(
                {
                    "method": method,
                    "prime": prime,
                    "chart": chart_number,
                    "multiplicities": multiplicities,
                    "witnesses": witnesses,
                    "unit": unit,
                    "basis_size": basis_size,
                }
            )
            if not unit:
                failures.append((witnesses, basis_size))
            if position % 100 == 0:
                print(
                    f"{method} p={prime} chart {chart_number}: "
                    f"{position}/{len(assignments)} checked; "
                    f"unit={unit_count}",
                    flush=True,
                )

        if unit_count != expected or failures:
            raise AssertionError(
                f"chart {chart_number} not excluded: unit={unit_count}/"
                f"{expected}; first failures={failures[:10]}"
            )
        print(
            f"{method} p={prime} chart {chart_number}: "
            f"{unit_count}/{expected} unit ideals",
            flush=True,
        )

    if total != sum(EXPECTED_ORBIT_COUNTS):
        raise AssertionError(f"expected 1349 systems, checked {total}")

    if csv_path is not None:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        with csv_path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(
                ("method", "prime", "chart", "m0", "m1", "m2",
                 "m3", "m4", "m5", "w18", "w17", "w16", "w15",
                 "unit_ideal", "groebner_basis_size")
            )
            for row in rows:
                writer.writerow(
                    (row["method"], row["prime"], row["chart"],
                     *row["multiplicities"], *row["witnesses"],
                     int(row["unit"]), row["basis_size"])
                )

    print(
        f"PASS [{method}]: all {total} chart/witness systems have unit "
        f"Groebner basis over F_{prime}."
    )
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=PRIME)
    parser.add_argument(
        "--method", choices=("f5b", "buchberger", "both"), default="both"
    )
    parser.add_argument(
        "--csv", type=Path, default=None,
        help="optional CSV audit table (both methods when --method both)",
    )
    args = parser.parse_args()

    methods = ("f5b", "buchberger") if args.method == "both" else (args.method,)
    combined_rows: list[dict[str, object]] = []
    for method in methods:
        output_path = args.csv
        if output_path is not None and len(methods) > 1:
            output_path = output_path.with_name(
                f"{output_path.stem}-{method}{output_path.suffix}"
            )
        rows = run_audit(args.prime, method, output_path)
        combined_rows.extend(rows)

    if len(methods) == 2:
        first = [row["unit"] for row in combined_rows[:sum(EXPECTED_ORBIT_COUNTS)]]
        second = [row["unit"] for row in combined_rows[sum(EXPECTED_ORBIT_COUNTS):]]
        if first != second:
            raise AssertionError("the two Groebner methods disagreed")
        print("PASS: f5b and buchberger agree on all 1349 systems.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
