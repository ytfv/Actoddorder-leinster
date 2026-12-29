#!/usr/bin/env python3
"""Exact characteristic-three endpoint checks for X^a (X-1)^b."""

from math import comb

P = 3


def at_zero(a: int, b: int, k: int) -> int:
    """Coefficient of T^k in T^a (T-1)^b, modulo 3."""
    if k < a:
        return 0
    exponent = b - (k - a)
    if exponent < 0:
        return 0
    sign = 1 if exponent % 2 == 0 else -1
    return (sign * comb(b, k - a)) % P


def at_one(a: int, b: int, k: int) -> int:
    """Coefficient of T^k in (1+T)^a T^b, modulo 3."""
    if k < b:
        return 0
    return comb(a, k - b) % P


def multiply(left: list[int], right: list[int]) -> list[int]:
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] = (out[i + j] + x * y) % P
    return out


def power(poly: list[int], exponent: int) -> list[int]:
    result = [1]
    for _ in range(exponent):
        result = multiply(result, poly)
    return result


def expanded_endpoint_coefficients(a: int, b: int) -> tuple[list[int], list[int]]:
    """Independently expand the two translated polynomials over F_3."""
    at_zero_poly = multiply([0] * a + [1], power([P - 1, 1], b))
    at_one_poly = multiply(power([1, 1], a), [0] * b + [1])
    return at_zero_poly, at_one_poly


def two_endpoint_ca(a: int, b: int) -> bool:
    return all(
        at_zero(a, b, k) == 0 or at_one(a, b, k) == 0
        for k in range(1, a + b)
    )


def check_against_expansion(a: int, b: int) -> None:
    zero_poly, one_poly = expanded_endpoint_coefficients(a, b)
    for k in range(a + b):
        assert at_zero(a, b, k) == zero_poly[k]
        assert at_one(a, b, k) == one_poly[k]


def main() -> None:
    for a, b in ((11, 9), (2, 18)):
        check_against_expansion(a, b)

    assert at_zero(11, 9, 11) == 2
    assert at_one(11, 9, 11) == 1
    assert not two_endpoint_ca(11, 9)
    assert two_endpoint_ca(2, 18)

    print("X^11(X-1)^9 fails at Hasse order 11: endpoint values are 2 and 1.")
    print("X^2(X-1)^18 passes every proper two-endpoint Hasse-order check.")
    print("Closed endpoint formulas agree with direct polynomial expansion.")


if __name__ == "__main__":
    main()
