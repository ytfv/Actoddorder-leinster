#!/usr/bin/env python3
"""SymPy-free sparse Buchberger audit of three degree-20 six-root profiles.

This file reconstructs the Hasse root-difference equations and runs
Buchberger's algorithm directly over F_19 in sparse dictionaries. It checks
all four centroid/minimum-valuation charts and all symmetry-reduced witness
assignments for profiles (6,6,2,2,2,2), (4,4,4,4,2,2), and (4,4,3,3,3,3).
"""
from __future__ import annotations

import argparse
import json
from collections import deque
from itertools import permutations, product
from pathlib import Path

PRIME = 19
Monomial = tuple[int, int, int]
Polynomial = dict[Monomial, int]
ZERO_MONOMIAL: Monomial = (0, 0, 0)
ONE: Polynomial = {ZERO_MONOMIAL: 1}
X: Polynomial = {(1, 0, 0): 1}
Y: Polynomial = {(0, 1, 0): 1}
Z: Polynomial = {(0, 0, 1): 1}

# (multiplicities at roots 0,1,x,y,z,w; roots permutable by equal
# multiplicity; expected witness-orbit count).
PROFILE_CHARTS = (
    # Profile 6,6,2,2,2,2: all four centroid/minimum-valuation charts.
    ("662222", (6, 6, 2, 2, 2, 2), 151),
    ("662222", (6, 2, 6, 2, 2, 2), 371),
    ("662222", (2, 6, 6, 2, 2, 2), 371),
    ("662222", (2, 2, 6, 6, 2, 2), 456),
    # Profile 4,4,4,4,2,2.
    ("444422", (4, 4, 4, 4, 2, 2), 456),
    ("444422", (4, 2, 4, 4, 4, 2), 371),
    ("444422", (2, 4, 4, 4, 4, 2), 371),
    ("444422", (2, 2, 4, 4, 4, 4), 151),
    # Profile 4,4,3,3,3,3.
    ("443333", (4, 4, 3, 3, 3, 3), 151),
    ("443333", (4, 3, 4, 3, 3, 3), 371),
    ("443333", (3, 4, 4, 3, 3, 3), 371),
    ("443333", (3, 3, 4, 4, 3, 3), 456),
)


def add(left: Polynomial, right: Polynomial) -> Polynomial:
    """Add sparse polynomials over F_19."""
    result = dict(left)
    for monomial, coefficient in right.items():
        value = (result.get(monomial, 0) + coefficient) % PRIME
        if value:
            result[monomial] = value
        else:
            result.pop(monomial, None)
    return result


def scale(poly: Polynomial, scalar: int) -> Polynomial:
    scalar %= PRIME
    if scalar == 0:
        return {}
    return {
        monomial: coefficient * scalar % PRIME
        for monomial, coefficient in poly.items()
        if coefficient * scalar % PRIME
    }


def subtract(left: Polynomial, right: Polynomial) -> Polynomial:
    return add(left, scale(right, -1))


def multiply(left: Polynomial, right: Polynomial) -> Polynomial:
    """Multiply sparse polynomials, combining coefficients modulo 19."""
    result: Polynomial = {}
    for left_monomial, left_coefficient in left.items():
        for right_monomial, right_coefficient in right.items():
            monomial = tuple(
                a + b for a, b in zip(left_monomial, right_monomial)
            )
            value = (
                result.get(monomial, 0)
                + left_coefficient * right_coefficient
            ) % PRIME
            if value:
                result[monomial] = value
            else:
                result.pop(monomial, None)
    return result


def multiply_monomial(
    poly: Polynomial, monomial: Monomial, coefficient: int = 1
) -> Polynomial:
    """Multiply by one monomial term."""
    coefficient %= PRIME
    if coefficient == 0:
        return {}
    return {
        tuple(a + b for a, b in zip(old, monomial)):
            old_coefficient * coefficient % PRIME
        for old, old_coefficient in poly.items()
        if old_coefficient * coefficient % PRIME
    }


def grevlex_key(monomial: Monomial) -> tuple[int, int, int, int]:
    """Graded reverse lexicographic order, x > y > z."""
    return (
        sum(monomial),
        -monomial[2],
        -monomial[1],
        -monomial[0],
    )


