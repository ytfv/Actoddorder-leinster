#!/usr/bin/env python3
"""Exact first-order p=19 audit for degree-20 M=5 witness mask J=193.

Run from research/casas-alvero:
    python3 degree20_m5_r5_field_separation_audit_20261229.py

The script uses only the Python standard library. It independently recomputes
the degree-one part of E modulo 19 from the normalized Hasse-witness descent,
then cross-checks the three committed census/checkpoint files.
"""
from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path
from typing import Dict

P = 19
N = 20
M = 5
MASK = 193
TRUNCATION_DEGREE = 1
BASE = 3


def mask_indices(mask: int) -> tuple[list[int], list[int]]:
    """Return J and its complement in {M,...,18}, using bit i-M."""
    J = [i for i in range(M, N - 1) if (mask >> (i - M)) & 1]
    complement = [i for i in range(M, N - 1) if i not in set(J)]
    return J, complement


def total_degree(encoded_monomial: int) -> int:
    """Total degree of a monomial encoded in base BASE."""
    degree = 0
    while encoded_monomial:
        degree += encoded_monomial % BASE
        encoded_monomial //= BASE
    return degree


def poly_add(
    left: Dict[int, int], right: Dict[int, int], scale: int = 1
) -> Dict[int, int]:
    """Add scale*right to left in F_19[variables], dropping zero terms."""
    out = dict(left)
    for monomial, coefficient in right.items():
        value = (out.get(monomial, 0) + scale * coefficient) % P
        if value:
            out[monomial] = value
        else:
            out.pop(monomial, None)
    return out


def poly_mul(left: Dict[int, int], right: Dict[int, int]) -> Dict[int, int]:
    """Multiply and truncate above total degree one."""
    out: Dict[int, int] = {}
    for left_monomial, left_coefficient in left.items():
        for right_monomial, right_coefficient in right.items():
            if (
                total_degree(left_monomial) + total_degree(right_monomial)
                > TRUNCATION_DEGREE
            ):
                continue
            monomial = left_monomial + right_monomial
            value = (
                out.get(monomial, 0) + left_coefficient * right_coefficient
            ) % P
            if value:
                out[monomial] = value
            else:
                out.pop(monomial, None)
    return out


