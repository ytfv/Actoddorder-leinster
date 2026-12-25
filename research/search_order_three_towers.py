"""Bounded exact search for the order-three action tower correction equation.
No group-theoretic assertions are certified by this script.
m squarefree, all prime factors 1 mod 3; n odd and coprime to 3.
"""
from math import gcd
M, N, T = 100_000, 1_000_000, 10
spf = list(range(M + 1))
for p in range(2, M + 1):
    if spf[p] == p:
        for j in range(p*p, M+1, p):
            if spf[j] == j:
                spf[j] = p
ms = [1]
for p in range(7, M+1):
    if spf[p] == p and p % 3 == 1:
        ms += [m*p for m in ms if m*p <= M]
sigma = [0]*(N+1)
for d in range(1, N+1):
    for j in range(d, N+1, d):
        sigma[j] += d
hits = []
for m in ms:
    if m == 1:
        continue
    x, sm = m, 1
    while x > 1:
        p = spf[x]
        sm *= 1+p
        x //= p
    for t in range(1, T+1):
        a = 4*m*3**t
        b = 2*m*3**t + sm*(3**t-1)
        g = gcd(a,b)
        a,b = a//g,b//g
        if a > N:  # sigma(n) >= a*k; for n <= N, sigma(n) may exceed N
            # Do not prune: only n is bounded.
            pass
        for n in range(b, N+1, b):
            if n % 2 and n % 3 and sigma[n]*b == a*n:
                hits.append((m,t,n))
print(sorted(hits))
