#!/usr/bin/env python3
"""Exact bounded search for cyclic corrections to scalar-action ZM towers.

All abundancy comparisons use fractions.Fraction; no floating-point arithmetic
is used. Defaults reproduce the 2026-12-25 search recorded in research/.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd, isqrt


def primes_below(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * limit
    if limit > 0:
        sieve[0] = 0
    if limit > 1:
        sieve[1] = 0
    for p in range(2, isqrt(limit - 1) + 1):
        if sieve[p]:
            start = p * p
            sieve[start:limit:p] = b"\x00" * (((limit - 1 - start) // p) + 1)
    return [p for p in range(2, limit) if sieve[p]]


def smallest_prime_factors(limit: int) -> list[int]:
    spf = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for multiple in range(p * p, limit + 1, p):
                if spf[multiple] == multiple:
                    spf[multiple] = p
    return spf


def divisor_sum_from_spf(n: int, spf: list[int]) -> int:
    total = 1
    while n > 1:
        p = spf[n]
        power = 1
        geometric_sum = 1
        while n % p == 0:
            n //= p
            power *= p
            geometric_sum += power
        total *= geometric_sum
    return total


def squarefree_m_values(prime_list: list[int], bound: int):
    """Yield (m, sigma(m)) for squarefree m>1 with allowed prime factors."""
    def visit(start: int, m: int, sigma_m: int):
        if m > 1:
            yield m, sigma_m
        for i in range(start, len(prime_list)):
            p = prime_list[i]
            if m * p <= bound:
                yield from visit(i + 1, m * p, sigma_m * (p + 1))

    yield from visit(0, 1, 1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-bound", type=int, default=2_000_000)
    parser.add_argument("--m-bound", type=int, default=100_000_000)
    parser.add_argument("--prime-bound", type=int, default=2_000)
    parser.add_argument("--t-max", type=int, default=20)
    args = parser.parse_args()

    spf = smallest_prime_factors(args.n_bound)
    abundancy: dict[Fraction, list[int]] = {}
    eligible_n = 0
    for n in range(1, args.n_bound + 1, 2):
        if n % 3 == 0:
            continue
        eligible_n += 1
        ratio = Fraction(divisor_sum_from_spf(n, spf), n)
        abundancy.setdefault(ratio, []).append(n)

    allowed_primes = [
        p for p in primes_below(args.prime_bound) if p % 3 == 1
    ]
    m_values = list(squarefree_m_values(allowed_primes, args.m_bound))
    hits: list[tuple[int, int, int, Fraction]] = []

    for m, sigma_m in m_values:
        for t in range(1, args.t_max + 1):
            power = 3**t
            numerator = 4 * m * power
            denominator = 2 * m * power + sigma_m * (power - 1)
            common = gcd(numerator, denominator)
            target = Fraction(numerator // common, denominator // common)
            for n in abundancy.get(target, []):
                hits.append((m, t, n, target))

    print(f"allowed primes: {len(allowed_primes)}")
    print(f"squarefree m values: {len(m_values)}")
    print(f"(m,t) targets: {len(m_values) * args.t_max}")
    print(f"eligible odd n values: {eligible_n}")
    print(f"hits: {len(hits)}")
    for m, t, n, target in hits:
        print(f"m={m} t={t} n={n} sigma(n)/n={target}")


if __name__ == "__main__":
    main()