def leading_term(poly: Polynomial) -> tuple[Monomial, int] | None:
    if not poly:
        return None
    monomial = max(poly, key=grevlex_key)
    return monomial, poly[monomial]


def make_monic(poly: Polynomial) -> Polynomial:
    if not poly:
        return {}
    leading = leading_term(poly)
    assert leading is not None
    return scale(poly, pow(leading[1], -1, PRIME))


def reduce_by_basis(poly: Polynomial, basis: list[Polynomial]) -> Polynomial:
    """Multivariate division by the ordered current basis."""
    work = dict(poly)
    remainder: Polynomial = {}
    while work:
        leading = leading_term(work)
        assert leading is not None
        monomial, coefficient = leading
        reducer = None
        for candidate in basis:
            candidate_leading = leading_term(candidate)
            assert candidate_leading is not None
            candidate_monomial, candidate_coefficient = candidate_leading
            if all(a >= b for a, b in zip(monomial, candidate_monomial)):
                reducer = (candidate, candidate_monomial, candidate_coefficient)
                break
        if reducer is None:
            remainder[monomial] = coefficient
            del work[monomial]
            continue
        candidate, candidate_monomial, candidate_coefficient = reducer
        quotient_monomial = tuple(
            a - b for a, b in zip(monomial, candidate_monomial)
        )
        quotient_coefficient = (
            coefficient * pow(candidate_coefficient, -1, PRIME)
        ) % PRIME
        work = subtract(
            work,
            multiply_monomial(
                candidate, quotient_monomial, quotient_coefficient
            ),
        )
    return remainder


def s_polynomial(left: Polynomial, right: Polynomial) -> Polynomial:
    left_leading = leading_term(left)
    right_leading = leading_term(right)
    assert left_leading is not None and right_leading is not None
    left_monomial, left_coefficient = left_leading
    right_monomial, right_coefficient = right_leading
    lcm = tuple(max(a, b) for a, b in zip(left_monomial, right_monomial))
    left_quotient = tuple(a - b for a, b in zip(lcm, left_monomial))
    right_quotient = tuple(a - b for a, b in zip(lcm, right_monomial))
    return subtract(
        multiply_monomial(
            left, left_quotient, pow(left_coefficient, -1, PRIME)
        ),
        multiply_monomial(
            right, right_quotient, pow(right_coefficient, -1, PRIME)
        ),
    )


def leading_monomials_coprime(left: Polynomial, right: Polynomial) -> bool:
    left_leading = leading_term(left)
    right_leading = leading_term(right)
    assert left_leading is not None and right_leading is not None
    left_monomial, _ = left_leading
    right_monomial, _ = right_leading
    return all(
        min(a, b) == 0 for a, b in zip(left_monomial, right_monomial)
    )


BezoutVector = tuple[Polynomial, Polynomial, Polynomial, Polynomial]


def vector_sub(left: BezoutVector, right: BezoutVector) -> BezoutVector:
    return tuple(subtract(a, b) for a, b in zip(left, right))


def vector_scale(vector: BezoutVector, scalar: int) -> BezoutVector:
    return tuple(scale(poly, scalar) for poly in vector)


def vector_multiply_monomial(
    vector: BezoutVector, monomial: Monomial, coefficient: int = 1
) -> BezoutVector:
    return tuple(
        multiply_monomial(poly, monomial, coefficient) for poly in vector
    )


