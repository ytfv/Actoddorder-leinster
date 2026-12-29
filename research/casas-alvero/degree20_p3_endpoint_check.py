#!/usr/bin/env python3
"""Exact endpoint checks for the characteristic-three degree-20 residue patterns."""

from math import comb

P = 3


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


def expanded_endpoint_coefficients(a: int, b: int) -> tuple[list[int], list[int]]:
    zero_poly = multiply([0] * a + [1], power([P - 1, 1], b))
    one_poly = multiply(power([1, 1], a), [0] * b + [1])
    return zero_poly, one_poly


def two_endpoint_ca(a: int, b: int) -> bool:
    return all(
        at_zero(a, b, k) == 0 or at_one(a, b, k) == 0
        for k in range(1, a + b)
    )


def shifted_product_coefficients(
    multiplicities: tuple[int, ...], roots: tuple[int, ...], centre: int
) -> list[int]:
    result = [1]
    for multiplicity, root in zip(multiplicities, roots, strict=True):
        factor = [(centre - root) % P, 1]
        result = multiply(result, power(factor, multiplicity))
    return result


def three_block_hasse_ca() -> tuple[bool, dict[int, list[int]]]:
    multiplicities = (9, 1, 10)
    roots = (0, 1, 2)
    expansions = {
        root: shifted_product_coefficients(multiplicities, roots, root)
        for root in roots
    }
    witnesses: dict[int, list[int]] = {}
    for k in range(1, 20):
        witnesses[k] = [
            root for root in roots if expansions[root][k] % P == 0
        ]
    return all(witnesses.values()), witnesses


def check_two_block_expansion(a: int, b: int) -> None:
    zero_poly, one_poly = expanded_endpoint_coefficients(a, b)
    for k in range(a + b):
        assert at_zero(a, b, k) == zero_poly[k]
        assert at_one(a, b, k) == one_poly[k]


def main() -> None:
    for a, b in ((11, 9), (2, 18)):
        check_two_block_expansion(a, b)

    assert at_zero(11, 9, 11) == 2
    assert at_one(11, 9, 11) == 1
    assert not two_endpoint_ca(11, 9)
    assert two_endpoint_ca(2, 18)

    survives, witnesses = three_block_hasse_ca()
    assert survives
    assert witnesses == {
        1: [0, 2], 2: [0, 2], 3: [0, 1, 2], 4: [0, 1, 2],
        5: [0, 1, 2], 6: [0, 1, 2], 7: [0, 1, 2], 8: [0, 1, 2],
        9: [1, 2], 10: [0, 1], 11: [1], 12: [0, 1, 2],
        13: [0, 1, 2], 14: [0, 1, 2], 15: [0, 1, 2],
        16: [0, 1, 2], 17: [0, 1, 2], 18: [1, 2], 19: [0],
    }

    print("X^11(X-1)^9 fails at order 11 with endpoint values 2 and 1.")
    print("X^2(X-1)^18 passes every proper two-endpoint check.")
    print("X^9(X-1)(X-2)^10 passes all 19 proper Hasse checks over F_3.")
    print("Two-block closed formulas agree with direct polynomial expansion.")


if __name__ == "__main__":
    main()
