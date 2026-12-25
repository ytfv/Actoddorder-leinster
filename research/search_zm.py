"""Search squarefree m and odd n <= B, 3 coprime to n.
Assumes the ZM normal-subgroup-sum formula in candidate-proof.md.
This is a bounded arithmetic search, not a proof of infinitude.
"""
from fractions import Fraction
import sys

B = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
T = int(sys.argv[2]) if len(sys.argv) > 2 else 10
if B < 1 or T < 1:
    raise ValueError("positive bounds required")
sigma = [0] * (B + 1)
for d in range(1, B + 1):
    for j in range(d, B + 1, d):
        sigma[j] += d
targets = {}
for n in range(1, B + 1, 2):
    if n % 3:
        targets.setdefault(Fraction(sigma[n], n), []).append(n)
prime = bytearray(b'\x01') * (B + 1)
for p in range(2, B + 1):
    if prime[p]:
        for j in range(p*p, B + 1, p):
            prime[j] = 0
# m squarefree, all prime factors 1 mod 3; second component sigma(m).
cores = [(1, 1)]
for p in range(7, B + 1, 6):
    if prime[p]:
        cores.extend((m*p, a*(p+1)) for m, a in cores[:] if m*p <= B)
for t in range(1, T + 1):
    for m, a in cores:
        # delta(H) = 1 + (a/m)*(1-3^(-t))/2.
        target = Fraction(2, 1) / (1 + Fraction(a, m) * Fraction(3**t-1, 2*3**t))
        for n in targets.get(target, []):
            if n > 1:
                print("m,t,n =", m, t, n)