def p19_linear_part(mask: int) -> tuple[list[int], list[int], dict[int, int]]:
    """Recompute E_1 from the exact normalized coefficient descent.

    For i in J put y_i=1 (the distinguished light residue). For i not in J,
    write y_i=z_i and retain only terms of total z-degree at most one. Set
    b_20=1, b_19=-1 and descend
       b_i = -sum_{j>i} binom(20-i,j-i) b_j y_i^(j-i).
    Finally form E=-1+sum_{i=5}^{18} (binom(20,i)/19)b_i.
    """
    J, complement = mask_indices(mask)
    units = {index: BASE**position for position, index in enumerate(complement)}
    one = {0: 1}
    b: dict[int, Dict[int, int]] = {
        20: one,
        19: {0: P - 1},
    }

    for i in range(18, M - 1, -1):
        y_i = one if i in J else {units[i]: 1}
        power = one
        accumulated: Dict[int, int] = {}
        for j in range(i + 1, N + 1):
            power = poly_mul(power, y_i)
            accumulated = poly_add(
                accumulated,
                poly_mul(power, b[j]),
                -comb(N - i, j - i),
            )
        b[i] = accumulated

    E: Dict[int, int] = {0: P - 1}
    for i in range(M, N - 1):
        numerator = comb(N, i)
        if numerator % P:
            raise ArithmeticError(
                f"binom({N},{i}) is not divisible by {P}"
            )
        E = poly_add(E, b[i], numerator // P)

    if E.get(0, 0) % P != 0:
        raise ArithmeticError("The constant term of E is not zero mod 19")

    linear: dict[int, int] = {}
    for monomial, coefficient in E.items():
        if total_degree(monomial) != 1:
            continue
        matches = [index for index, unit in units.items() if unit == monomial]
        if len(matches) != 1:
            raise ArithmeticError(
                f"Unexpected degree-one monomial encoding: {monomial}"
            )
        linear[matches[0]] = coefficient % P
    return J, complement, dict(sorted(linear.items()))


def check_checkpoint_files(directory: Path, linear: dict[int, int]) -> dict:
    census_path = directory / "degree20_m5_p19_p17_census.json"
    gradient_path = directory / "degree20_m5_r5_signed_gradient_checkpoint.json"
    e23_path = directory / "degree20_m5_r5_E2_E3_checkpoint.json"

    census = json.loads(census_path.read_text(encoding="utf-8"))
    gradient = json.loads(gradient_path.read_text(encoding="utf-8"))
    e23 = json.loads(e23_path.read_text(encoding="utf-8"))

    base_has_mask = any(item["J"] == MASK for item in census["base"])
    p5_has_mask = MASK in census["p5"]["J"]
    p17_shape_passes = {
        item["type"]: MASK in item["survivors"] for item in census["p17"]["p17"]
    }
    gradient_record = next(
        (item for item in gradient["all"] if item["J"] == MASK), None
    )
    e2_record = next(
        (item for item in e23["e2"] if item["J"] == MASK), None
    )

    expected_linear = [[index, coefficient] for index, coefficient in linear.items()]
    recorded_linear = gradient_record["L"] if gradient_record else None
    e2_lists_mask_as_excluded = MASK in e23["excludedE2"]

    checks = {
        "mask_in_p19_base": base_has_mask,
        "mask_in_p5_survivors": p5_has_mask,
        "mask_in_each_p17_shape_survivor_list": p17_shape_passes,
        "mask_in_signed_gradient_all": gradient_record is not None,
        "signed_gradient_recorded_linear_part": recorded_linear,
        "independently_recomputed_linear_part": expected_linear,
        "mask_in_E2_excluded_list": e2_lists_mask_as_excluded,
        "E2_record": e2_record,
        "initial_mask_count": gradient["initial"],
        "signed_gradient_exclusion_count": len(gradient["excluded"]),
        "signed_gradient_all_count": len(gradient["all"]),
        "signed_gradient_remaining_count": len(gradient["remaining"]),
    }

    if not base_has_mask or not p5_has_mask:
        raise AssertionError("Mask 193 is absent from a claimed census survivor list")
    if not all(p17_shape_passes.values()):
        raise AssertionError("Mask 193 does not survive every recorded p17 shape")
    if gradient_record is None or recorded_linear != expected_linear:
        raise AssertionError("Signed-gradient checkpoint disagrees with recomputation")
    if not e2_lists_mask_as_excluded or e2_record is None:
        raise AssertionError("Expected E2 checkpoint entry for mask 193 is missing")
    if e2_record.get("ans") != []:
        raise AssertionError("The recorded E2 outcome for mask 193 has changed")

    return checks


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--directory",
        type=Path,
        default=Path("."),
        help="directory containing the three M=5 JSON checkpoint files",
    )
    args = parser.parse_args()

    J, complement, linear = p19_linear_part(MASK)
    if J != [5, 11, 12]:
        raise AssertionError(f"Unexpected mask decoding: {J}")
    if linear != {10: 3, 18: 6}:
        raise AssertionError(f"Unexpected p=19 linear form: {linear}")

    # A concrete solution of E_1=0, not of the full CA system.
    first_order_values = {10: 17, 18: 1}
    value = sum(
        coefficient * first_order_values.get(index, 0)
        for index, coefficient in linear.items()
    ) % P
    if value != 0:
        raise AssertionError("The proposed E_1 test point is not a solution")

    checkpoint_checks = check_checkpoint_files(args.directory, linear)
    print(
        json.dumps(
            {
                "mask": MASK,
                "J_indices": J,
                "non_J_indices": complement,
                "p19_linear_part": {
                    str(index): coefficient for index, coefficient in linear.items()
                },
                "E1_solution_only": {
                    "z10": first_order_values[10],
                    "z18": first_order_values[18],
                    "E1_value_mod_19": value,
                },
                "checkpoint_cross_checks": checkpoint_checks,
                "conclusion": (
                    "The p=19 first-order equation is consistent. The E2 "
                    "checkpoint separately records this mask as excluded; "
                    "that exclusion requires a justified bridge from p=17 "
                    "assignment labels to p=19 tangent variables."
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
