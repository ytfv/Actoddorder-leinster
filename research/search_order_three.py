"""Exact bounded search for the order-three scalar-action family.
Run: python3 research/search_order_three.py
This checks arithmetic candidates, not group-theoretic hypotheses.
"""
from math import gcd

M, N, T = 200_000, 1_000_000, 10

def reduced(a, b):
    g = gcd(a, b)
    return (a // g, b // g)

def sigma_sieve(bound):
    s = [0] * (bound + 1)
    for d in range(1, bound + 1):
        for k in range(d, bound + 1, d):
            s[k] += d
    return s

def main():
    s = sigma_sieve(N)
    corrections = {}
    for n in range(1, N + 1, 2):
        if n % 3:
            corrections.setdefault(reduced(s[n], n), []).append(n)
    # Smallest prime factors for the core.
    spf = list(range(M + 1))
    for p in range(2, int(M**0.5) + 1):
        if spf[p] == p:
            for j in range(p*p, M + 1, p):
                if spf[j] == j:
                    spf[j] = p
    solutions = []
    for m in range(7, M + 1, 6):
        a = m
        while a > 1:
            p = spf[a]
            if p % 3 != 1 or a % (p*p) == 0:
                break
            a //= p
        if a != 1:
            continue
        for t in range(1, T + 1):
            z = 3**t
            target = reduced(4*z*m, 2*z*m + s[m]*(z-1))
            for n in corrections.get(target, []):
                solutions.append((m, t, n, m*z*n))
    for item in sorted(solutions):
        print(item)
    print("Total:", len(solutions))

if __name__ == "__main__":
    main()
