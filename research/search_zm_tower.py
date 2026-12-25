"""Bounded arithmetic search for the order-three-action ZM tower.

For squarefree m > 1 with all prime divisors 1 mod 3, H has order
m*3**t and delta(H) = 1 + sigma(m)/(2*m)*(1 - 3**(-t)).
Search cyclic corrections C_n with n odd and gcd(n,3)=1.
This tests the numerical identity, not group-theoretic classification.
"""
from math import gcd

M = 500_000
N = 500_000
T = 8

def sigma_sieve(limit):
    sigma = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for j in range(d, limit + 1, d):
            sigma[j] += d
    return sigma

def primes(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for p in range(2, int(limit**0.5) + 1):
        if sieve[p]:
            sieve[p*p:limit+1:p] = b"\x00" * ((limit-p*p)//p+1)
    return [p for p in range(2, limit+1) if sieve[p]]

def main():
    sigma = sigma_sieve(max(M, N))
    ms = [1]
    for p in primes(M):
        if p % 3 == 1:
            ms.extend([m*p for m in ms if m <= M//p])
    hits = []
    for m in ms:
        if m == 1:
            continue
        for t in range(1, T+1):
            z = 3**t
            a, b = 4*m*z, 2*m*z + sigma[m]*(z-1)
            g = gcd(a,b)
            a, b = a//g, b//g
            # delta(n)=a/b implies b divides n.
            if b > N or b % 2 == 0 or b % 3 == 0:
                continue
            for n in range(b, N+1, b):
                if n % 2 and n % 3 and sigma[n] == a*(n//b):
                    hits.append((m,t,n))
    print("M, N, T:", M, N, T)
    print("squarefree cores > 1:", len(ms)-1)
    print("hits (m,t,n):", sorted(hits))

if __name__ == "__main__":
    main()
