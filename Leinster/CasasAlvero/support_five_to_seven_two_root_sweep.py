#!/usr/bin/env python3
"""Exact two-nonzero-witness-root sweep for degree-20 support sizes 5, 6, 7.

The coefficient recurrence is triangular once the assignment of active
Hasse derivatives to their recycled roots is fixed. For two distinct
nonzero witness roots, normalize the first to 1 and write the second as z.
Each scenario reduces to two integer polynomials G1(z), G2(z). An exact
gcd of degree zero in ZZ[z] is equivalent to coprimality in Q[z].

The script makes no modular reduction and uses no floating-point arithmetic.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path
from typing import Iterable

import sympy as sp

Z = sp.Symbol("z")
DEGREE = 20
SUPPORTED_SIZES = (5, 6, 7)


def trim(poly: Iterable[int]) -> list[int]:
    """Trim a low-to-high integer coefficient list."""
    result = list(poly)
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result or [0]


def add_polynomials(left: list[int], right: list[int]) -> list[int]:
    """Add two low-to-high integer coefficient lists."""
    result = [0] * max(len(left), len(right))
    for index, coefficient in enumerate(left):
        result[index] += coefficient
    for index, coefficient in enumerate(right):
        result[index] += coefficient
    return trim(result)


def scale_and_shift(poly: list[int], scalar: int, shift: int) -> list[int]:
    """Return scalar * z**shift * poly, with low-to-high coefficients."""
    if scalar == 0 or poly == [0]:
        return [0]
    return [0] * shift + [scalar * coefficient for coefficient in poly]


def support_sets(support_size: int) -> Iterable[tuple[int, ...]]:
    """All gap-supports S of this size containing 19.

    In centroid normal form P(X)=X^20+sum c_j X^j, the centroid-simple-root
    lemma gives c_1 != 0. Reindexing by gaps m=20-j therefore puts 19 in S.
    """
    if support_size not in SUPPORTED_SIZES:
        raise ValueError(f"support size must be one of {SUPPORTED_SIZES}")
    for tail in itertools.combinations(range(2, 19), support_size - 1):
        yield (*tail, 19)


def two_root_scenario_masks(support_size: int) -> tuple[int, ...]:
    """Canonical surjective assignments to {theta_1, theta_2}, modulo swap.

    The first active derivative is assigned to theta_1. A set bit assigns
    the corresponding later derivative to theta_2. Excluding mask zero
    makes the assignment surjective. There are 2^(s-1)-1 scenarios.
    """
    if support_size < 2:
        raise ValueError("at least two active derivatives are required")
    return tuple(mask for mask in range(2, 1 << support_size, 2))


def triangular_coefficient_polynomials(
    gaps: tuple[int, ...],
    scenario_mask: int,
) -> list[list[int]]:
    """Compute a_0,...,a_s as integer polynomials in z.

    Let m_0=0 and a_{m_0}=1. Normalize theta_1=1, theta_2=z.
    Bit k-1 of scenario_mask records which root witnesses the derivative
    associated with gap m_k.
    """
    support_size = len(gaps)
    if support_size not in SUPPORTED_SIZES:
        raise ValueError(f"unsupported support size {support_size}")
    if scenario_mask not in two_root_scenario_masks(support_size):
        raise ValueError("scenario mask is not a canonical surjective two-root map")

    all_gaps = (0, *gaps)
    coefficients: list[list[int]] = [[1]]
    for k in range(1, support_size + 1):
        current = [0]
        theta_is_z = (scenario_mask >> (k - 1)) & 1
        for i in range(k):
            exponent = all_gaps[k] - all_gaps[i]
            binomial = math.comb(DEGREE - all_gaps[i], exponent)
            shift = exponent if theta_is_z else 0
            current = add_polynomials(
                current,
                scale_and_shift(coefficients[i], -binomial, shift),
            )
        coefficients.append(current)
    return coefficients


def root_equation_polynomials(
    gaps: tuple[int, ...],
    coefficients: list[list[int]],
) -> tuple[list[int], list[int]]:
    """Return the two root equations G1=f(1), G2=f(z)/z^(20-m_s)."""
    top_gap = gaps[-1]
    at_one = [1]
    at_z = [0] * (top_gap + 1)
    at_z[top_gap] = 1
    for index, coefficient_polynomial in enumerate(coefficients[1:]):
        gap = gaps[index]
        at_one = add_polynomials(at_one, coefficient_polynomial)
        at_z = add_polynomials(
            at_z,
            scale_and_shift(coefficient_polynomial, 1, top_gap - gap),
        )
    return trim(at_one), trim(at_z)


def as_integer_poly(coefficients: list[int]) -> sp.Poly:
    """Convert low-to-high coefficients into an exact polynomial in ZZ[z]."""
    return sp.Poly.from_list(
        list(reversed(trim(coefficients))),
        gens=Z,
        domain=sp.ZZ,
    )


def exact_gcd_over_q(left: list[int], right: list[int]) -> sp.Poly:
    """Compute a gcd in ZZ[z]; by Gauss's lemma its degree is the Q[z] degree."""
    left_poly = as_integer_poly(left)
    right_poly = as_integer_poly(right)
    return left_poly.gcd(right_poly)


