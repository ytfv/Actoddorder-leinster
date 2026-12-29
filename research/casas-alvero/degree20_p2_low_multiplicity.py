"""Exhaustive F_2 classification of degree-five Hasse-CA reductions.

Pure Python exact arithmetic. This is a modular necessary-condition result,
not a characteristic-zero Casas-Alvero proof.
"""
from math import comb


def trim(f):
    while f and f[-1] % 2 == 0:
        f.pop()
    return f


def rem(f, g):
    f, g = trim(f[:]), trim(g[:])
    while len(f) >= len(g):
        shift = len(f) - len(g)
        if f[-1] % 2:
            for i, c in enumerate(g):
                f[i + shift] ^= c & 1
        trim(f)
    return f


def gcd(f, g):
    f, g = trim(f[:]), trim(g[:])
    while g:
        f, g = g, rem(f, g)
    return f


def hasse_derivative(f, j):
    out = [0] * max(0, len(f) - j)
    for i in range(j, len(f)):
        out[i-j] = (comb(i, j) * f[i]) % 2
    return trim(out)


candidates = []
for A in range(2):
    for B in range(2):
        for C in range(2):
            D = (1 + A + B + C) % 2  # V(1)=0
            V = trim([0, D, C, B, A, 1])
            if all(len(gcd(V, hasse_derivative(V, j))) > 1
                   for j in range(1, 5)):
                candidates.append((A, B, C, D, V))

expected = [
    (0, 0, 0, 1, [0, 1, 0, 0, 0, 1]),
    (1, 0, 0, 0, [0, 0, 0, 0, 1, 1]),
]
assert candidates == expected
print("F_2 degree-five Hasse-CA reductions:")
print("T^5 + T = T(T+1)^4")
print("T^5 + T^4 = T^4(T+1)")
print("All eight coefficient choices and all four Hasse derivatives checked.")
