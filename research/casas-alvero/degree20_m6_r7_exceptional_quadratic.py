#!/usr/bin/env python3
"""Exact local audit of the exceptional m=6, r=7 centroid branch.

This is a necessary-condition reduction, not a characteristic-zero exclusion.
It uses the repository's exact p=19 centroid polynomial and p=5 label sieve.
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
EXPECTED_SURVIVORS = {
    (0, 0, 0, 0),
    (0, 0, 1, 1),
    (0, 1, 0, -1),
    (0, -1, 0, 0),
}


def homogeneous_part(polynomial, degree: int):
    return {
        monomial: coefficient % P
        for monomial, coefficient in polynomial.items()
        if sum(monomial) == degree and coefficient % P
    }


def set_variable_zero(polynomial, position: int):
    """Specialise one variable to zero, retaining the original exponent tuple."""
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

    Q2 = homogeneous_part(E, 2)
    expected_Q2 = {(0, 0, 1, 1): 17, (0, 0, 2, 0): 1}
    if Q2 != expected_Q2:
        raise AssertionError(f"wrong quadratic initial form: {Q2}")

    E_y17_zero = set_variable_zero(E, 2)
    Q3 = homogeneous_part(E_y17_zero, 3)
    expected_Q3 = {(0, 2, 0, 1): 16, (0, 3, 0, 0): 1}
    if Q3 != expected_Q3:
        raise AssertionError(f"wrong cubic initial form: {Q3}")

    E_y16_y17_zero = set_variable_zero(E_y17_zero, 1)
    Q4 = homogeneous_part(E_y16_y17_zero, 4)
    expected_Q4 = {(3, 0, 0, 1): 12, (4, 0, 0, 0): 16}
    if Q4 != expected_Q4:
        raise AssertionError(f"wrong quartic initial form: {Q4}")

    forbidden_ratio_powers = {a: pow(a, 12, P) for a in (2, 3, 4)}
    if forbidden_ratio_powers != {2: 11, 3: 11, 4: 7}:
        raise AssertionError(forbidden_ratio_powers)

    p5_labels = []
    for c0, label in five_adic_labels(M):
        if all(label[k - M] == c0 for k in EXCEPTIONAL_J):
            p5_labels.append(tuple(label[k - M] for k in (15, 16, 17, 18)))

    if len(p5_labels) != 8 or set(p5_labels) != EXPECTED_LABELS:
        raise AssertionError(f"unexpected p=5 label census: {p5_labels}")

    survivors = {
        labels for labels in p5_labels if len(set(labels[:3])) <= 2
    }
    eliminated = set(p5_labels) - survivors
    if survivors != EXPECTED_SURVIVORS or len(eliminated) != 4:
        raise AssertionError(
            f"unexpected cluster-filter result: survivors={survivors}, "
            f"eliminated={eliminated}"
        )

    return {
        "multiplicity": M,
        "first_unit_index": R,
        "r7_patterns_in_two_prime_sieve": len(r7_rows),
        "unique_nonlinear_pattern": list(EXCEPTIONAL_J),
        "p5_label_patterns_before_cluster_filter": len(p5_labels),
        "p5_label_patterns_after_cluster_filter": len(survivors),
        "p5_label_patterns_excluded": len(eliminated),
        "surviving_witness_labels_15_to_18": [
            list(x) for x in sorted(survivors)
        ],
        "excluded_witness_labels_15_to_18": [
            list(x) for x in sorted(eliminated)
        ],
        "forbidden_ratio_twelfth_powers_mod_19": forbidden_ratio_powers,
    }


def main() -> None:
    result = analyse()
    print("Degree-20 multiplicity-six r=7 exceptional quadratic audit")
    print("Exact finite computation; the Newton-cluster transfer is a separate hypothesis.")
    print(f"r=7 cases in the two-prime sieve: {result['r7_patterns_in_two_prime_sieve']}")
    print(f"p=5 label patterns: {result['p5_label_patterns_before_cluster_filter']}")
    print(f"patterns left by the two-root cluster condition: {result['p5_label_patterns_after_cluster_filter']}")
    print(f"patterns excluded: {result['p5_label_patterns_excluded']}")
    for labels in result["surviving_witness_labels_15_to_18"]:
        print("surviving (s15,s16,s17,s18):", tuple(labels))


if __name__ == "__main__":
    main()
