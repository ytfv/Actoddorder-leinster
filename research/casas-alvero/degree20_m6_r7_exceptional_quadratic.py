#!/usr/bin/env python3
"""Audit the exceptional m=6, r=7 first-slope centroid equation.

This records exact finite-field data and a valid first-slope consequence. It
does not claim a higher-scale lift or exclude any p=5 label pattern.
"""
from __future__ import annotations

from degree20_multiplicity_sieve import five_adic_labels, sieve
from degree20_m6_linear_test import e_polynomial, verify_sparse_expansion

P = 19
M = 6
R = 7
EXCEPTIONAL_J = (6, 7, 8, 9, 10, 11, 12, 13, 14)

EXPECTED_LABELS = {
    (0, 0, 0, 0),
    (0, 0, 1, 1),
    (0, 1, 0, -1),
    (0, 1, -1, 0),
    (0, 1, -1, 1),
    (0, 1, -1, -1),
    (0, -1, 0, 0),
    (0, -1, 1, 1),
}


def homogeneous_part(polynomial, degree: int):
    return {
        monomial: coefficient % P
        for monomial, coefficient in polynomial.items()
        if sum(monomial) == degree and coefficient % P
    }


def set_variable_zero(polynomial, position: int):
    """Formal specialization only; this does not assert an actual root is 0."""
    return {
        monomial: coefficient
        for monomial, coefficient in polynomial.items()
        if monomial[position] == 0
    }


def analyse() -> dict:
    kept = sieve(M)["kept_sets"]
    r7_rows = [row for row in kept if row["first_unit_index"] == R]
    if len(r7_rows) != 80:
        raise AssertionError(f"expected 80 r=7 cases, got {len(r7_rows)}")

    nonlinear = []
    for row in r7_rows:
        J = tuple(row["J"])
        variables, polynomial = e_polynomial(J)
        verify_sparse_expansion(J, variables, polynomial)
        first_degree = min(sum(monomial) for monomial in polynomial)
        if first_degree != 1:
            nonlinear.append((J, first_degree))
    if nonlinear != [(EXCEPTIONAL_J, 2)]:
        raise AssertionError(f"unexpected nonlinear r=7 cases: {nonlinear}")

    variables, E = e_polynomial(EXCEPTIONAL_J)
    if variables != [15, 16, 17, 18]:
        raise AssertionError(f"unexpected free variables: {variables}")

    # The actual first nonzero homogeneous part is
    # Q2 = y17^2 + 17*y17*y18.
    Q2 = homogeneous_part(E, 2)
    expected_Q2 = {(0, 0, 1, 1): 17, (0, 0, 2, 0): 1}
    if Q2 != expected_Q2:
        raise AssertionError(f"wrong quadratic initial form: {Q2}")

    # These are exact coefficients after formal specialisation. They are
    # recorded for future lifting work, but cannot be used as implications
    # until the positive-valuation inner root is treated.
    E_y17_formally_zero = set_variable_zero(E, 2)
    Q3_formal = homogeneous_part(E_y17_formally_zero, 3)
    expected_Q3 = {(0, 2, 0, 1): 16, (0, 3, 0, 0): 1}
    if Q3_formal != expected_Q3:
        raise AssertionError(f"wrong formal cubic: {Q3_formal}")

    E_y16_y17_formally_zero = set_variable_zero(E_y17_formally_zero, 1)
    Q4_formal = homogeneous_part(E_y16_y17_formally_zero, 4)
    expected_Q4 = {(3, 0, 0, 1): 12, (4, 0, 0, 0): 16}
    if Q4_formal != expected_Q4:
        raise AssertionError(f"wrong formal quartic: {Q4_formal}")

    # First-scale residues are 0 or in mu_12. If y17 were nonzero, Q2=0
    # would force y17/y18=2, but 2 is not a 12th root of unity.
    forbidden_ratio_powers = {a: pow(a, 12, P) for a in (2, 3, 4)}
    if forbidden_ratio_powers != {2: 11, 3: 11, 4: 7}:
        raise AssertionError(forbidden_ratio_powers)

    p5_labels = []
    for c0, label in five_adic_labels(M):
        if all(label[k - M] == c0 for k in EXCEPTIONAL_J):
            p5_labels.append(tuple(label[k - M] for k in (15, 16, 17, 18)))

    if len(p5_labels) != 8 or set(p5_labels) != EXPECTED_LABELS:
        raise AssertionError(f"unexpected p=5 label census: {p5_labels}")

    return {
        "multiplicity": M,
        "first_unit_index": R,
        "r7_patterns_in_two_prime_sieve": len(r7_rows),
        "unique_nonlinear_pattern": list(EXCEPTIONAL_J),
        "first_scale_conclusion": "the order-17 witness has zero first-scale residue",
        "p5_label_patterns": len(p5_labels),
        "p5_label_patterns_excluded": 0,
        "p5_witness_labels_15_to_18": [
            list(x) for x in sorted(set(p5_labels))
        ],
        "formal_Q3_after_setting_y17_zero": Q3_formal,
        "formal_Q4_after_setting_y17_y16_zero": Q4_formal,
        "forbidden_ratio_twelfth_powers_mod_19": forbidden_ratio_powers,
        "warning": "Formal specialisations Q3 and Q4 are not higher-scale implications.",
    }


def main() -> None:
    result = analyse()
    print("Degree-20 multiplicity-six r=7 exceptional quadratic audit")
    print("Exact finite computation; no p=5 labels are excluded by this first-slope test.")
    print(f"r=7 cases in the two-prime sieve: {result['r7_patterns_in_two_prime_sieve']}")
    print(f"p=5 label patterns retained: {result['p5_label_patterns']}")
    print("valid first-slope conclusion:", result["first_scale_conclusion"])
    print(result["warning"])
    for labels in result["p5_witness_labels_15_to_18"]:
        print("compatible (s15,s16,s17,s18):", tuple(labels))


if __name__ == "__main__":
    main()
