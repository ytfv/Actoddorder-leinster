#!/usr/bin/env python3
"""Exact bounded search for the k=3 ZM-core correction equation.

Searches all m <= 10^7 whose prime factors are 1 mod 3, reduces
  54*m / (27*m + 13*sigma(m)) = A/B,
then tests n = B*k for 1 <= k <= 500, with n odd and 3 not dividing n.
All divisor sums are computed from exact prime factorizations; no
floating-point arithmetic is used.

Run:
    python3 research/search_zm_family.py
"""

from array import array
from math import gcd

M_MAX = 10_000_000
B_MAX = 50_000
K_MAX = 500


def linear_sieve(max_n: int):
    """Return SPF, sigma, admissibility arrays for all n <= max_n."""
    spf = array("I", [0]) * (max_n + 1)
    sigma = array("I", [0]) * (max_n + 1)
    prime_power = array("I", [0]) * (max_n + 1)
    prime_power_sigma = array("I", [0]) * (max_n + 1)
    admissible = bytearray(max_n + 1)
    primes = []

    spf[1] = sigma[1] = prime_power[1] = prime_power_sigma[1] = 1
    admissible[1] = 1

    for n in range(2, max_n + 1):
        if spf[n] == 0:
            spf[n] = n
            primes.append(n)
            prime_power[n] = n
            prime_power_sigma[n] = n + 1
            sigma[n] = n + 1
            admissible[n] = int(n % 3 == 1)
        else:
            p = spf[n]
            admissible[n] = int(admissible[n // p] and p % 3 == 1)

        for p in primes:
            v = n * p
            if v > max_n or p > spf[n]:
                break
            spf[v] = p
            if p == spf[n]:
                prime_power[v] = prime_power[n] * p
                prime_power_sigma[v] = prime_power_sigma[n] + prime_power[v]
                sigma[v] = (
                    sigma[n // prime_power[n]] * prime_power_sigma[v]
                )
                admissible[v] = admissible[n]
                break
            prime_power[v] = p
            prime_power_sigma[v] = p + 1
            sigma[v] = sigma[n] * (p + 1)
            admissible[v] = int(admissible[n] and p % 3 == 1)

    return spf, sigma, admissible


def factor_from_spf(n: int, spf):
    factors = {}
    while n > 1:
        p = spf[n]
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        factors[p] = exponent
    return factors


def sigma_from_factors(factors):
    value = 1
    for p, exponent in factors.items():
        value *= (p ** (exponent + 1) - 1) // (p - 1)
    return value


def main():
    spf, sigma, admissible = linear_sieve(M_MAX)
    hits = []

    for m in range(1, M_MAX + 1):
        if not admissible[m]:
            continue

        numerator0 = 54 * m
        denominator0 = 27 * m + 13 * sigma[m]
        common = gcd(numerator0, denominator0)
        numerator = numerator0 // common
        denominator = denominator0 // common

        if denominator > B_MAX:
            continue

        denominator_factors = factor_from_spf(denominator, spf)
        for k in range(1, K_MAX + 1):
            n = denominator * k
            if n % 2 == 0 or n % 3 == 0:
                continue

            factors = denominator_factors.copy()
            for p, exponent in factor_from_spf(k, spf).items():
                factors[p] = factors.get(p, 0) + exponent

            if sigma_from_factors(factors) == numerator * k:
                hits.append((m, n, numerator, denominator, k))

    print("Exact hits (m, n, A, B, k):")
    for hit in hits:
        print(hit)


if __name__ == "__main__":
    main()
