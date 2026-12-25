"""Exact bounded search for order-three action-core corrections.

Searches m <= M with every prime divisor p of m satisfying p == 1 (mod 3);
prime powers are allowed. For each t <= T, the correction C_n must have
odd order, be coprime to 3, and satisfy the exact divisor-sum equation.

The search is arithmetic only: it does not certify the normal-subgroup
classification or the Goursat splitting theorem needed for a group proof.
"""
from array import array
from math import gcd, isqrt

M, N, T = 10_000_000, 20_000_000, 15


def smallest_prime_factors(limit: int) -> array:
    spf = array("I", range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if spf[p] == p:
            for j in range(p * p, limit + 1, p):
                if spf[j] == j:
                    spf[j] = p
    return spf


def sigma_from_spf(n: int, spf: array) -> int:
    """Exact sigma(n), using a smallest-prime-factor table."""
    result = 1
    while n > 1:
        p = spf[n]
        power = 1
        factor_sum = 1
        while n % p == 0:
            n //= p
            power *= p
            factor_sum += power
        result *= factor_sum
    return result


spf_m = smallest_prime_factors(M)
spf_n = smallest_prime_factors(N)

hits = []
eligible_cores = 0
tested_corrections = 0

for m in range(2, M + 1):
    # Compute sigma(m) and reject any prime factor not 1 mod 3.
    x = m
    sigma_m = 1
    eligible = True
    while x > 1:
        p = spf_m[x]
        if p % 3 != 1:
            eligible = False
            break
        power = 1
        prime_power_sum = 1
        while x % p == 0:
            x //= p
            power *= p
            prime_power_sum += power
        sigma_m *= prime_power_sum

    if not eligible:
        continue

    eligible_cores += 1
    for t in range(1, T + 1):
        q = 3**t
        # sigma(n)/n = a/b is the exact correction target.
        a = 4 * m * q
        b = 2 * m * q + sigma_m * (q - 1)
        g = gcd(a, b)
        a //= g
        b //= g

        # Since gcd(a,b)=1 and b*sigma(n)=a*n, necessarily b | n.
        if b > N:
            continue
        for n in range(b, N + 1, b):
            if n % 2 == 0 or n % 3 == 0:
                continue
            tested_corrections += 1
            if sigma_from_spf(n, spf_n) * b == a * n:
                hits.append((m, t, n, a, b, sigma_m))

print("eligible cores:", eligible_cores)
print("exact correction candidates tested:", tested_corrections)
print("hits (m, t, n, reduced numerator, reduced denominator, sigma(m)):")
for hit in hits:
    print(hit)
