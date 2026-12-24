#!/usr/bin/env python3
"""Bounded search for square-core groups built from abelian semidirect factors.

For each prime r < R_MAX, put Q = r^2+r+1. Search direct products
of pairwise coprime components of two kinds:

  * cyclic groups C_(p^e);
  * V ⋊ A, where V is abelian of order m, A is an abelian q-group,
    A/L ≅ C_q, and A acts on V through that quotient by a scalar
    automorphism with scalar-1 invertible.

For such a semidirect component,
  D(V ⋊ A) = m*S(A) + (S(V)-m)*S(L),
where S(X) is the sum of the orders of all subgroups of X.
Hall's formula computes S for finite abelian p-groups.

The script searches for a product of components of order Q and
normal-subgroup sum 2*r^2. This is a bounded search over a substantial
metabelian class, not a proof that no core exists.

Requires:
    pip install sympy

Run:
    python3 research/search_square_core_semidirect.py
"""

from fractions import Fraction
from functools import lru_cache
from math import prod

from sympy import factorint, primerange

R_MAX = 1_000_000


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


def gaussian_binomial(n, k, p):
    if k < 0 or k > n:
        return 0
    numerator = 1
    denominator = 1
    for i in range(k):
        numerator *= p ** (n - i) - 1
        denominator *= p ** (k - i) - 1
    return numerator // denominator


def subgroup_count_type(lam, mu, p):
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


def subgroup_order_sum(lam, p):
    total = 0
    for exponent in range(sum(lam) + 1):
        for mu in partitions(exponent):
            padded_lam = lam + (0,) * max(0, len(mu) - len(lam))
            padded_mu = mu + (0,) * max(0, len(lam) - len(mu))
            if any(a > b for a, b in zip(padded_mu, padded_lam)):
                continue
            total += subgroup_count_type(lam, mu, p) * p ** exponent
    return total


def abelian_type_sum_options(factorization):
    options = [(1, ())]
    for p, exponent in factorization.items():
        local = [
            (subgroup_order_sum(lam, p), lam)
            for lam in partitions(exponent)
        ]
        next_options = []
        for base, types in options:
            for value, lam in local:
                next_options.append((base * value, types + ((p, lam),)))
        options = next_options
    return options


def component_options(blocks):
    count = len(blocks)
    components = {mask: [] for mask in range(1, 1 << count)}

    # Cyclic components.
    for i, (p, exponent) in enumerate(blocks):
        order = p ** exponent
        sigma = (p ** (exponent + 1) - 1) // (p - 1)
        components[1 << i].append(
            (Fraction(sigma, order), ("cyclic", i))
        )

    # Abelian-kernel, abelian-prime-power-complement components.
    for j, (q, q_exponent) in enumerate(blocks):
        complement_bit = 1 << j
        other_bits = ((1 << count) - 1) ^ complement_bit
        kernel_mask = other_bits
        while kernel_mask:
            kernel_factors = {
                blocks[i][0]: blocks[i][1]
                for i in range(count)
                if kernel_mask >> i & 1
            }
            if all((p - 1) % q == 0 for p in kernel_factors):
                m = prod(p ** e for p, e in kernel_factors.items())
                v_options = abelian_type_sum_options(kernel_factors)

                for a_type in partitions(q_exponent):
                    for i, part in enumerate(a_type):
                        l_type = list(a_type)
                        l_type[i] -= 1
                        l_type = tuple(
                            sorted((x for x in l_type if x), reverse=True)
                        )
                        s_a = subgroup_order_sum(a_type, q)
                        s_l = subgroup_order_sum(l_type, q)

                        for s_v, v_type in v_options:
                            normal_sum = m * s_a + (s_v - m) * s_l
                            order = m * q ** q_exponent
                            ratio = Fraction(normal_sum, order)
                            mask = kernel_mask | complement_bit
                            components[mask].append(
                                (ratio, ("semidirect", j, kernel_mask,
                                         a_type, l_type, v_type))
                            )
            kernel_mask = (kernel_mask - 1) & other_bits

    # Deduplicate by ratio for each support mask.
    for mask, values in components.items():
        unique = {}
        for ratio, witness in values:
            unique.setdefault(ratio, witness)
        components[mask] = [
            (ratio, witness) for ratio, witness in unique.items()
        ]
    return components


def find_decomposition(blocks, target):
    components = component_options(blocks)
    count = len(blocks)

    @lru_cache(None)
    def solve(mask):
        if mask == 0:
            return ((Fraction(1), ()),)
        first_bit = (mask & -mask).bit_length() - 1
        results = []
        component_mask = mask
        while component_mask:
            if component_mask >> first_bit & 1:
                rest = mask ^ component_mask
                for ratio, witness in components.get(component_mask, ()):
                    for rest_ratio, rest_witnesses in solve(rest):
                        results.append((
                            ratio * rest_ratio,
                            ((component_mask, witness, ratio),) + rest_witnesses,
                        ))
            component_mask = (component_mask - 1) & mask
        return tuple(results)

    for ratio, witnesses in solve((1 << count) - 1):
        if ratio == target and any(
            witness[0] == "semidirect"
            for _, witness, _ in witnesses
        ):
            return witnesses
    return None


def main():
    hits = []
    for r in primerange(5, R_MAX):
        order = r * r + r + 1
        blocks = tuple(sorted(factorint(order).items()))
        target = Fraction(2 * r * r, order)
        decomposition = find_decomposition(blocks, target)
        if decomposition is not None:
            hits.append((r, order, blocks, decomposition))

    print("Exact square-core hits:")
    for hit in hits:
        print(hit)


if __name__ == "__main__":
    main()