def reduce_with_representation(
    target: Polynomial,
    target_representation: BezoutVector,
    basis: list[Polynomial],
    basis_representations: list[BezoutVector],
) -> tuple[Polynomial, BezoutVector]:
    """Return r and Q with r = sum Q_i*F_i, tracking every division step."""
    work = dict(target)
    remainder: Polynomial = {}
    representation = target_representation
    while work:
        leading = leading_term(work)
        assert leading is not None
        monomial, coefficient = leading
        reducer = None
        for candidate, candidate_representation in zip(
            basis, basis_representations
        ):
            candidate_leading = leading_term(candidate)
            assert candidate_leading is not None
            candidate_monomial, candidate_coefficient = candidate_leading
            if all(a >= b for a, b in zip(monomial, candidate_monomial)):
                reducer = (
                    candidate, candidate_representation,
                    candidate_monomial, candidate_coefficient,
                )
                break
        if reducer is None:
            remainder[monomial] = coefficient
            del work[monomial]
            continue

        candidate, candidate_representation, candidate_monomial, candidate_coefficient = reducer
        quotient_monomial = tuple(
            a - b for a, b in zip(monomial, candidate_monomial)
        )
        quotient_coefficient = (
            coefficient * pow(candidate_coefficient, -1, PRIME)
        ) % PRIME
        work = subtract(
            work,
            multiply_monomial(
                candidate, quotient_monomial, quotient_coefficient
            ),
        )
        representation = vector_sub(
            representation,
            vector_multiply_monomial(
                candidate_representation,
                quotient_monomial,
                quotient_coefficient,
            ),
        )
    return remainder, representation


def bezout_identity_holds(
    certificate: BezoutVector,
    generators: tuple[Polynomial, Polynomial, Polynomial, Polynomial],
) -> bool:
    total: Polynomial = {}
    for multiplier, generator in zip(certificate, generators):
        total = add(total, multiply(multiplier, generator))
    return total == ONE


def unit_bezout_certificate(
    generators: tuple[Polynomial, Polynomial, Polynomial, Polynomial],
    max_pairs: int = 10_000,
) -> tuple[BezoutVector | None, int, int]:
    """Buchberger with representations; produce Q_i with sum Q_i*F_i = 1."""
    basis: list[Polynomial] = []
    basis_representations: list[BezoutVector] = []

    for index, generator in enumerate(generators):
        initial = tuple(
            ONE if component == index else {} for component in range(4)
        )
        remainder, representation = reduce_with_representation(
            generator, initial, basis, basis_representations
        )
        if not remainder:
            continue
        leading = leading_term(remainder)
        assert leading is not None
        inverse = pow(leading[1], -1, PRIME)
        remainder = scale(remainder, inverse)
        representation = vector_scale(representation, inverse)
        if set(remainder) == {ZERO_MONOMIAL}:
            certificate = vector_scale(
                representation,
                pow(remainder[ZERO_MONOMIAL], -1, PRIME),
            )
            if not bezout_identity_holds(certificate, generators):
                raise AssertionError("tracked initial-reduction certificate is invalid")
            return certificate, len(basis), 0
        basis.append(remainder)
        basis_representations.append(representation)

    pairs = deque(
        (i, j)
        for j in range(len(basis))
        for i in range(j)
        if not leading_monomials_coprime(basis[i], basis[j])
    )
    processed_pairs = 0
    while pairs:
        left_index, right_index = pairs.popleft()
        processed_pairs += 1
        if processed_pairs > max_pairs:
            raise RuntimeError("Buchberger pair limit exceeded; no result claimed")

        left, right = basis[left_index], basis[right_index]
        left_rep = basis_representations[left_index]
        right_rep = basis_representations[right_index]
        left_leading = leading_term(left)
        right_leading = leading_term(right)
        assert left_leading is not None and right_leading is not None
        left_monomial, left_coefficient = left_leading
        right_monomial, right_coefficient = right_leading
        common_multiple = tuple(
            max(a, b) for a, b in zip(left_monomial, right_monomial)
        )
        left_quotient = tuple(
            a - b for a, b in zip(common_multiple, left_monomial)
        )
        right_quotient = tuple(
            a - b for a, b in zip(common_multiple, right_monomial)
        )
        left_inverse = pow(left_coefficient, -1, PRIME)
        right_inverse = pow(right_coefficient, -1, PRIME)

        s_polynomial = subtract(
            multiply_monomial(left, left_quotient, left_inverse),
            multiply_monomial(right, right_quotient, right_inverse),
        )
        s_representation = vector_sub(
            vector_multiply_monomial(left_rep, left_quotient, left_inverse),
            vector_multiply_monomial(right_rep, right_quotient, right_inverse),
        )
        remainder, representation = reduce_with_representation(
            s_polynomial, s_representation, basis, basis_representations
        )
        if not remainder:
            continue

        leading = leading_term(remainder)
        assert leading is not None
        inverse = pow(leading[1], -1, PRIME)
        remainder = scale(remainder, inverse)
        representation = vector_scale(representation, inverse)
        if set(remainder) == {ZERO_MONOMIAL}:
            certificate = vector_scale(
                representation,
                pow(remainder[ZERO_MONOMIAL], -1, PRIME),
            )
            if not bezout_identity_holds(certificate, generators):
                raise AssertionError("tracked Buchberger certificate is invalid")
            return certificate, len(basis), processed_pairs

        new_index = len(basis)
        basis.append(remainder)
        basis_representations.append(representation)
        for old_index in range(new_index):
            if not leading_monomials_coprime(basis[old_index], remainder):
                pairs.append((old_index, new_index))

    return None, len(basis), processed_pairs


