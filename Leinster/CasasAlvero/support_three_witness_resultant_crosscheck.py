#!/usr/bin/env python3
"""Independent resultant cross-check for the degree-20 support-three sweep.

This reconstructs each finite-field witness system directly over GF(p), then
excludes common affine zeros using univariate pairwise elimination polynomials.
It deliberately does not call SymPy's Groebner-basis implementation.

For three bivariate equations F_0,F_1,F_2, a common zero (u0,v0) forces
each pairwise resultant in the eliminated variable to vanish. If both
equations are independent of that variable, their univariate gcd is used
instead: the conventional degree-zero resultant 1 is not a valid common-root
detector in this degenerate case. Therefore, if the gcd of the resulting
nonzero elimination polynomials is a unit, the three equations have no
common zero over the algebraic closure. The same test is attempted with u
and v interchanged if needed.

This is a sufficient obstruction, not a general ideal-membership algorithm.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import math
from pathlib import Path

import sympy as sp

DEGREE = 20
U, V = sp.symbols("u v")
ASSIGNMENTS = tuple(itertools.permutations((1, 2, 3)))
PAIRS = ((0, 1), (0, 2), (1, 2))


def witness_equations(
    support: tuple[int, int, int],
    assignment: tuple[int, int, int],
    prime: int,
) -> tuple[sp.Poly, sp.Poly, sp.Poly]:
    """Reconstruct the three root equations directly in GF(p)[u,v]."""
    domain = sp.GF(prime)
    zero = sp.Poly(0, U, V, domain=domain)
    one = sp.Poly(1, U, V, domain=domain)
    theta = {
        1: one,
        2: sp.Poly(U, U, V, domain=domain),
        3: sp.Poly(V, U, V, domain=domain),
    }
    coefficients: dict[int, sp.Poly] = {0: one}

    # The coefficient of T^(20-m_k) in f(theta+T) is zero.
    # Solve this equation for a_{m_k}, in increasing m_k order.
    for m_k, witness_label in zip(support, assignment):
        root = theta[witness_label]
        contribution = zero
        for m_i, coefficient in coefficients.items():
            binomial = math.comb(DEGREE - m_i, m_k - m_i) % prime
            contribution += coefficient * (root ** (m_k - m_i)) * binomial
        coefficients[m_k] = -contribution

    equations = []
    for root in (theta[1], theta[2], theta[3]):
        value = zero
        for m_i, coefficient in coefficients.items():
            value += coefficient * (root ** (DEGREE - m_i))
        equations.append(value)
    return tuple(equations)  # type: ignore[return-value]


def projection_gcd(
    equations: tuple[sp.Poly, sp.Poly, sp.Poly],
    eliminate: sp.Symbol,
    remain: sp.Symbol,
) -> sp.Poly | None:
    """Return the gcd of pairwise elimination polynomials, or None if all zero."""
    eliminants: list[sp.Poly] = []
    for i, j in PAIRS:
        left = sp.Poly(equations[i].as_expr(), eliminate, remain,
                       domain=equations[i].domain)
        right = sp.Poly(equations[j].as_expr(), eliminate, remain,
                        domain=equations[i].domain)

        # If both equations have degree zero in the eliminated variable,
        # SymPy's conventional resultant is 1. That is not a common-root
        # detector: both coefficient polynomials can still vanish at the same
        # value of the remaining variable. Their univariate gcd is the right
        # elimination polynomial in this case.
        left_constant = left.is_zero or left.degree(eliminate) == 0
        right_constant = right.is_zero or right.degree(eliminate) == 0
        if left_constant and right_constant:
            left_univariate = sp.Poly(
                equations[i].as_expr(), remain, domain=equations[i].domain
            )
            right_univariate = sp.Poly(
                equations[j].as_expr(), remain, domain=equations[j].domain
            )
            eliminants.append(sp.gcd(left_univariate, right_univariate))
        else:
            eliminants.append(left.resultant(right))

    nonzero = [result for result in eliminants if not result.is_zero]
    if not nonzero:
        return None

    common = nonzero[0]
    for result in nonzero[1:]:
        common = sp.gcd(common, result)
        if common.degree() == 0:
            break
    return common

def resultant_obstruction(
    equations: tuple[sp.Poly, sp.Poly, sp.Poly],
) -> tuple[bool, str, sp.Poly | None]:
    """Find a projection whose pairwise-resultant gcd is a nonzero constant."""
    for eliminate, remain in ((U, V), (V, U)):
        common = projection_gcd(equations, eliminate, remain)
        if common is not None and common.degree() == 0 and not common.is_zero:
            return True, f"eliminate-{eliminate}", common
    return False, "none", None


def check_table(table_path: Path, progress_every: int = 50) -> int:
    expected_supports = list(itertools.combinations(range(2, DEGREE), 3))
    with table_path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    actual_supports = [
        (int(row["m1"]), int(row["m2"]), int(row["m3"])) for row in rows
    ]
    if actual_supports != expected_supports:
        raise AssertionError(
            "prime table must contain each of the 816 supports exactly once "
            "in lexicographic order"
        )

    checked = 0
    projection_counts = {"eliminate-u": 0, "eliminate-v": 0}
    for row_number, row in enumerate(rows, start=1):
        support = (int(row["m1"]), int(row["m2"]), int(row["m3"]))
        prime = int(row["prime"])
        if not sp.isprime(prime):
            raise AssertionError(f"non-prime modulus {prime} for support {support}")
        for assignment in ASSIGNMENTS:
            equations = witness_equations(support, assignment, prime)
            success, projection, certificate = resultant_obstruction(equations)
            if not success:
                raise AssertionError(
                    "resultant cross-check did not certify "
                    f"support={support}, p={prime}, assignment={assignment}"
                )
            projection_counts[projection] += 1
            checked += 1
        if progress_every and row_number % progress_every == 0:
            # Emit bounded progress without depending on a terminal/UI.
            print(f"checked {checked}/{len(rows) * len(ASSIGNMENTS)} systems")

    print(f"PASS: resultant/gcd cross-check excluded all {checked} systems.")
    print(
        "Projection counts: "
        f"u-elimination={projection_counts['eliminate-u']}, "
        f"v-elimination={projection_counts['eliminate-v']}"
    )
    return checked


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--table",
        type=Path,
        default=Path("support_three_witness_prime_table.csv"),
        help="the committed first-successful-prime table",
    )
    args = parser.parse_args()
    check_table(args.table)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
