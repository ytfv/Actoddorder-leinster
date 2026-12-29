#!/usr/bin/env python3
"""Verify the explicit F_5 Bezout certificates for the 1,1,1,5,6,6 profile.

This verifier uses only the Python standard library. It reconstructs the
four Hasse-witness polynomials in F_5[x,y,z] from the root-difference
identity and checks, by sparse polynomial multiplication, that each stored
certificate satisfies sum_i Q_i F_i = 1.
"""
from __future__ import annotations

import json
from itertools import permutations, product
from pathlib import Path
from typing import TypeAlias

PRIME = 5
DEGREE_BOUND = 5
EXPECTED_PROFILE = (1, 1, 1, 5, 6, 6)
EXPECTED_CHARTS = (
    ((1, 1, 5, 6, 6, 1), ((3, 4),), 776),
    ((1, 5, 1, 6, 6, 1), ((3, 4),), 776),
    ((1, 6, 1, 5, 6, 1), (), 1296),
)
ORDERS = (18, 17, 16, 15)
EXP_ZERO = (0, 0, 0)
Poly: TypeAlias = dict[tuple[int, int, int], int]


def clean(poly: Poly) -> Poly:
    """Reduce coefficients modulo 5 and remove zero terms."""
    return {
        exponent: coefficient % PRIME
        for exponent, coefficient in poly.items()
        if coefficient % PRIME
    }


def add(left: Poly, right: Poly) -> Poly:
    result = dict(left)
    for exponent, coefficient in right.items():
        result[exponent] = (
            result.get(exponent, 0) + coefficient
        ) % PRIME
    return clean(result)


def scale(poly: Poly, scalar: int) -> Poly:
    return clean({
        exponent: scalar * coefficient
        for exponent, coefficient in poly.items()
    })


def subtract(left: Poly, right: Poly) -> Poly:
    return add(left, scale(right, -1))


def multiply(left: Poly, right: Poly) -> Poly:
    result: Poly = {}
    for a, ca in left.items():
        for b, cb in right.items():
            exponent = tuple(a[i] + b[i] for i in range(3))
            result[exponent] = (
                result.get(exponent, 0) + ca * cb
            ) % PRIME
    return clean(result)


def degree(poly: Poly) -> int:
    if not poly:
        return -1
    return max(sum(exponent) for exponent in poly)


def variable(index: int) -> Poly:
    exponent = [0, 0, 0]
    exponent[index] = 1
    return {tuple(exponent): 1}


def root_difference_equations(
    multiplicities: tuple[int, ...],
) -> dict[tuple[int, int], Poly]:
    """Compute E[j,s] = e_s(Delta_j) in F_5[x,y,z]."""
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("invalid six-root degree-20 multiplicity chart")
    if multiplicities[0] != 1 or multiplicities[5] % PRIME == 0:
        raise ValueError("centroid and eliminated root must be 5-adic units")

    roots: tuple[Poly, ...] = (
        {},
        {EXP_ZERO: 1},
        variable(0),
        variable(1),
        variable(2),
        clean({
            EXP_ZERO: -multiplicities[1],
            (1, 0, 0): -multiplicities[2],
            (0, 1, 0): -multiplicities[3],
            (0, 0, 1): -multiplicities[4],
        }),
    )
    equations: dict[tuple[int, int], Poly] = {}

    for j in range(6):
        elementary = [{EXP_ZERO: 1}] + [{} for _ in range(5)]
        for ell in range(6):
            if ell == j:
                continue
            difference = subtract(roots[j], roots[ell])
            for _ in range(multiplicities[ell]):
                for order in range(5, 0, -1):
                    elementary[order] = add(
                        elementary[order],
                        multiply(difference, elementary[order - 1]),
                    )
        for order in range(2, 6):
            equations[j, order] = clean(elementary[order])

    return equations


def symmetry_actions(groups: tuple[tuple[int, ...], ...]) -> tuple[tuple[int, ...], ...]:
    """All permutations of the equal-multiplicity free-root label groups."""
    actions = [tuple(range(6))]
    for group in groups:
        next_actions = []
        for action in actions:
            for image in permutations(group):
                updated = list(action)
                for source, target in zip(group, image):
                    updated[source] = target
                next_actions.append(tuple(updated))
        actions = next_actions
    return tuple(actions)


def canonical_assignments(
    groups: tuple[tuple[int, ...], ...],
) -> tuple[tuple[int, ...], ...]:
    actions = symmetry_actions(groups)
    representatives = set()
    for assignment in product(range(6), repeat=4):
        representatives.add(
            min(tuple(action[label] for label in assignment) for action in actions)
        )
    return tuple(sorted(representatives))


