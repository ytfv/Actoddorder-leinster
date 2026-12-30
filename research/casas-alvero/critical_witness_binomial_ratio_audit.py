#!/usr/bin/env python3
"""Exact integer audit for the critical-witness binomial-ratio strengthening.

No floating point, symbolic simplification, or numerical root approximations
are used.  The proof of the all-degree valuation bounds is in the companion
Markdown note; this script is a reproducible hostile finite audit.
"""

from __future__ import annotations

import random
from math import comb, inf


def vp(value: int, p: int) -> int | float:
    """Return the p-adic valuation of an integer (inf for zero)."""
    if value == 0:
        return inf
    value = abs(value)
    exponent = 0
    while value % p == 0:
        value //= p
        exponent += 1
    return exponent


def audit_binomial_valuations() -> tuple[int, int]:
    ratio_cases = 0
    lower_index_cases = 0
    primes = (2, 3, 5, 7, 11, 13)

    for p in primes:
        for a in range(1, 5):
            q = p**a
            if q > 120:
                continue
            for N in range(2, 41):
                if N % p == 0:
                    continue

                n = q * N
                s = vp(N - 1, p)
                c = comb(n, q)

                assert vp(c, p) == 0
                assert vp(c - 1, p) == s

                for i in range(1, q):
                    binom_ni = comb(n, i)
                    assert vp(binom_ni, p) >= a - vp(i, p) >= 1

                    d = comb(n - i, q - i)
                    assert vp(d - 1, p) >= s + 1
                    lower_index_cases += 1

                for r in range(1, q):
                    denominator = comb(q + r, q)
                    numerator = comb(q * (N - 1), r)

                    # Exact factorial-ratio identity (15).
                    assert (
                        comb(n, q + r) * denominator
                        == c * numerator
                    )

                    # The two exterior factors in (15) are units.
                    assert vp(c, p) == 0
                    assert vp(denominator, p) == 0

                    # Exact valuation lower bound (17), hence (18).
                    assert vp(numerator, p) >= a + s - vp(r, p)
                    assert vp(comb(n, q + r), p) >= s + 1
                    ratio_cases += 1

    return ratio_cases, lower_index_cases


def audit_critical_identity(samples: int = 500) -> int:
    """Check identity (9) after arbitrary exact integer substitutions."""
    rng = random.Random(20261229)
    checked = 0

    for _ in range(samples):
        prime_powers = (
            (2, 1), (2, 2), (2, 3), (2, 4),
            (3, 1), (3, 2), (3, 3), (3, 4),
            (5, 1), (5, 2), (7, 1), (7, 2), (11, 1), (13, 1),
        )
        p, a = rng.choice(prime_powers)
        q = p**a
        N = rng.randint(2, 20)
        while N % p == 0:
            N += 1

        n = q * N
        delta = rng.randint(q, 2 * q - 1)
        w = rng.randint(1, 10)
        while w % p == 0:
            w += 1

        b = [0] * (delta + 1)
        b[0] = 1
        for i in range(1, delta + 1):
            b[i] = rng.randint(-100, 100)

        c = comb(n, q)
        root_equation = sum(
            comb(n, i) * b[i] * w ** (delta - i)
            for i in range(delta + 1)
        )
        critical_hasse_equation = sum(
            comb(q, i) * b[i] * w ** (q - i)
            for i in range(q + 1)
        )

        difference = (
            root_equation
            - c * w ** (delta - q) * critical_hasse_equation
        )

        right_after_rearrangement = sum(
            comb(n, i)
            * (1 - comb(n - i, q - i))
            * b[i]
            * w ** (delta - i)
            for i in range(1, q)
        ) + sum(
            comb(n, i) * b[i] * w **(delta - i)
            for i in range(q + 1, delta + 1)
        )

        expected_difference = (
            (1 - c) * w**delta + right_after_rearrangement
        )
        assert difference == expected_difference
        checked += 1

    return checked


def main() -> None:
    ratio_cases, lower_cases = audit_binomial_valuations()
    identity_cases = audit_critical_identity()

    print(f"Binomial-ratio/upper-index valuation checks: {ratio_cases}")
    print(f"Lower-index valuation checks: {lower_cases}")
    print(f"Exact critical-identity substitutions: {identity_cases}")
    print("All integer assertions passed; no floating-point arithmetic used.")
    print("The finite audit supplements, but does not replace, the proof.")


if __name__ == "__main__":
    main()
