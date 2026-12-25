"""Bounded exact search for order-three action tower corrections.

This includes prime-power kernels (not just squarefree kernels).  It is an
arithmetic screen only: no group-theoretic assertions are certified here.
The kernel m has all prime divisors 1 mod 3; n is odd and coprime to 3.
"""
from math import gcd

M, N, T = 100_000, 1_000_000, 10

# Smallest-prime-factor sieve for factoring every kernel m <= M.
spf = list(range(M + 1))
for p in range(2, M + 1):
    if spf[p] == p:
        for j in range(p * p, M + 1, p):
            if spf[j] == j:
                spf[j] = p


def eligible_and_sigma(m):
    """Return (eligible, sigma(m)); prime powers are fully included."""
    x, sm = m, 1
    while x > 1:
        p = spf[x]
        if p % 3 != 1:
            return False, 0
        prime_power, geometric_sum = 1, 1
        while x % p == 0:
            x //= p
            prime_power *= p
            geometric_sum += prime_power
        sm *= geometric_sum
    return True, sm


# Exact divisor sums for all correction candidates n <= N.
sigma = [0] * (N + 1)
for d in range(1, N + 1):
    for j in range(d, N + 1, d):
        sigma[j] += d

hits = []
eligible_count = 0
for m in range(2, M + 1):
    eligible, sm = eligible_and_sigma(m)
    if not eligible:
        continue
    eligible_count += 1

    for t in range(1, T + 1):
        # Required equation: sigma(n)/n = a/b.
        a = 4 * m * 3**t
        b = 2 * m * 3**t + sm * (3**t - 1)
        g = gcd(a, b)
        a, b = a // g, b // g

        # Since b | n, abundancy sigma(n)/n >= sigma(b)/b.
        # Thus sigma(b) > a rules this reduced target out.
        if b > N or b % 2 == 0 or b % 3 == 0 or a <= b:
            continue
        if sigma[b] > a:
            continue

        for n in range(b, N + 1, b):
            if n % 2 == 1 and n % 3 != 0 and sigma[n] * b == a * n:
                hits.append((m, t, n, sm, sigma[n], a, b))

print(f"eligible kernels: {eligible_count}")
print("hits (m, t, n, sigma(m), sigma(n), reduced a, reduced b):")
print(sorted(hits))
