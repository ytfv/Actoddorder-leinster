#!/usr/bin/env python3
"""SymPy-free sparse Buchberger audit of three degree-20 six-root profiles.

This file reconstructs the Hasse root-difference equations and runs
Buchberger's algorithm directly over F_19 in sparse dictionaries. It checks
all four centroid/minimum-valuation charts and all symmetry-reduced witness
assignments for profiles (6,6,2,2,2,2), (4,4,4,4,2,2), and (4,4,3,3,3,3).
"""
from __future__ import annotations

from collections import deque
from itertools import permutations, product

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


def is_unit_ideal(
    generators: tuple[Polynomial, ...], max_pairs: int = 10_000
) -> tuple[bool, int, int]:
    """Buchberger with the product criterion; return unit, basis size, pairs."""
    basis: list[Polynomial] = []
    for generator in generators:
        remainder = make_monic(reduce_by_basis(generator, basis))
        if not remainder:
            continue
        leading = leading_term(remainder)
        assert leading is not None
        if leading[0] == ZERO_MONOMIAL:
            return True, len(basis), 0
        basis.append(remainder)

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
        remainder = reduce_by_basis(
            s_polynomial(basis[left_index], basis[right_index]), basis
        )
        remainder = make_monic(remainder)
        if not remainder:
            continue
        leading = leading_term(remainder)
        assert leading is not None
        if leading[0] == ZERO_MONOMIAL:
            return True, len(basis), processed_pairs
        new_index = len(basis)
        basis.append(remainder)
        for old_index in range(new_index):
            if not leading_monomials_coprime(basis[old_index], remainder):
                pairs.append((old_index, new_index))

    is_unit = any(
        leading_term(poly)[0] == ZERO_MONOMIAL
        for poly in basis
        if leading_term(poly) is not None
    )
    return is_unit, len(basis), processed_pairs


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


def check_configuration(index: int) -> dict[str, int | tuple[int, ...] | str]:
    profile, multiplicities, expected_count = PROFILE_CHARTS[index]
    equations = {
        (witness, degree): hasse_root_difference_equation(
            multiplicities, witness, degree
        )
        for witness in range(6)
        for degree in range(2, 6)
    }
    assignments = canonical_witness_assignments(multiplicities)
    statistics = [
        is_unit_ideal((
            equations[labels[0], 2],
            equations[labels[1], 3],
            equations[labels[2], 4],
            equations[labels[3], 5],
        ))
        for labels in assignments
    ]
    if len(assignments) != expected_count:
        raise AssertionError(
            f"{profile} chart {index % 4 + 1}: expected {expected_count} orbits, got {len(assignments)}"
        )
    if not all(result[0] for result in statistics):
        failures = [
            assignments[i]
            for i, result in enumerate(statistics)
            if not result[0]
        ]
        raise AssertionError(
            f"non-unit witness systems in {profile} chart {index % 4 + 1}: {failures}"
        )

    return {
        "profile": profile,
        "multiplicities": multiplicities,
        "orbit_representatives": len(assignments),
        "unit_ideals": sum(result[0] for result in statistics),
        "max_basis_size": max(result[1] for result in statistics),
        "max_processed_pairs": max(result[2] for result in statistics),
        "total_processed_pairs": sum(result[2] for result in statistics),
    }


def check_all() -> tuple[dict[str, int | tuple[int, ...] | str], ...]:
    results = []
    for index, (profile, multiplicities, _expected) in enumerate(PROFILE_CHARTS):
        result = check_configuration(index)
        result["chart"] = sum(
            1 for previous in results if previous["profile"] == profile
        ) + 1
        print(
            f"chart {profile}-{result['chart']}: "
            f"multiplicities={multiplicities}, "
            f"witness_orbits={result['orbit_representatives']}, "
            f"unit_ideals={result['unit_ideals']}, "
            f"max_basis_size={result['max_basis_size']}, "
            f"max_S_pairs={result['max_processed_pairs']}, "
            f"total_S_pairs={result['total_processed_pairs']}",
            flush=True,
        )
        results.append(result)

    for profile in ("662222", "444422", "443333"):
        family = [result for result in results if result["profile"] == profile]
        total = sum(int(result["unit_ideals"]) for result in family)
        if total != 1349:
            raise AssertionError(f"{profile}: expected 1349 unit ideals, got {total}")
    print("total unit-ideal checks:", sum(int(r["unit_ideals"]) for r in results))
    print("PASS: all 4047 independent sparse Buchberger ideals are unit ideals")
    return tuple(results)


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
    print("PASS: all 4047 independently implemented sparse Buchberger ideals are unit ideals")