def verify_one_certificate(
    equations: dict[tuple[int, int], Poly],
    witnesses: tuple[int, ...],
    terms: list[list[int]],
) -> int:
    """Check the sparse identity sum Q_i F_i = 1 and return term count."""
    if len(witnesses) != 4 or any(not 0 <= label < 6 for label in witnesses):
        raise ValueError(f"invalid witness tuple {witnesses}")

    generators = [
        equations[witnesses[index], 20 - order]
        for index, order in enumerate(ORDERS)
    ]
    generator_degrees = [degree(generator) for generator in generators]
    if any(d < 0 for d in generator_degrees):
        raise AssertionError(f"zero generator for witnesses {witnesses}")

    result: Poly = {}
    for term in terms:
        if len(term) != 5:
            raise ValueError(f"malformed certificate term {term}")
        generator_index, a, b, c, coefficient = term
        if not 0 <= generator_index < 4:
            raise ValueError(f"bad generator index in {term}")
        if min(a, b, c) < 0 or not 1 <= coefficient < PRIME:
            raise ValueError(f"bad monomial or coefficient in {term}")
        multiplier_exponent = (a, b, c)
        if degree(generators[generator_index]) + a + b + c > DEGREE_BOUND:
            raise AssertionError(f"certificate exceeds degree bound: {term}")

        for exponent, value in generators[generator_index].items():
            shifted = tuple(exponent[i] + multiplier_exponent[i] for i in range(3))
            result[shifted] = (
                result.get(shifted, 0) + coefficient * value
            ) % PRIME

    result = clean(result)
    if result != {EXP_ZERO: 1}:
        raise AssertionError(
            f"Bezout identity failed for witnesses {witnesses}: {result}"
        )
    return len(terms)


def verify_certificate_file(path: Path | None = None, verbose: bool = True) -> dict[str, int]:
    if path is None:
        path = Path(__file__).with_name(
            "degree20_six_root_111566_bezout_certificates.json"
        )
    data = json.loads(path.read_text(encoding="utf-8"))

    if data.get("schema") != "casas-alvero-degree20-six-root-111566-bezout-v1":
        raise ValueError("unrecognized certificate schema")
    if data.get("prime") != PRIME:
        raise ValueError("wrong certificate prime")
    if data.get("total_degree_bound") != DEGREE_BOUND:
        raise ValueError("wrong certificate degree bound")
    if data.get("generator_order") != list(ORDERS):
        raise ValueError("wrong Hasse generator order")
    if data.get("chart_count") != len(EXPECTED_CHARTS):
        raise ValueError("wrong chart count")

    total_certificates = 0
    total_terms = 0
    max_terms = 0

    for chart_index, (expected_m, expected_groups, expected_count) in enumerate(
        EXPECTED_CHARTS
    ):
        chart = data["charts"][chart_index]
        if tuple(chart["multiplicities"]) != expected_m:
            raise AssertionError(f"wrong multiplicities in chart {chart_index}")
        groups = tuple(tuple(group) for group in chart["symmetry_roots"])
        if groups != expected_groups:
            raise AssertionError(f"wrong symmetry group in chart {chart_index}")
        if chart.get("raw_assignments") != 6**4:
            raise AssertionError(f"wrong raw assignment count in chart {chart_index}")
        if chart.get("degree_bound") != DEGREE_BOUND:
            raise AssertionError(f"wrong degree bound in chart {chart_index}")

        representatives = canonical_assignments(expected_groups)
        certificates = chart["certificates"]
        if len(representatives) != expected_count or len(certificates) != expected_count:
            raise AssertionError(f"wrong orbit count in chart {chart_index}")

        actual_witnesses = tuple(tuple(item["witnesses"]) for item in certificates)
        if actual_witnesses != representatives:
            raise AssertionError(
                f"certificate witness coverage/order mismatch in chart {chart_index}"
            )

        equations = root_difference_equations(expected_m)
        chart_terms = 0
        chart_max_terms = 0
        for item in certificates:
            count = verify_one_certificate(
                equations,
                tuple(item["witnesses"]),
                item["terms"],
            )
            chart_terms += count
            chart_max_terms = max(chart_max_terms, count)

        total_certificates += len(certificates)
        total_terms += chart_terms
        max_terms = max(max_terms, chart_max_terms)
        if verbose:
            print(
                f"chart {chart_index}: verified {len(certificates)} identities; "
                f"{chart_terms} sparse terms; largest certificate {chart_max_terms}"
            )

    if total_certificates != 2848:
        raise AssertionError(f"expected 2848 certificates, found {total_certificates}")
    if data.get("total_unit_ideal_certificates") != total_certificates:
        raise AssertionError("certificate header total does not match payload")

    result = {
        "certificates": total_certificates,
        "sparse_terms": total_terms,
        "max_terms_per_certificate": max_terms,
    }
    if verbose:
        print(
            "PASS: verified 2,848 explicit degree-at-most-5 Bezout identities "
            "over F_5[x,y,z] using only Python's standard library."
        )
    return result


if __name__ == "__main__":
    verify_certificate_file()