def serialize_polynomial(poly: Polynomial) -> list[list[int]]:
    return [
        [x, y, z, coefficient]
        for (x, y, z), coefficient in sorted(poly.items())
    ]


def write_bezout_record(
    output,
    profile: str,
    chart: int,
    multiplicities: tuple[int, int, int, int, int, int],
    witnesses: tuple[int, int, int, int],
    certificate: BezoutVector,
) -> None:
    record = {
        "profile": profile,
        "chart": chart,
        "multiplicities": list(multiplicities),
        "witnesses_for_orders_18_17_16_15": list(witnesses),
        "q": [serialize_polynomial(poly) for poly in certificate],
    }
    output.write(json.dumps(record, separators=(",", ":")) + "\\n")


def root_coordinates(
    multiplicities: tuple[int, int, int, int, int, int]
) -> tuple[Polynomial, ...]:
    """Roots (0,1,x,y,z,w), reducing the weighted-centroid equation mod 19."""
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("expected six positive multiplicities summing to 20")
    if any(not 0 < multiplicity <= 15 for multiplicity in multiplicities):
        raise ValueError("each six-root multiplicity must be at most 15")

    _, m1, m2, m3, m4, m5 = multiplicities
    inverse = pow(m5, -1, PRIME)
    last_root = add(
        add(
            add(scale(ONE, -m1 * inverse), scale(X, -m2 * inverse)),
            scale(Y, -m3 * inverse),
        ),
        scale(Z, -m4 * inverse),
    )
    return ({}, ONE, X, Y, Z, last_root)


def hasse_root_difference_equation(
    multiplicities: tuple[int, int, int, int, int, int],
    witness: int,
    elementary_degree: int,
) -> Polynomial:
    """Compute e_q(Delta_witness), q=20-Hasse-order, over F_19."""
    if not 0 <= witness < 6:
        raise ValueError("witness label must be in range(6)")
    if not 1 <= elementary_degree <= 5:
        raise ValueError("elementary degree must be in 1,...,5")

    roots = root_coordinates(multiplicities)
    elementary = [ONE] + [{} for _ in range(elementary_degree)]
    for other in range(6):
        if other == witness:
            continue
        difference = subtract(roots[witness], roots[other])
        for _ in range(multiplicities[other]):
            for degree in range(elementary_degree, 0, -1):
                elementary[degree] = add(
                    elementary[degree],
                    multiply(difference, elementary[degree - 1]),
                )
    return elementary[elementary_degree]


def canonical_witness_assignments(
    multiplicities: tuple[int, int, int, int, int, int]
) -> tuple[tuple[int, int, int, int], ...]:
    """Represent assignments modulo permutations of equal-multiplicity free roots."""
    actions = []
    for permutation in permutations(range(2, 6)):
        if all(
            multiplicities[index] == multiplicities[permutation[index - 2]]
            for index in range(2, 6)
        ):
            action = {root: root for root in range(6)}
            action.update(dict(zip(range(2, 6), permutation)))
            actions.append(action)
    if not actions:
        raise AssertionError("the identity must belong to the stabilizer")
    return tuple(sorted({
        min(tuple(action[label] for label in assignment) for action in actions)
        for assignment in product(range(6), repeat=4)
    }))


