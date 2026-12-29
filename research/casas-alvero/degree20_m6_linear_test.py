#!/usr/bin/env python3
"""Lowest-form obstruction for the r=m=6 cases in the degree-20 sieve.

The scaled polynomial at 19 is A_6(1-z^13), so every nonzero scaled
witness residue is a 13th root of unity and every zero residue is an
exact zero. Since ord_13(19)=12, Phi_13 is irreducible over F_19.

For a lowest linear form L=sum a_i x_i with at most five variables,
and a compatible 5-adic label s_i in {0,1,-1}, L can vanish on a
scaled-root assignment only if
    sum_{s_i=1} a_i = 0 mod 19,
    sum_{s_i=-1} a_i = 0 mod 19.
These conditions are also sufficient: put all s=1 variables at one
13th root, all s=-1 variables at a different 13th root, and all s=0
variables at zero.

The script checks this exact criterion for all r=min(J)=6 cases.
It is a first-order obstruction only; survivors require higher lifting.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from math import comb

from degree20_multiplicity_sieve import five_adic_labels, sieve


P = 19
M = 6


def e_polynomial(J: tuple[int, ...]) -> tuple[list[int], dict[tuple[int, ...], int]]:
    """Return E=f(1)/19 as a sparse polynomial over F_19 in free witnesses."""
    K = list(range(M, 19))
    variables = [k for k in K if k not in J]
    position = {k: j for j, k in enumerate(variables)}
    zero = (0,) * len(variables)
    b: dict[int, dict[tuple[int, ...], int]] = {
        20: {zero: 1},
        19: {zero: P - 1},
    }
    for k in range(18, M - 1, -1):
        acc: dict[tuple[int, ...], int] = {}
        for i in range(k + 1, 21):
            factor = comb(20 - k, i - k)
            for monomial, coefficient in b[i].items():
                if k in J:
                    target = monomial
                else:
                    exponents = list(monomial)
                    exponents[position[k]] += i - k
                    target = tuple(exponents)
                acc[target] = (acc.get(target, 0) - factor * coefficient) % P
        b[k] = {m: c for m, c in acc.items() if c}

    E: dict[tuple[int, ...], int] = {zero: P - 1}
    for i in range(M, 19):
        factor = (comb(20, i) // P) % P
        for monomial, coefficient in b[i].items():
            E[monomial] = (E.get(monomial, 0) + factor * coefficient) % P
    return variables, {m: c for m, c in E.items() if c}


def lowest_linear_form(variables: list[int], E: dict[tuple[int, ...], int]) -> dict[int, int]:
    if not E:
        raise AssertionError("centroid polynomial unexpectedly vanishes identically")
    degree = min(sum(m) for m in E)
    if degree != 1:
        raise AssertionError(f"expected a linear lowest form, got degree {degree}")
    form = {}
    for monomial, coefficient in E.items():
        if sum(monomial) != 1:
            continue
        j = monomial.index(1)
        form[variables[j]] = coefficient % P
    if len(form) > 5:
        raise AssertionError(f"support exceeds five variables: {form}")
    return form


def evaluate_sparse(
    polynomial: dict[tuple[int, ...], int], values: dict[int, int], variables: list[int]
) -> int:
    total = 0
    for monomial, coefficient in polynomial.items():
        term = coefficient
        for position, exponent in enumerate(monomial):
            if exponent:
                term = term * pow(values[variables[position]], exponent, P) % P
        total = (total + term) % P
    return total


def evaluate_centroid_direct(J: tuple[int, ...], values: dict[int, int]) -> int:
    """Independent pointwise evaluation of E via the witness recursion."""
    b = [0] * 21
    b[19], b[20] = P - 1, 1
    for k in range(18, M - 1, -1):
        witness = 1 if k in J else values[k]
        b[k] = (
            -sum(
                comb(20 - k, i - k) * b[i] * pow(witness, i - k, P)
                for i in range(k + 1, 21)
            )
        ) % P
    return (
        -1
        + sum((comb(20, i) // P) * b[i] for i in range(M, 19))
    ) % P


def verify_sparse_expansion(J: tuple[int, ...], variables: list[int],
                            polynomial: dict[tuple[int, ...], int]) -> None:
    """Check three deterministic evaluations against direct recursion."""
    for seed in (1, 7, 13):
        values = {k: (seed * (k + 3) + 2 * k) % P for k in variables}
        sparse_value = evaluate_sparse(polynomial, values, variables)
        direct_value = evaluate_centroid_direct(J, values)
        if sparse_value != direct_value:
            raise AssertionError(
                f"sparse E mismatch for J={J}, seed={seed}: "
                f"{sparse_value} != {direct_value}"
            )


def root_of_unity_order() -> int:
    x = 1
    for k in range(1, 13):
        x = (x * 19) % 13
        if x == 1:
            return k
    raise AssertionError("19^k did not return to 1 modulo 13")


def analyse() -> dict:
    if root_of_unity_order() != 12:
        raise AssertionError("Phi_13 is not irreducible over F_19")
    base = sieve(M)
    labels = five_adic_labels(M)
    rows = [
        (tuple(row["J"]), row["first_unit_index"])
        for row in base["kept_sets"]
        if row["first_unit_index"] == M and row["J"] and row["J"][0] == M
    ]
    if len(rows) != 182:
        raise AssertionError(f"expected 182 r=min(J)=6 cases, got {len(rows)}")

    details = []
    surviving = []
    support_counts = Counter()
    total_compatible = 0
    total_linear_compatible = 0

    for J, r in rows:
        variables, E = e_polynomial(J)
        verify_sparse_expansion(J, variables, E)
        form = lowest_linear_form(variables, E)
        support_counts[len(form)] += 1
        compatible_count = 0
        linear_count = 0

        for c0, label in labels:
            if any(label[k - M] != c0 for k in J):
                continue
            compatible_count += 1
            plus = sum(a for k, a in form.items() if label[k - M] == 1) % P
            minus = sum(a for k, a in form.items() if label[k - M] == -1) % P
            if plus == 0 and minus == 0:
                linear_count += 1

        total_compatible += compatible_count
        total_linear_compatible += linear_count
        row = {
            "J": list(J),
            "first_unit_index": r,
            "lowest_linear_form": {str(k): a for k, a in sorted(form.items())},
            "compatible_5_adic_labels": compatible_count,
            "labels_passing_linear_obstruction": linear_count,
        }
        details.append(row)
        if linear_count:
            surviving.append(row)

    excluded = len(rows) - len(surviving)
    return {
        "multiplicity": M,
        "prime": P,
        "cyclotomic_degree": root_of_unity_order(),
        "cases_with_r_equal_min_J_equal_6": len(rows),
        "all_lowest_forms_are_linear": True,
        "lowest_form_support_size_counts": dict(sorted(support_counts.items())),
        "excluded_by_linear_obstruction": excluded,
        "survive_first_order_test": len(surviving),
        "compatible_label_case_pairs": total_compatible,
        "label_case_pairs_passing_linear_test": total_linear_compatible,
        "surviving_cases": surviving,
        "all_case_details": details,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", help="write full case-by-case audit")
    args = parser.parse_args()
    result = analyse()
    summary = {k: v for k, v in result.items() if k not in ("surviving_cases", "all_case_details")}
    print(json.dumps(summary, indent=2))
    print("m=7 and m=8 sieve controls are checked by degree20_multiplicity_sieve.py")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")
        print("wrote", args.json)


if __name__ == "__main__":
    main()
