#!/usr/bin/env python3
"""Exact-rational audit of the selected-root tensor observability matrix.

Requires SymPy 1.14.0. This is a rank stress test, not a CA example:
the selected witness product is deliberately nonzero at k=1.
"""
from __future__ import annotations

import sympy as sp


def linear_product_coefficients(values: list[sp.Expr]) -> list[sp.Expr]:
    """Coefficients, low degree first, of product (1 + value*z)."""
    coeffs: list[sp.Expr] = [sp.Integer(1)]
    for value in values:
        updated = [sp.Integer(0)] * (len(coeffs) + 1)
        for j, coeff in enumerate(coeffs):
            updated[j] += coeff
            updated[j + 1] += value * coeff
        coeffs = updated
    return coeffs


def root_transition(
    roots: list[sp.Expr],
    multiplicities: list[int],
    root_index: int,
    k: int,
) -> sp.Matrix:
    """The d x d companion matrix for the root-indexed coefficient sequence."""
    differences = [
        roots[root_index] - roots[j]
        for j in range(len(roots))
        if j != root_index
    ]
    weights = [
        multiplicities[j]
        for j in range(len(roots))
        if j != root_index
    ]
    d = len(differences)
    if d == 0:
        raise ValueError("At least two distinct roots are required.")

    a = linear_product_coefficients(differences)
    b = [sp.Integer(0)] * d
    for u, (difference, weight) in enumerate(zip(differences, weights)):
        remaining = differences[:u] + differences[u + 1 :]
        p = linear_product_coefficients(remaining)
        for j in range(d):
            b[j] += weight * difference * p[j]

    matrix = sp.zeros(d, d)
    for j in range(d):
        matrix[0, j] = sp.cancel(
            (b[j] - (k - j) * a[j + 1]) / (k + 1)
        )
    for row in range(1, d):
        matrix[row, row - 1] = 1
    return matrix


def direct_reverse_taylor_coefficients(
    roots: list[sp.Expr],
    multiplicities: list[int],
    root_index: int,
) -> list[sp.Expr]:
    """Exact coefficients of product (1+(a_i-a_j)z)^m_j."""
    differences = [
        roots[root_index] - roots[j]
        for j in range(len(roots))
        if j != root_index
    ]
    weights = [
        multiplicities[j]
        for j in range(len(roots))
        if j != root_index
    ]
    coeffs: list[sp.Expr] = [sp.Integer(1)]
    for difference, weight in zip(differences, weights):
        factor = linear_product_coefficients([difference] * weight)
        updated = [sp.Integer(0)] * (len(coeffs) + len(factor) - 1)
        for j, left in enumerate(coeffs):
            for ell, right in enumerate(factor):
                updated[j + ell] += left * right
        coeffs = updated
    return coeffs


def tensor_transition(
    roots: list[sp.Expr],
    multiplicities: list[int],
    selected: list[int],
    k: int,
) -> sp.Matrix:
    matrix = sp.Matrix([[sp.Integer(1)]])
    for i in selected:
        matrix = sp.kronecker_product(
            matrix, root_transition(roots, multiplicities, i, k)
        )
    return matrix


def observability_matrix(
    roots: list[sp.Expr],
    multiplicities: list[int],
    selected: list[int],
    base_k: int = 0,
) -> sp.Matrix:
    d = len(roots) - 1
    dimension = d ** len(selected)
    output = sp.zeros(1, dimension)
    output[0, 0] = 1
    product = sp.eye(dimension)
    rows: list[sp.Matrix] = []
    for j in range(dimension):
        rows.append(output * product)
        product = tensor_transition(
            roots, multiplicities, selected, base_k + j
        ) * product
    return sp.Matrix.vstack(*rows)


def main() -> None:
    if sp.__version__ != "1.14.0":
        raise RuntimeError(
            f"Expected pinned SymPy 1.14.0, found {sp.__version__}"
        )

    # The convex hull is the real segment [-2,4]; 0 and 1 are interior.
    roots = [sp.Integer(x) for x in (-2, 0, 1, 2, 4)]
    multiplicities = [3, 2, 2, 2, 2]
    selected = [1, 2]

    d = len(roots) - 1
    t = len(selected)
    dimension = d ** t
    degree = sum(multiplicities)
    maximum_multiplicity = max(multiplicities)
    deficiency = degree - maximum_multiplicity

    sequences = {
        i: direct_reverse_taylor_coefficients(roots, multiplicities, i)
        for i in selected
    }

    # Independently check all recurrence updates of the chosen sequences.
    for i in selected:
        sequence = sequences[i]
        for k in range(len(sequence) - 1):
            state = sp.Matrix(
                [
                    sequence[k - j] if k >= j else sp.Integer(0)
                    for j in range(d)
                ]
            )
            next_state = sp.Matrix(
                [
                    sequence[k + 1 - j]
                    if k + 1 - j >= 0
                    else sp.Integer(0)
                    for j in range(d)
                ]
            )
            assert (
                root_transition(roots, multiplicities, i, k) * state
                == next_state
            )

    # Y_1 is nonzero, so this is explicitly not a Casas-Alvero example.
    y1 = sp.prod(sequences[i][1] for i in selected)
    assert y1 == -24

    observation = observability_matrix(
        roots, multiplicities, selected, base_k=0
    )
    determinant = sp.factor(observation.det())
    assert observation.shape == (dimension, dimension)
    assert observation.rank() == dimension
    assert determinant == sp.Rational(
        -17976915640455343024101774534775791505302922335164001196355832641167395636933897569839362765697843200000,
        23521211623,
    )

    print(f"SymPy: {sp.__version__}")
    print(f"r={len(roots)}, t={t}, d={d}, D={dimension}")
    print(f"degree={degree}, M={maximum_multiplicity}, delta={deficiency}")
    print(f"selected witness product Y_1={y1}")
    print(f"observability rank={observation.rank()}")
    print(f"observability determinant={determinant}")
    print("All exact recurrence and determinant checks passed.")


if __name__ == "__main__":
    main()