def check_configuration(
    index: int, output=None
) -> dict[str, int | tuple[int, ...] | str]:
    profile, multiplicities, expected_count = PROFILE_CHARTS[index]
    equations = {
        (witness, degree): hasse_root_difference_equation(
            multiplicities, witness, degree
        )
        for witness in range(6)
        for degree in range(2, 6)
    }
    assignments = canonical_witness_assignments(multiplicities)
    basis_sizes = []
    pair_counts = []
    for labels in assignments:
        generators = (
            equations[labels[0], 2],
            equations[labels[1], 3],
            equations[labels[2], 4],
            equations[labels[3], 5],
        )
        certificate, basis_size, pair_count = unit_bezout_certificate(generators)
        if certificate is None:
            raise AssertionError(
                f"non-unit witness system in {profile} chart "
                f"{index % 4 + 1}: {labels}"
            )
        if not bezout_identity_holds(certificate, generators):
            raise AssertionError(
                f"invalid Bezout identity in {profile} chart "
                f"{index % 4 + 1}: {labels}"
            )
        if output is not None:
            write_bezout_record(
                output, profile, index % 4 + 1, multiplicities, labels, certificate
            )
        basis_sizes.append(basis_size)
        pair_counts.append(pair_count)

    if len(assignments) != expected_count:
        raise AssertionError(
            f"{profile} chart {index % 4 + 1}: expected {expected_count} "
            f"orbits, got {len(assignments)}"
        )

    return {
        "profile": profile,
        "multiplicities": multiplicities,
        "orbit_representatives": len(assignments),
        "unit_ideals": len(assignments),
        "max_basis_size": max(basis_sizes),
        "max_processed_pairs": max(pair_counts),
        "total_processed_pairs": sum(pair_counts),
    }


def check_all(certificates_path: Path | None = None) -> tuple[dict[str, int | tuple[int, ...] | str], ...]:
    results = []
    output = None
    if certificates_path is not None:
        certificates_path.parent.mkdir(parents=True, exist_ok=True)
        output = certificates_path.open("w", encoding="utf-8")
    try:
        for index, (profile, multiplicities, _expected) in enumerate(PROFILE_CHARTS):
            result = check_configuration(index, output=output)
            result["chart"] = sum(
                1 for previous in results if previous["profile"] == profile
            ) + 1
            print(
                f"chart {profile}-{result['chart']}: "
                f"multiplicities={multiplicities}, "
                f"witness_orbits={result['orbit_representatives']}, "
                f"verified_bezout_identities={result['unit_ideals']}, "
                f"max_basis_size={result['max_basis_size']}, "
                f"max_S_pairs={result['max_processed_pairs']}, "
                f"total_S_pairs={result['total_processed_pairs']}",
                flush=True,
            )
            if output is not None:
                output.flush()
            results.append(result)
    finally:
        if output is not None:
            output.close()

    for profile in ("662222", "444422", "443333"):
        family = [result for result in results if result["profile"] == profile]
        total = sum(int(result["unit_ideals"]) for result in family)
        if total != 1349:
            raise AssertionError(f"{profile}: expected 1349 certificates, got {total}")
    total_certificates = sum(int(r["unit_ideals"]) for r in results)
    if total_certificates != 4047:
        raise AssertionError(f"expected 4047 certificates, got {total_certificates}")
    print("total verified Bezout identities:", total_certificates)
    print("PASS: all 4047 finite-field systems have explicit checked Bezout identities")
    return tuple(results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--certificates",
        type=Path,
        help="optional JSONL output containing every explicit Bezout identity",
    )
    args = parser.parse_args()
    results = check_all(args.certificates)
    for index, result in enumerate(results):
        print(
            f"chart {index}: multiplicities={result['multiplicities']}, "
            f"witness_orbits={result['orbit_representatives']}, "
            f"verified_bezout_identities={result['unit_ideals']}, "
            f"max_basis_size={result['max_basis_size']}, "
            f"max_S_pairs={result['max_processed_pairs']}, "
            f"total_S_pairs={result['total_processed_pairs']}"
        )
    print("total verified Bezout identities:", sum(r["unit_ideals"] for r in results))