def evaluate_integer_poly(coefficients: list[int], value: int) -> int:
    """Evaluate a low-to-high integer polynomial by Horner's rule."""
    result = 0
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def check_direct_hasse_and_root_identities(
    gaps: tuple[int, ...],
    scenario_mask: int,
    z_value: int,
) -> bool:
    """Independently verify the recurrence against Hasse derivatives."""
    if z_value in (0, 1):
        raise ValueError("sample root ratio must be nonzero and distinct from one")

    coefficient_polynomials = triangular_coefficient_polynomials(
        gaps, scenario_mask
    )
    coefficient_values = [
        evaluate_integer_poly(poly, z_value)
        for poly in coefficient_polynomials
    ]
    all_gaps = (0, *gaps)

    # For gap m_k, the active derivative order is 20-m_k. Its value at
    # theta is sum_{i<=k} binom(20-m_i,m_k-m_i) a_i theta^(m_k-m_i).
    for k, gap in enumerate(gaps, start=1):
        root = z_value if ((scenario_mask >> (k - 1)) & 1) else 1
        derivative_value = 0
        for i in range(k + 1):
            lower_gap = all_gaps[i]
            derivative_value += (
                math.comb(DEGREE - lower_gap, gap - lower_gap)
                * coefficient_values[i]
                * root ** (gap - lower_gap)
            )
        if derivative_value != 0:
            return False

    g1, g2 = root_equation_polynomials(gaps, coefficient_polynomials)
    f_at_one = 1 + sum(coefficient_values[1:])
    f_at_z = z_value**DEGREE + sum(
        coefficient_values[i] * z_value ** (DEGREE - gaps[i - 1])
        for i in range(1, len(coefficient_values))
    )
    if evaluate_integer_poly(g1, z_value) != f_at_one:
        return False
    if (
        evaluate_integer_poly(g2, z_value) * z_value ** (DEGREE - gaps[-1])
        != f_at_z
    ):
        return False
    return True


def certify_scenario(
    gaps: tuple[int, ...],
    scenario_mask: int,
) -> tuple[list[int], list[int], sp.Poly]:
    """Return the exact root equations and their Q[z] gcd."""
    coefficients = triangular_coefficient_polynomials(gaps, scenario_mask)
    g1, g2 = root_equation_polynomials(gaps, coefficients)
    gcd = exact_gcd_over_q(g1, g2)
    if g1 == [0] or g2 == [0] or gcd.is_zero or gcd.degree() != 0:
        raise ArithmeticError(
            "two-root scenario has a nonconstant common factor: "
            f"gaps={gaps}, mask={scenario_mask}, gcd={gcd.as_expr()}"
        )
    return g1, g2, gcd


