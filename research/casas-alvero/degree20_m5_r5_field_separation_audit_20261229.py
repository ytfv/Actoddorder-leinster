#!/usr/bin/env python3
"""Exact p=19 phase exclusion for degree-20 M=5 witness mask J=193.

Run from research/casas-alvero:
    python3 degree20_m5_r5_field_separation_audit_20261229.py

This standard-library verifier recomputes E through total witness-phase degree
two from the normalized Hasse-witness recurrence. It checks the exact E1 and
Hensel-corrected E2 polynomials used in the companion Markdown note, and
cross-checks the supplied census/checkpoint files.
"""
from __future__ import annotations

import argparse
import json
from math import comb, gcd
from pathlib import Path
from typing import Dict

P = 19
N = 20
M = 5
MASK = 193
TRUNCATION_DEGREE = 2
BASE = 4


def mask_indices(mask: int) -> tuple[list[int], list[int]]:
    """Return J and its complement in {M,...,18}, using bit i-M."""
    J = [i for i in range(M, N - 1) if (mask >> (i - M)) & 1]
    marked = set(J)
    complement = [i for i in range(M, N - 1) if i not in marked]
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
    """Multiply and truncate above total degree two."""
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


def monomial_key(code: int, complement: list[int]) -> tuple[int, ...]:
    """Decode a base-BASE monomial as a sorted tuple of variable indices."""
    key: list[int] = []
    for index in complement:
        exponent = code % BASE
        code //= BASE
        key.extend([index] * exponent)
    if code:
        raise ArithmeticError("Monomial code exceeds the variable list")
    return tuple(key)


def p19_phase_equations(
    mask: int,
) -> tuple[list[int], list[int], dict[int, int], dict[tuple[int, ...], int], int, int, int]:
    """Compute E_1, the corrected E_2, and the Hensel coefficient k.

    For i in J put y_i=1 (the distinguished light residue). For i not in J,
    put y_i=u_i and retain total u-degree <=2. Set b_20=1, b_19=-1 and descend
       b_i=-sum_{j>i} binom(20-i,j-i)b_j y_i^(j-i).
    Form E=-1+sum_{i=5}^{18}(binom(20,i)/19)b_i.

    If E_1=sum L_i u_i, the normalized simple-root lift has
       u_i(q)=u_i+k*u_i^2*q+O(q^2),
    where k=(A_5 B_5+A_6 B_6)/(14 A_5 B_5) in F_19 and
    A_i=binom(20,i)/19, B_i=b_i|_(all free u=0).
    Thus, on E_1=0, the corrected q^2 equation is the homogeneous
    quadratic part of E plus k*sum L_i*u_i^2.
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
    A: dict[int, int] = {}
    for i in range(M, N - 1):
        numerator = comb(N, i)
        if numerator % P:
            raise ArithmeticError(
                f"binom({N},{i}) is not divisible by {P}"
            )
        A[i] = (numerator // P) % P
        E = poly_add(E, b[i], numerator // P)

    if E.get(0, 0) % P != 0:
        raise ArithmeticError("The constant term of E is not zero mod 19")

    linear: dict[int, int] = {}
    raw_quadratic: dict[int, int] = {}
    for monomial, coefficient in E.items():
        degree = total_degree(monomial)
        if degree == 1:
            matches = [index for index, unit in units.items() if unit == monomial]
            if len(matches) != 1:
                raise ArithmeticError(
                    f"Unexpected degree-one monomial encoding: {monomial}"
                )
            linear[matches[0]] = coefficient % P
        elif degree == 2:
            raw_quadratic[monomial] = coefficient % P

    B5 = b[5].get(0, 0) % P
    B6 = b[6].get(0, 0) % P
    a5 = A[5] * B5 % P
    a6 = A[6] * B6 % P
    if a5 == 0:
        raise ArithmeticError("The r=5 base coefficient A_5 B_5 is not a unit")
    inverse = lambda x: pow(x % P, -1, P)
    k = (a5 + a6) * inverse(14 * a5) % P

    corrected = dict(raw_quadratic)
    for index, coefficient in linear.items():
        unit = units[index]
        corrected = poly_add(
            corrected, {2 * unit: coefficient * k % P}
        )
        # This linear term is -k*E_1 and vanishes on E_1=0.
        corrected = poly_add(
            corrected, {unit: coefficient * k % P}, -1
        )
    corrected_quadratic = {
        monomial_key(code, complement): coefficient
        for code, coefficient in corrected.items()
        if total_degree(code) == 2
    }
    return (
        J,
        complement,
        dict(sorted(linear.items())),
        dict(sorted(corrected_quadratic.items())),
        B5,
        B6,
        k,
    )


def multiplicative_order(value: int, modulus: int) -> int:
    """Return the multiplicative order of a unit modulo modulus."""
    value %= modulus
    if value == 0:
        raise ValueError("zero has no multiplicative order")
    current = 1
    for order in range(1, modulus + 1):
        current = current * value % modulus
        if current == 1:
            return order
    raise ArithmeticError("Order search exceeded the modulus")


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

    J, complement, linear, Q2, B5, B6, k = p19_phase_equations(MASK)
    if J != [5, 11, 12]:
        raise AssertionError(f"Unexpected mask decoding: {J}")
    if linear != {10: 3, 18: 6}:
        raise AssertionError(f"Unexpected p=19 linear form: {linear}")
    expected_Q2 = {
        (9, 9): 8,
        (9, 10): 3,
        (10, 10): 2,
        (10, 18): 2,
        (17, 17): 6,
        (17, 18): 7,
        (18, 18): 11,
    }
    if Q2 != expected_Q2:
        raise AssertionError(f"Unexpected corrected q^2 form: {Q2}")
    if B5 != 2 or B6 != 0 or k != 15:
        raise AssertionError(
            f"Unexpected base coefficients/Hensel digit: B5={B5}, B6={B6}, k={k}"
        )

    minus_two_order = multiplicative_order(-2, P)
    required_square_ratio = (-6 * pow(8, -1, P)) % P
    square_ratio_order = multiplicative_order(required_square_ratio, P)
    if minus_two_order != 9 or square_ratio_order != 9:
        raise AssertionError("The claimed phase-order obstructions failed")
    if gcd(minus_two_order, 14) != 1 or gcd(square_ratio_order, 14) != 1:
        raise AssertionError("A forbidden ratio unexpectedly has order dividing 14")
    if required_square_ratio != 4:
        raise AssertionError("The reduced E2 ratio is not 4 mod 19")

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
                "base_coefficients": {"B5": B5, "B6": B6, "k": k},
                "hensel_corrected_E2": {
                    " ".join(map(str, monomial)): coefficient
                    for monomial, coefficient in Q2.items()
                },
                "phase_obstructions": {
                    "order_of_minus_2_mod_19": minus_two_order,
                    "order_of_minus_6_over_8_mod_19": square_ratio_order,
                    "mu14_order": 14,
                    "forced_after_E1": "u10=u18=0",
                    "E2_after_E1": "8*u9^2+6*u17^2",
                    "p17_forces_u17_nonzero": True,
                    "conclusion": "No mu14 phase assignment satisfies E1 and E2",
                },
                "checkpoint_cross_checks": checkpoint_checks,
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
