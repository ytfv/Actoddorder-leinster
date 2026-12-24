#!/usr/bin/env python3
"""Search ZM-type cores with arbitrary abelian 3-group complements.

The core is V ⋊ A, where V is cyclic of order m, A is an abelian
3-group, and the action factors through a chosen quotient A/L ≅ C3.
For S(X) = sum of the orders of all subgroups of X, its normal-subgroup
order sum is

    D(V ⋊ A) = m*S(A) + (sigma(m)-m)*S(L).

This script enumerates all abelian 3-group types |A| <= 3^8 and all
index-3 kernel types L obtained by reducing one part of the partition.
It searches m <= 10^6 with all prime factors 1 mod 3, and cyclic
correction orders n = B*k with B <= 50,000 and k <= 500.

Run:
    python3 research/search_abelian_3_complements.py
"""

from math import gcd

from search_zm_family import (
    factor_from_spf,
    linear_sieve,
    sigma_from_factors,
)

M_MAX = 1_000_000
D_MAX = 8
B_MAX = 50_000
K_MAX = 500


def partitions(n: int, maximum=None):
    if n == 0:
        yield ()
        return
    if maximum is None or maximum > n:
        maximum = n
    for first in range(maximum, 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def conjugate_partition(partition):
    if not partition:
        return ()
    return tuple(
        sum(1 for part in partition if part >= i)
        for i in range(1, partition[0] + 1)
    )


def gaussian_binomial(n: int, k: int, p: int) -> int:
    if k < 0 or k > n:
        return 0
    numerator = 1
    denominator = 1
    for i in range(k):
        numerator *= p ** (n - i) - 1
        denominator *= p ** (k - i) - 1
    return numerator // denominator


def number_of_subgroups_of_type(lam, mu, p=3):
    """Hall's subgroup-count formula for finite abelian p-groups."""
    lam_prime = conjugate_partition(lam)
    mu_prime = conjugate_partition(mu)
    length = max(len(lam_prime), len(mu_prime))
    lam_prime += (0,) * (length + 1 - len(lam_prime))
    mu_prime += (0,) * (length + 1 - len(mu_prime))

    count = 1
    for i in range(length):
        count *= p ** (
            mu_prime[i + 1] * (lam_prime[i] - mu_prime[i])
        )
        count *= gaussian_binomial(
            lam_prime[i] - mu_prime[i + 1],
            mu_prime[i] - mu_prime[i + 1],
            p,
        )
    return count


def subgroup_order_sum(lam, p=3):
    """Sum |H| over all subgroups H of the abelian p-group of type lam."""
    total_exponent = sum(lam)
    total = 0
    for exponent in range(total_exponent + 1):
        for mu in partitions(exponent):
            padded_lam = lam + (0,) * (len(mu) - len(lam))
            padded_mu = mu + (0,) * (len(lam) - len(mu))
            if any(a > b for a, b in zip(padded_mu, padded_lam)):
                continue
            count = number_of_subgroups_of_type(lam, mu, p)
            total += count * p ** exponent
    return total


def complement_kernel_types():
    """All pairs (type(A), type(L)) for an index-3 subgroup L."""
    pairs = set()
    for degree in range(1, D_MAX + 1):
        for lam in partitions(degree):
            for i, part in enumerate(lam):
                if part == 0:
                    continue
                kernel = list(lam)
                kernel[i] -= 1
                kernel = tuple(sorted((x for x in kernel if x), reverse=True))
                pairs.add((lam, kernel))
    return sorted(pairs, key=lambda pair: (sum(pair[0]), pair[0], pair[1]))


def main():
    spf, sigma, admissible = linear_sieve(M_MAX)
    pairs = complement_kernel_types()
    subgroup_sums = {}
    for lam, kernel in pairs:
        subgroup_sums[lam] = subgroup_order_sum(lam)
        subgroup_sums[kernel] = subgroup_order_sum(kernel)

    hits = []
    for m in range(1, M_MAX + 1):
        if not admissible[m]:
            continue
        sigma_m = sigma[m]

        for lam, kernel in pairs:
            degree = sum(lam)
            sum_a = subgroup_sums[lam]
            sum_l = subgroup_sums[kernel]
            core_sum = m * sum_a + (sigma_m - m) * sum_l
            core_order = m * 3 ** degree

            numerator0 = 2 * core_order
            denominator0 = core_sum
            common = gcd(numerator0, denominator0)
            numerator = numerator0 // common
            denominator = denominator0 // common

            if denominator > B_MAX or denominator % 2 == 0 or denominator % 3 == 0:
                continue

            denominator_factors = factor_from_spf(denominator, spf)
            for k in range(1, K_MAX + 1):
                correction_order = denominator * k
                if correction_order % 2 == 0 or correction_order % 3 == 0:
                    continue

                factors = denominator_factors.copy()
                for p, exponent in factor_from_spf(k, spf).items():
                    factors[p] = factors.get(p, 0) + exponent

                if sigma_from_factors(factors) == numerator * k:
                    hits.append(
                        (m, lam, kernel, correction_order, numerator, denominator, k)
                    )

    print("Exact hits (m, A-type, L-type, n, numerator, denominator, k):")
    for hit in hits:
        print(hit)


if __name__ == "__main__":
    main()
