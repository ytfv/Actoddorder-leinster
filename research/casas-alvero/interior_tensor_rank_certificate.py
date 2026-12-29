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

    # Check the exact common-binary-form shear action between two roots.
    def shear_matrix(total_degree: int, shift: sp.Expr) -> sp.Matrix:
        return sp.Matrix([
            [
                sp.binomial(total_degree - j, k - j) * shift ** (k - j)
                if j <= k else sp.Integer(0)
                for j in range(total_degree + 1)
            ]
            for k in range(total_degree + 1)
        ])

    shift_d, shift_e = sp.symbols("shift_d shift_e")
    shear_d = shear_matrix(degree, shift_d)
    shear_e = shear_matrix(degree, shift_e)
    assert sp.simplify(
        shear_d * shear_e - shear_matrix(degree, shift_d + shift_e)
    ) == sp.zeros(degree + 1)

    anchor_a, anchor_b = selected
    assert roots[anchor_a] != roots[anchor_b]
    shift = roots[anchor_b] - roots[anchor_a]
    coeff_a = sp.Matrix([
        sequences[anchor_a][k] if k < len(sequences[anchor_a]) else 0
        for k in range(degree + 1)
    ])
    coeff_b = sp.Matrix([
        sequences[anchor_b][k] if k < len(sequences[anchor_b]) else 0
        for k in range(degree + 1)
    ])
    assert shear_matrix(degree, shift) * coeff_a == coeff_b

    # Verify the one-boundary-root Appell reduction exactly.
    x = sp.Symbol("x")
    source_polynomial = sp.expand(
        sp.prod((x - root) ** multiplicity
                for root, multiplicity in zip(roots, multiplicities))
    )
    anchor_index = next(
        i for i, multiplicity in enumerate(multiplicities)
        if multiplicity == maximum_multiplicity
    )
    anchor = roots[anchor_index]
    shifted_polynomial = sp.expand(source_polynomial.subs(x, x + anchor))
    anchor_multiplicity = multiplicities[anchor_index]
    residual_degree = degree - anchor_multiplicity
    shifted_poly = sp.Poly(shifted_polynomial, x)

    b = [
        sp.cancel(
            shifted_poly.coeff_monomial(x ** (degree - j))
            / sp.binomial(degree, j)
        )
        for j in range(residual_degree + 1)
    ]
    assert b[0] == 1

    residual_factor = sp.expand(shifted_polynomial / x ** anchor_multiplicity)
    assert sp.expand(
        residual_factor
        - sum(
            sp.binomial(degree, j) * b[j] * x ** (residual_degree - j)
            for j in range(residual_degree + 1)
        )
    ) == 0

    # P_k is the normalized complementary Hasse derivative and forms
    # one Appell chain: P_(k+1)' = (k+1) P_k.
    for k in range(deficiency + 1):
        p_k = sp.expand(
            sum(sp.binomial(k, j) * b[j] * x ** (k - j)
                for j in range(k + 1))
        )
        normalized_derivative = sp.diff(
            shifted_polynomial, x, degree - k
        ) / sp.factorial(degree - k) / sp.binomial(degree, k)
        assert sp.expand(p_k - normalized_derivative) == 0
        assert sp.expand(p_k.subs(x, 0) - b[k]) == 0
        if k > 0:
            assert b[k] != 0
        if k < deficiency:
            p_next = sp.expand(
                sum(sp.binomial(k + 1, j) * b[j] * x ** (k + 1 - j)
                    for j in range(k + 2))
            )
            assert sp.expand(sp.diff(p_next, x) - (k + 1) * p_k) == 0

    # A simple exact counterexample to the Appell-only no-go guess:
    # all P_k share c=1, but c is not a root of the associated Phi.
    test_n, test_m, test_c = 5, 2, sp.Integer(1)
    test_N = test_n - test_m
    test_b = [(-test_c) ** j for j in range(test_N + 1)]
    test_f = sp.expand(
        x ** test_m * sum(
            sp.binomial(test_n, j) * test_b[j] * x ** (test_N - j)
            for j in range(test_N + 1)
        )
    )
    test_phi = sp.expand(test_f / x ** test_m)
    for k in range(1, test_N + 1):
        test_p = sp.expand(
            sum(sp.binomial(k, j) * test_b[j] * x ** (k - j)
                for j in range(k + 1))
        )
        assert sp.expand(test_p - (x - test_c) ** k) == 0
    assert test_phi.subs(x, test_c) == -4
    assert sp.expand(test_f - x ** 2 * (x ** 3 - 5 * x ** 2 + 10 * x - 10)) == 0

    shifted_centroid = sp.cancel(
        sum(
            multiplicity * (root - anchor)
            for root, multiplicity in zip(roots, multiplicities)
        ) / degree
    )
    assert shifted_centroid == -b[1]

    print(f"SymPy: {sp.__version__}")
    print(f"r={len(roots)}, t={t}, d={d}, D={dimension}")
    print(f"degree={degree}, M={maximum_multiplicity}, delta={deficiency}")
    print(f"selected witness product Y_1={y1}")
    print(f"observability rank={observation.rank()}")
    print(f"observability determinant={determinant}")
    print("All exact recurrence and determinant checks passed.")


if __name__ == "__main__":
    main()
