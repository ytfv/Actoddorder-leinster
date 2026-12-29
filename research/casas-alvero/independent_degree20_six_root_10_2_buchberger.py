#!/usr/bin/env python3
"""Independent sparse-polynomial Buchberger audit of the (10,2,2,2,2,2) slice.

This deliberately does not import SymPy or call an external CAS.  It builds
the Hasse root-difference equations in F_19[x,y,z] using sparse dictionaries,
then runs Buchberger's algorithm with the relatively-prime-leading-monomial
criterion.  The calculation is independent of the SymPy Groebner engine used
by degree20_six_root_10_2_profile.py.

The prime-field calculation is only the algebraic part of the profile
exclusion.  The characteristic-zero descent and minimum-valuation argument
are documented in attack-10-six-root-10-2-profile.md.
"""
from __future__ import annotations

from collections import deque
from itertools import permutations, product
from typing import TypeAlias

PRIME = 19
ZERO_MONOMIAL = (0, 0, 0)
Monomial: TypeAlias = tuple[int, int, int]
Polynomial: TypeAlias = dict[Monomial, int]

ONE: Polynomial = {ZERO_MONOMIAL: 1}
X: Polynomial = {(1, 0, 0): 1}
Y: Polynomial = {(0, 1, 0): 1}
Z: Polynomial = {(0, 0, 1): 1}
VARIABLES = (X, Y, Z)

# Entries are (multiplicities on roots (0,1,x,y,z,w), roots 2..5
# that may be permuted, expected number of witness orbits).
CONFIGURATIONS = (
    ((10, 2, 2, 2, 2, 2), (2, 3, 4, 5), 151),
    ((2, 10, 2, 2, 2, 2), (2, 3, 4, 5), 151),
    ((2, 2, 10, 2, 2, 2), (3, 4, 5), 371),
)


def add(left: Polynomial, right: Polynomial) -> Polynomial:
    """Add two sparse polynomials over F_19."""
    result = dict(left)
    for monomial, coefficient in right.items():
        value = (result.get(monomial, 0) + coefficient) % PRIME
        if value:
            result[monomial] = value
        else:
            result.pop(monomial, None)
    return result


def negate(poly: Polynomial) -> Polynomial:
    return {
        monomial: (-coefficient) % PRIME
        for monomial, coefficient in poly.items()
        if coefficient % PRIME
    }


def subtract(left: Polynomial, right: Polynomial) -> Polynomial:
    return add(left, negate(right))


def scale(poly: Polynomial, scalar: int) -> Polynomial:
    scalar %= PRIME
    if scalar == 0:
        return {}
    return {
        monomial: coefficient * scalar % PRIME
        for monomial, coefficient in poly.items()
        if coefficient * scalar % PRIME
    }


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
    """Multiply by one term."""
    result = {}
    for old_monomial, old_coefficient in poly.items():
        new_monomial = tuple(
            a + b for a, b in zip(old_monomial, monomial)
        )
        value = old_coefficient * coefficient % PRIME
        if value:
            result[new_monomial] = value
    return result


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
    _, coefficient = leading_term(poly)  # type: ignore[misc]
    return scale(poly, pow(coefficient, -1, PRIME))


def reduce_by_basis(poly: Polynomial, basis: list[Polynomial]) -> Polynomial:
    """Multivariate division by the ordered list of current basis elements."""
    work = dict(poly)
    remainder: Polynomial = {}
    while work:
        term = leading_term(work)
        assert term is not None
        monomial, coefficient = term
        reducer = None
        for candidate in basis:
            candidate_term = leading_term(candidate)
            assert candidate_term is not None
            candidate_monomial, candidate_coefficient = candidate_term
            if all(a >= b for a, b in zip(monomial, candidate_monomial)):
                reducer = (
                    candidate,
                    candidate_monomial,
                    candidate_coefficient,
                )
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
    left_term = leading_term(left)
    right_term = leading_term(right)
    assert left_term is not None and right_term is not None
    left_monomial, left_coefficient = left_term
    right_monomial, right_coefficient = right_term
    lcm = tuple(max(a, b) for a, b in zip(left_monomial, right_monomial))
    left_quotient = tuple(
        a - b for a, b in zip(lcm, left_monomial)
    )
    right_quotient = tuple(
        a - b for a, b in zip(lcm, right_monomial)
    )
    return subtract(
        multiply_monomial(
            left, left_quotient, pow(left_coefficient, -1, PRIME)
        ),
        multiply_monomial(
            right, right_quotient, pow(right_coefficient, -1, PRIME)
        ),
    )


def leading_monomials_coprime(
    left: Polynomial, right: Polynomial
) -> bool:
    left_term = leading_term(left)
    right_term = leading_term(right)
    assert left_term is not None and right_term is not None
    left_monomial, _ = left_term
    right_monomial, _ = right_term
    return all(
        min(left_exponent, right_exponent) == 0
        for left_exponent, right_exponent
        in zip(left_monomial, right_monomial)
    )


