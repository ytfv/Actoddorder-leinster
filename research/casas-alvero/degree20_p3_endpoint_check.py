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


def two_endpoint_ca(a: int, b: int) -> bool:
    return all(
        at_zero(a, b, k) == 0 or at_one(a, b, k) == 0
        for k in range(1, a + b)
    )


def main() -> None:
    assert at_zero(11, 9, 11) == 2
    assert at_one(11, 9, 11) == 1
    assert not two_endpoint_ca(11, 9)
    assert two_endpoint_ca(2, 18)

    # The endpoint coefficients can also be checked directly by expanding
    # T^a(T-1)^b and (1+T)^a T^b for these two profiles.
    print("X^11(X-1)^9 fails at Hasse order 11: endpoint values are 2 and 1.")
    print("X^2(X-1)^18 passes every proper two-endpoint Hasse-order check.")


if __name__ == "__main__":
    main()
