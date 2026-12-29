#!/usr/bin/env python3
"""Independent first-order recurrence audit for the degree-20 S1 cluster lemma.

This uses only the Python standard library.  It reconstructs the centered
coefficient recurrence modulo 19, truncated to constant and linear terms in
the six support-witness displacements for
S1 = (3, 4, 10, 12, 14, 15, 19).

The output is input data for the valuation argument in
degree20_seven_S1_root_cluster_bridge.md.  It is not a characteristic-zero
exclusion and does not determine the final residual constant C.
"""

from __future__ import annotations

from math import comb

P = 19
SUPPORT = (3, 4, 10, 12, 14, 15)
DIM = len(SUPPORT)

# A first-order polynomial c + sum_i l_i U_i, with coefficients in F_19.
Linear = tuple[int, ...]
ZERO: Linear = (0,) * (DIM + 1)


def constant(value: int) -> Linear:
    return (value % P,) + (0,) * DIM


def add(a: Linear, b: Linear, scale: int = 1) -> Linear:
    return tuple((a[i] + scale * b[i]) % P for i in range(DIM + 1))


def scale(a: Linear, value: int) -> Linear:
    return tuple((value * x) % P for x in a)


def multiply_by_witness_power(a: Linear, exponent: int, coordinate: int) -> Linear:
    """Multiply by (1 + U_coordinate)^exponent modulo terms of degree >= 2."""
    out = list(a)
    out[coordinate + 1] = (
        out[coordinate + 1] + exponent * a[0]
    ) % P
    return tuple(out)


def reconstruct_coefficients() -> dict[int, Linear]:
    """Reconstruct b_m from b_m=-sum_{j<m} binom(m,j)b_j theta_m^(m-j)."""
    coefficients: dict[int, Linear] = {0: constant(1)}
    for coordinate, m in enumerate(SUPPORT):
        current = ZERO
        for j, previous in coefficients.items():
            current = add(
                current,
                multiply_by_witness_power(previous, m - j, coordinate),
                -comb(m, j),
            )
        coefficients[m] = current
    return coefficients


def hasse_value_divided_by_19(
    coefficients: dict[int, Linear], order: int
) -> Linear:
    """Return H_order f(1)/19 using binom(20,m)binom(20-m,order)
    = binom(20,order)binom(20-order,m).
    """
    numerator = comb(20, order)
    if numerator % P:
        raise ValueError("the chosen Hasse order must have 19 | binom(20, order)")
    factor = numerator // P
    result = ZERO
    for m, coefficient in coefficients.items():
        if m <= 20 - order:
            result = add(
                result,
                scale(coefficient, factor * comb(20 - order, m)),
            )
    return result


def coefficient_b19_mod_19(coefficients: dict[int, Linear]) -> Linear:
    """The recurrence at the normalized order-one witness theta_19=1."""
    result = ZERO
    for j, coefficient in coefficients.items():
        result = add(result, scale(coefficient, -comb(19, j)))
    return result


def main() -> None:
    b = reconstruct_coefficients()
    h2 = hasse_value_divided_by_19(b, 2)
    h3 = hasse_value_divided_by_19(b, 3)
    b19 = coefficient_b19_mod_19(b)

    # Variable order is (a,b,c,d,e,f), corresponding to the six indices.
    assert h2 == (0, 10, 0, 17, 9, 18, 0), h2
    assert h2[0] == 0
    assert h3[0] == 1, h3
    # Since c_1=h_3-h_2 and pi^16=19, this is the residual
    # coefficient lambda = (h_3-h_2)/19 modulo the maximal ideal.
    assert (h3[0] - h2[0]) % P == 1
    assert b19 == (P - 1,) + (0,) * DIM, b19

    # Lucas' theorem / direct binomial check gives the characteristic-19 form.
    assert all(comb(20, m) % P == 0 for m in SUPPORT)
    assert comb(20, 19) % P == 1
    assert all(comb(20, j) % P == 0 for j in range(2, 19))

    print("S1 first-order recurrence audit: PASS")
    print("H_2 f(1)/19 mod 19 =", h2)
    print("H_3 f(1)/19 constant mod 19 =", h3[0])
    print("Residual coefficient lambda = (h_3-h_2)/19 mod 19 =", (h3[0] - h2[0]) % P)
    print("b_19 mod 19 =", b19[0])
    print("Thus f mod 19 = X^20 - X and Fbar(Z) = Z^17 + Z + C.")
    print("The common-factor valuation lemma still leaves the residual constant C open.")


if __name__ == "__main__":
    main()