def is_unit_ideal(
    generators: tuple[Polynomial, ...], max_pairs: int = 10_000
) -> tuple[bool, int, int]:
    """Return (unit_ideal, final_basis_size, processed_S_pairs).

    A constant nonzero polynomial is normalized to 1.  The only omitted
    Buchberger pairs are those with relatively prime leading monomials,
    for which the product criterion guarantees a zero remainder.
    """
    basis: list[Polynomial] = []
    for generator in generators:
        remainder = reduce_by_basis(generator, basis)
        if not remainder:
            continue
        remainder = make_monic(remainder)
        term = leading_term(remainder)
        assert term is not None
        if term[0] == ZERO_MONOMIAL:
            return True, len(basis), 0
        basis.append(remainder)

    pairs = deque()
    for right_index in range(len(basis)):
        for left_index in range(right_index):
            if not leading_monomials_coprime(
                basis[left_index], basis[right_index]
            ):
                pairs.append((left_index, right_index))

    processed_pairs = 0
    while pairs:
        left_index, right_index = pairs.popleft()
        processed_pairs += 1
        if processed_pairs > max_pairs:
            raise RuntimeError(
                "Buchberger pair limit exceeded; no exclusion recorded"
            )
        remainder = reduce_by_basis(
            s_polynomial(
                basis[left_index], basis[right_index]
            ),
            basis,
        )
        if not remainder:
            continue
        remainder = make_monic(remainder)
        term = leading_term(remainder)
        assert term is not None
        if term[0] == ZERO_MONOMIAL:
            return True, len(basis), processed_pairs

        new_index = len(basis)
        basis.append(remainder)
        for old_index in range(new_index):
            if not leading_monomials_coprime(
                basis[old_index], remainder
            ):
                pairs.append((old_index, new_index))

    unit = any(
        leading_term(poly)[0] == ZERO_MONOMIAL  # type: ignore[index]
        for poly in basis
    )
    return unit, len(basis), processed_pairs


def root_coordinates(
    multiplicities: tuple[int, int, int, int, int, int]
) -> tuple[Polynomial, ...]:
    """Represent roots as (0,1,x,y,z,w) using the weighted centroid."""
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("expected six positive multiplicities summing to 20")
    if any(not 0 < multiplicity <= 15 for multiplicity in multiplicities):
        raise ValueError("each six-root multiplicity must be at most 15")

    _, m1, m2, m3, m4, m5 = multiplicities
    inverse = pow(m5, -1, PRIME)
    last_root = add(
        add(
            add(
                scale(ONE, -m1 * inverse),
                scale(X, -m2 * inverse),
            ),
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
    """Compute e_q(Delta_witness), where q = 20 - Hasse order."""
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
    stabilizer_roots: tuple[int, ...]
) -> tuple[tuple[int, int, int, int], ...]:
    """One tuple per orbit under equal-multiplicity root permutations."""
    actions = []
    for permutation in permutations(stabilizer_roots):
        action = {root: root for root in range(6)}
        action.update(dict(zip(stabilizer_roots, permutation)))
        actions.append(action)
    representatives = {
        min(
            tuple(action[label] for label in assignment)
            for action in actions
        )
        for assignment in product(range(6), repeat=4)
    }
    return tuple(sorted(representatives))


def check_configuration(index: int) -> dict[str, int | tuple[int, ...]]:
    multiplicities, stabilizer_roots, expected_count = CONFIGURATIONS[index]
    equations = {
        (witness, degree): hasse_root_difference_equation(
            multiplicities, witness, degree
        )
        for witness in range(6)
        for degree in range(2, 6)
    }
    assignments = canonical_witness_assignments(stabilizer_roots)
    statistics = [
        is_unit_ideal(
            (
                equations[assignments_row[0], 2],
                equations[assignments_row[1], 3],
                equations[assignments_row[2], 4],
                equations[assignments_row[3], 5],
            )
        )
        for assignments_row in assignments
    ]
    if len(assignments) != expected_count:
        raise AssertionError(
            f"chart {index}: expected {expected_count} orbits, got {len(assignments)}"
        )
    if not all(result[0] for result in statistics):
        failures = [
            assignments[i]
            for i, result in enumerate(statistics)
            if not result[0]
        ]
        raise AssertionError(f"non-unit witness systems in chart {index}: {failures}")

    return {
        "multiplicities": multiplicities,
        "orbit_representatives": len(assignments),
        "unit_ideals": sum(result[0] for result in statistics),
        "max_basis_size": max(result[1] for result in statistics),
        "max_processed_pairs": max(result[2] for result in statistics),
        "total_processed_pairs": sum(result[2] for result in statistics),
    }


def check_all() -> tuple[dict[str, int | tuple[int, ...]], ...]:
    return tuple(check_configuration(index) for index in range(len(CONFIGURATIONS)))


if __name__ == "__main__":
    results = check_all()
    for index, result in enumerate(results):
        print(
            f"chart {index}: multiplicities={result['multiplicities']}, "
            f"witness_orbits={result['orbit_representatives']}, "
            f"unit_ideals={result['unit_ideals']}, "
            f"max_basis_size={result['max_basis_size']}, "
            f"max_S_pairs={result['max_processed_pairs']}, "
            f"total_S_pairs={result['total_processed_pairs']}"
        )
    print("total unit-ideal checks:", sum(r["unit_ideals"] for r in results))
