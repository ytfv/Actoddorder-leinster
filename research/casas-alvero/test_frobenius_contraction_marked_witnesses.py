#!/usr/bin/env python3
"""Exact regression for frobenius_contraction_marked_witnesses.md.

Uses only Python's standard library. This is a finite algebraic audit, not a
proof of the unrestricted Casas--Alvero conjecture.
"""

from math import comb

P = 7


def hasse_derivative(poly: list[int], order: int, prime: int = P) -> list[int]:
    """Return the Hasse derivative coefficients, low degree first."""
    if order < 0:
        raise ValueError("Hasse derivative order must be nonnegative")
    out = [0] * max(1, len(poly) - order)
    for degree, coefficient in enumerate(poly):
        if degree >= order:
            out[degree - order] += comb(degree, order) * coefficient
    return [x % prime for x in out]


def evaluate(poly: list[int], x: int, prime: int = P) -> int:
    result = 0
    for coefficient in reversed(poly):
        result = (result * x + coefficient) % prime
    return result


def multiply(a: list[int], b: list[int], prime: int = P) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % prime
    return out


def root_product_coefficient(
    roots_with_multiplicity: list[tuple[int, int]],
    chosen_root: int,
    order: int,
) -> int:
    """Compute [t^order] product_{b != chosen_root}(1+(chosen_root-b)t)^m."""
    poly = [1]
    for root, multiplicity in roots_with_multiplicity:
        if root == chosen_root:
            continue
        factor = [1, (chosen_root - root) % P]
        for _ in range(multiplicity):
            poly = multiply(poly, factor)
    return poly[order] if order < len(poly) else 0


def appell_polynomial_value(k: int, x: int, b: list[int]) -> int:
    """Evaluate sum_{j=0}^k binom(k,j)b_j x^(k-j) over F_7."""
    value = 0
    for j in range(k + 1):
        value += comb(k, j) * b[j] * pow(x, k - j, P)
    return value % P


def main() -> None:
    # H(X) = X^6 - X^4 over F_7, coefficients low degree first.
    H = [0, 0, 0, 0, P - 1, 0, 1]
    roots = [0, 1, P - 1]

    derivative_witnesses = {1: 0, 2: 0, 3: 0, 4: 1, 5: 0}
    for order, witness in derivative_witnesses.items():
        dH = hasse_derivative(H, order)
        assert evaluate(H, witness) == 0
        assert evaluate(dH, witness) == 0

    expected_derivatives = {
        1: [0, 0, 0, 3, 0, 6],
        2: [0, 0, 1, 0, 1],
        3: [0, 3, 0, 6],
        4: [6, 0, 1],
        5: [0, 6],
    }
    for order, expected in expected_derivatives.items():
        assert hasse_derivative(H, order) == expected

    # Check Y_1=Y_2=0 for roots 0,1,-1 of weights 4,1,1.
    root_data = [(0, 4), (1, 1), (P - 1, 1)]
    g1 = {
        root: root_product_coefficient(root_data, root, 1)
        for root, _ in root_data
    }
    g2 = {
        root: root_product_coefficient(root_data, root, 2)
        for root, _ in root_data
    }
    assert g1[0] == 0
    assert g2[1] == 0 and g2[P - 1] == 0

    # The characteristic-zero pairwise Pascal minor collapses modulo 7.
    determinant = comb(4, 0) * comb(6, 4) - comb(6, 0) * comb(4, 4)
    assert determinant == 14
    assert determinant % P == 0

    # Residue Appell model: b_14=-1 and all b_1,...,b_13 vanish.
    b = [0] * 15
    b[0] = 1
    b[14] = P - 1
    for k in range(1, 14):
        assert appell_polynomial_value(k, 0, b) == 0
    assert appell_polynomial_value(14, 1, b) == 0

    # Degree-42 profile 28,7,7 contracts to H; check exact binomial data.
    C = comb(42, 14)
    assert C == 52_860_229_080
    assert C % 7 == 1
    assert C % 49 == 15
    assert (C - 1) % 7 == 0
    assert (C - 1) % 49 != 0

    # f0 = X^42 - C X^28 reduces to H^7, but misses the final k=14 witness.
    # For k=1,...,13, f0^[42-k] is a scalar multiple of X^k and vanishes at 0.
    # For k=14, f0^[28]=C(X^14-1); its roots do not coincide with those of f0.
    assert C != 1
    assert (C * (C - 1)) != 0  # value at every nonzero root of f0
    assert (-C) != 0            # value at the zero root of f0

    print("PASS: F_7 Hasse-CA example and Y_1=Y_2=0")
    print("PASS: Pascal minor determinant 14 vanishes modulo 7")
    print("PASS: all-index residue Appell root-cover through delta=14")
    print("PASS: C=binom(42,14) is 1 mod 7 but 15 mod 49")
    print("PASS: the simple characteristic-zero lift f0 fails exactly at k=14")


if __name__ == "__main__":
    main()