def scan_support_size(
    support_size: int,
    csv_writer: csv.DictWriter | None = None,
) -> dict[str, object]:
    """Certify all supports and two-root scenarios for one support size."""
    masks = two_root_scenario_masks(support_size)
    expected_supports = math.comb(17, support_size - 1)
    expected_scenarios = len(masks)
    support_count = 0
    systems_checked = 0
    nonconstant_gcd_systems = 0
    max_gcd_degree = 0
    size_digest = hashlib.sha256()

    for gaps in support_sets(support_size):
        support_count += 1
        support_digest = hashlib.sha256()
        for mask in masks:
            g1, g2, gcd = certify_scenario(gaps, mask)
            systems_checked += 1
            max_gcd_degree = max(max_gcd_degree, gcd.degree())
            record = {
                "mask": mask,
                "G1": g1,
                "G2": g2,
                "gcd": [int(coefficient) for coefficient in gcd.all_coeffs()],
            }
            support_digest.update(
                json.dumps(record, sort_keys=True, separators=(",", ":")).encode()
            )
            support_digest.update(b"\n")

        digest = support_digest.hexdigest()
        size_digest.update(
            (",".join(map(str, gaps)) + ":" + digest + "\n").encode()
        )
        if csv_writer is not None:
            csv_writer.writerow({
                "support_size": support_size,
                "gap_support": ",".join(map(str, gaps)),
                "scenario_count": expected_scenarios,
                "gcd_one_count": expected_scenarios,
                "max_gcd_degree": 0,
                "scenario_sha256": digest,
            })
        if support_count % 500 == 0:
            print(
                f"support_size={support_size}: "
                f"{support_count}/{expected_supports} supports; "
                f"{systems_checked} scenarios checked",
                file=sys.stderr,
                flush=True,
            )

    if support_count != expected_supports:
        raise AssertionError(
            f"support census error: {support_count} != {expected_supports}"
        )
    expected_total = expected_supports * expected_scenarios
    if systems_checked != expected_total:
        raise AssertionError(
            f"scenario census error: {systems_checked} != {expected_total}"
        )
    if nonconstant_gcd_systems != 0 or max_gcd_degree != 0:
        raise AssertionError("unexpected nonconstant gcd in a completed sweep")
    return {
        "support_size": support_size,
        "supports": support_count,
        "scenarios_per_support": expected_scenarios,
        "systems_checked": systems_checked,
        "gcd_one_systems": systems_checked,
        "nonconstant_gcd_systems": nonconstant_gcd_systems,
        "maximum_gcd_degree": max_gcd_degree,
        "sha256": size_digest.hexdigest(),
    }


def run_full_scan(
    support_sizes: tuple[int, ...] = SUPPORTED_SIZES,
    csv_path: Path | None = None,
) -> dict[str, object]:
    """Run the exact sweep for support sizes 5, 6 and 7."""
    invalid = sorted(set(support_sizes) - set(SUPPORTED_SIZES))
    if invalid or not support_sizes or len(set(support_sizes)) != len(support_sizes):
        raise ValueError(f"invalid or repeated support sizes: {support_sizes}")

    summaries = []
    writer = None
    output_handle = None
    if csv_path is not None:
        csv_path.parent.mkdir(parents=True, exist_ok=True)
        output_handle = csv_path.open("w", newline="", encoding="utf-8")
        writer = csv.DictWriter(
            output_handle,
            fieldnames=(
                "support_size",
                "gap_support",
                "scenario_count",
                "gcd_one_count",
                "max_gcd_degree",
                "scenario_sha256",
            ),
        )
        writer.writeheader()

    try:
        for support_size in support_sizes:
            summaries.append(scan_support_size(support_size, writer))
    finally:
        if output_handle is not None:
            output_handle.close()

    return {
        "degree": DEGREE,
        "support_sizes": list(support_sizes),
        "support_results": summaries,
        "total_supports": sum(int(row["supports"]) for row in summaries),
        "total_scenarios": sum(int(row["systems_checked"]) for row in summaries),
        "all_gcds_constant": all(
            int(row["nonconstant_gcd_systems"]) == 0 for row in summaries
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--support-sizes",
        default="5,6,7",
        help="comma-separated support cardinalities from 5,6,7 (default: 5,6,7)",
    )
    parser.add_argument(
        "--csv",
        type=Path,
        help="optional per-support SHA-256 audit table",
    )
    parser.add_argument(
        "--summary-json",
        type=Path,
        help="optional JSON summary output path",
    )
    args = parser.parse_args()

    sizes = tuple(int(piece) for piece in args.support_sizes.split(",") if piece)
    result = run_full_scan(sizes, args.csv)
    rendered = json.dumps(result, indent=2)
    print(rendered)
    if args.summary_json:
        args.summary_json.parent.mkdir(parents=True, exist_ok=True)
        args.summary_json.write_text(rendered + "\n", encoding="utf-8")
    if not result["all_gcds_constant"]:
        raise SystemExit(1)
    print("PASS: every two-nonzero-witness-root scenario has gcd 1 over Q[z]")


if __name__ == "__main__":
    main()
