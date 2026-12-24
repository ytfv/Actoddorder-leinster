#!/usr/bin/env python3
"""Exact search for ZM groups satisfying the cyclic-square core equation.

For a ZM group with coprime cyclic kernel order m and complement order n,
the De Medts--Maróti formula is

    delta(G) = sum_{d | n} delta(gcd(m, s^d - 1)) / d.

For each prime-power block p^e || m, the local order d_p of the action
modulo p^e must divide p-1 and n. The gcd contains p^e exactly when
d_p | d. The lcm of all d_p is n.

This script enumerates all coprime factorizations m*n = r^2+r+1 and
all such local-order profiles for primes r < R_MAX. It tests whether
delta(G) = 2*r^2/(r^2+r+1).

Requires:
    pip install sympy

Run:
    python3 research/search_zm_square_cores.py
"""

from fractions import Fraction
from math import lcm, prod

from sympy import factorint, primerange

R_MAX = 1_000_000


def divisors_from_factorization(factorization):
    divisors = [1]
    for p, exponent in factorization.items():
        divisors = [
            d * p ** j
            for d in divisors
            for j in range(exponent + 1)
        ]
    return sorted(divisors)


def sigma_from_prime_powers(factorization):
    return prod(
        (p ** (exponent + 1) - 1) // (p - 1)
        for p, exponent in factorization.items()
    )


def local_order_profiles(kernel_factors, complement_factors):
    n_divisors = divisors_from_factorization(complement_factors)
    choices = []
    for p in kernel_factors:
        local = [
            d for d in n_divisors
            if d > 1 and (p - 1) % d == 0
        ]
        if not local:
            return
        choices.append(local)

    def recurse(i, current_lcm, selected):
        if i == len(choices):
            if current_lcm == prod(
                q ** exponent for q, exponent in complement_factors.items()
            ):
                yield tuple(selected)
            return
        for d in choices[i]:
            new_lcm = lcm(current_lcm, d)
            complement_order = prod(
                q ** exponent
                for q, exponent in complement_factors.items()
            )
            if complement_order % new_lcm == 0:
                yield from recurse(i + 1, new_lcm, selected + [d])

    yield from recurse(0, 1, [])


def zm_abundancy(kernel_factors, complement_factors, profile):
    n_divisors = divisors_from_factorization(complement_factors)
    total = Fraction(0, 1)
    for d in n_divisors:
        visible_kernel = {
            p: exponent
            for (p, exponent), local_order in zip(
                kernel_factors.items(), profile
            )
            if d % local_order == 0
        }
        m_d = prod(
            p ** exponent for p, exponent in visible_kernel.items()
        )
        sigma_m_d = sigma_from_prime_powers(visible_kernel)
        total += Fraction(sigma_m_d, m_d * d)
    return total


def main():
    hits = []
    for r in primerange(5, R_MAX):
        target_order = r * r + r + 1
        factorization = factorint(target_order)
        blocks = tuple(sorted(factorization.items()))

        # Assign each full prime-power block to either the kernel or
        # the complement. Both sides must be nontrivial.
        for mask in range(1, (1 << len(blocks)) - 1):
            kernel_factors = {
                p: exponent
                for i, (p, exponent) in enumerate(blocks)
                if mask >> i & 1
            }
            complement_factors = {
                p: exponent
                for i, (p, exponent) in enumerate(blocks)
                if not (mask >> i & 1)
            }
            kernel_order = prod(
                p ** exponent for p, exponent in kernel_factors.items()
            )
            complement_order = prod(
                p ** exponent for p, exponent in complement_factors.items()
            )

            for profile in local_order_profiles(
                kernel_factors, complement_factors
            ):
                if zm_abundancy(
                    kernel_factors, complement_factors, profile
                ) == Fraction(2 * r * r, target_order):
                    hits.append((
                        r, kernel_order, complement_order,
                        kernel_factors, complement_factors, profile,
                    ))

    print("Exact ZM square-core hits:")
    for hit in hits:
        print(hit)


if __name__ == "__main__":
    main()
