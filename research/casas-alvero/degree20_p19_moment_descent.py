#!/usr/bin/env python3
"""Exact arithmetic checks for the prime-plus-one p-adic moment descent.

This verifies the Newton recurrence used in the proof note.  It is a
regression checker for the displayed identities, not a proof of the valuation
or algebraic-specialisation arguments.
"""
from __future__ import annotations

from fractions import Fraction
from math import comb, prod


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
SAMPLE_T = (-3, -1, 0, 1, 2)
SAMPLE_MOMENTS = (-7, -1, 0, 2, 8)


def elementary_from_power_sums(power_sums: list[Fraction]) -> list[Fraction]:
    """Return e_0,...,e_q from p_1,...,p_q using Newton's identities."""
    if not power_sums or power_sums[0] != 0:
        raise ValueError("power_sums[0] is an unused zero sentinel")
    elementary = [Fraction(1)]
    for degree in range(1, len(power_sums)):
        numerator = sum(
            Fraction((-1) ** (order - 1))
            * elementary[degree - order]
            * power_sums[order]
            for order in range(1, degree + 1)
        )
        elementary.append(numerator / degree)
    return elementary


def check_newton_step(prime: int, q: int, t: int, moment_q: int) -> None:
    """Check the exact Newton step assuming mu_1,...,mu_(q-1) are zero."""
    degree = prime + 1
    power_sums = [Fraction(0)] * (q + 1)
    for order in range(1, q):
        power_sums[order] = Fraction(degree * t**order)
    power_sums[q] = Fraction(degree * t**q + (-1) ** q * moment_q)

    elementary = elementary_from_power_sums(power_sums)
    for order in range(q):
        assert elementary[order] == comb(degree, order) * t**order
    assert q * elementary[q] == q * comb(degree, q) * t**q - moment_q


def determinant_mod(matrix: list[list[int]], prime: int) -> int:
    """Compute a square determinant over F_prime by Gaussian elimination."""
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("matrix must be square")
    rows = [[entry % prime for entry in row] for row in matrix]
    determinant = 1
    for column in range(size):
        pivot = next(
            (row for row in range(column, size) if rows[row][column] != 0),
            None,
        )
        if pivot is None:
            return 0
        if pivot != column:
            rows[column], rows[pivot] = rows[pivot], rows[column]
            determinant = -determinant
        pivot_value = rows[column][column]
        determinant = determinant * pivot_value % prime
        inverse = pow(pivot_value, -1, prime)
        for row in range(column + 1, size):
            factor = rows[row][column] * inverse % prime
            if factor:
                for j in range(column, size):
                    rows[row][j] = (
                        rows[row][j] - factor * rows[column][j]
                    ) % prime
    return determinant % prime


def check_vandermonde(prime: int) -> None:
    """Check det(c_j^r) = prod(c_j) prod_{i<j}(c_j-c_i) in F_p."""
    for size in range(1, prime):
        residues = list(range(1, size + 1))
        matrix = [
            [pow(value, row, prime) for value in residues]
            for row in range(1, size + 1)
        ]
        expected = prod(residues) * prod(
            residues[j] - residues[i]
            for i in range(size)
            for j in range(i + 1, size)
        )
        determinant = determinant_mod(matrix, prime)
        assert determinant == expected % prime
        assert determinant != 0


def check_frobenius_moment(prime: int) -> None:
    """Check sum m_i*a_i^p = (sum m_i*a_i)^p on sample F_p data."""
    samples = (
        ((1, 2, 3), (4, 5, 6)),
        ((2, 7, 11, 3), (1, 8, 2, 5)),
        ((prime - 1, 4, 9), (prime - 2, 3, 1)),
    )
    for weights, roots in samples:
        lhs = sum(
            (weight % prime) * pow(root % prime, prime, prime)
            for weight, root in zip(weights, roots)
        ) % prime
        first_moment = sum(
            (weight % prime) * (root % prime)
            for weight, root in zip(weights, roots)
        ) % prime
        rhs = pow(first_moment, prime, prime)
        assert lhs == rhs


def check_prime(prime: int) -> int:
    """Check every Newton step used by the degree-(p+1) argument."""
    if prime < 2:
        raise ValueError("prime must be at least 2")
    cases = 0
    for q in range(2, prime):
        assert comb(prime + 1, q) % prime == 0
        for t in SAMPLE_T:
            for moment_q in SAMPLE_MOMENTS:
                check_newton_step(prime, q, t, moment_q)
                cases += 1
    check_vandermonde(prime)
    check_frobenius_moment(prime)
    # A positive sum of multiples of p, bounded by p+1, must be p.
    possible_positive_cluster_masses = [
        mass for mass in range(1, prime + 2) if mass % prime == 0
    ]
    assert possible_positive_cluster_masses == [prime]
    return cases


def main() -> None:
    total = 0
    for prime in PRIMES:
        cases = check_prime(prime)
        total += cases
        print(
            f"p={prime}: {cases} exact Newton samples; "
            "binomial, Frobenius, Vandermonde and cluster checks passed"
        )
    print("total exact Newton samples:", total)


if __name__ == "__main__":
    main()
