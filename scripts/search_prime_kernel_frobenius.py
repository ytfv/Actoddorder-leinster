#!/usr/bin/env python3
"""Exact bounded search for cyclic corrections to prime-kernel Frobenius cores."""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import isqrt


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


def sigma_from_spf(n: int, spf: list[int]) -> int:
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


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-bound", type=int, default=2_000_000)
    parser.add_argument("--p-bound", type=int, default=200)
    parser.add_argument("--q-bound", type=int, default=10_000)
    args = parser.parse_args()

    spf = smallest_prime_factors(args.n_bound)
    by_ratio: dict[Fraction, list[int]] = {}
    for n in range(1, args.n_bound + 1, 2):
        by_ratio.setdefault(Fraction(sigma_from_spf(n, spf), n), []).append(n)

    primes = primes_below(max(args.p_bound, args.q_bound))
    ps = [p for p in primes if 3 <= p < args.p_bound]
    qs = [q for q in primes if q < args.q_bound]

    raw_hits = []
    valid_hits = []
    pairs = 0
    for p in ps:
        for q in qs:
            if q <= p or (q - 1) % p:
                continue
            pairs += 1
            target = Fraction(2 * p * q, 1 + q + p * q)
            for n in by_ratio.get(target, []):
                raw_hits.append((p, q, n, target))
                if n % p:
                    valid_hits.append((p, q, n, target))

    print(f"prime pairs checked: {pairs}")
    print(f"odd correction candidates: {(args.n_bound + 1) // 2}")
    print(f"raw hits: {len(raw_hits)}")
    for hit in raw_hits:
        print("raw:", hit)
    print(f"hits satisfying p ∤ n: {len(valid_hits)}")
    for hit in valid_hits:
        print("valid:", hit)


if __name__ == "__main__":
    main()
