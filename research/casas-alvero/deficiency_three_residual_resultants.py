#!/usr/bin/env python3
"""Exact symbolic audit of the all-degree deficiency-three CA exclusion.

Uses SymPy over Q[M,b], not floating-point or finite-degree CA search.
The proof for all positive M is the factorization/sign argument in the
companion Markdown note; the integer loop below is only a regression.
"""

from sympy import diff, expand, factor, resultant, symbols

M, b, x = symbols("M b x", integer=True, positive=True)

# In the normalized deficiency-three geometry, the roots are
# 0 (multiplicity M), 1, b, and M+2-b.
Qpoly = expand((x - 1) * (x - b) * (x - (M + 2 - b)))
q = [expand(Qpoly).coeff(x, j) for j in range(4)]
assert factor(q[0] + b * (M + 2 - b)) == 0
assert factor(q[1] - (-b**2 + (M + 2) * b + M + 2)) == 0
assert factor(q[2] + (M + 3)) == 0
assert q[3] == 1

# T_M(Q) = (X^M Q)^(M)/M! = sum binom(M+j,j) q_j X^j.
weights = [
    1,
    M + 1,
    (M + 1) * (M + 2) / 2,
    (M + 1) * (M + 2) * (M + 3) / 6,
]
G = expand(sum(weights[j] * q[j] * x**j for j in range(4)))
G1 = factor(G.subs(x, 1))
Gp1 = factor(diff(G, x).subs(x, 1))
Gb = factor(G.subs(x, b))
Gpb = factor(diff(G, x).subs(x, b))
Gpp1 = factor(diff(G, x, 2).subs(x, 1))

P = M**2 - 3*M*b + 3*M + 3*b**2 - 6*b + 2
Q1 = M**2 - 2*M*b + 3*M + 2*b**2 - 4*b + 2
R = (
    M**2*b**2 - 3*M**2*b + 6*M*b**2 - 12*M*b
    + 6*M + 5*b**2 - 15*b + 12
)
S = (
    M**2*b**2 - 2*M**2*b + 5*M*b**2 - 8*M*b + 2*M
    + 4*b**2 - 8*b + 4
)

# Verify the four exact derivative evaluations and the centroid derivative.
assert factor(G1 + M * P / 3) == 0
assert factor(Gp1 + (M + 1) * Q1 / 2) == 0
assert factor(Gb - M * b * R / 6) == 0
assert factor(Gpb - (M + 1) * S / 2) == 0
assert factor(Gpp1) == 0

expected = {
    "CC": (M + 1)**2 * (M + 2)**2,
    "CB": (M + 1) * (M + 2)**2
          * (M**5 + 5*M**4 + M**3 - 17*M**2 - 4*M + 4),
    "BC": (M + 1) * (M + 2)
          * (M**6 + 9*M**5 + 30*M**4 + 42*M**3
             + 9*M**2 - 27*M + 8),
    "BB": -2 * (M + 1)**2 * (M + 2)
          * (3*M**4 + 19*M**3 + 27*M**2 - 15*M - 16),
}
actual = {
    "CC": factor(resultant(P, Q1, b)),
    "CB": factor(resultant(P, S, b)),
    "BC": factor(resultant(R, Q1, b)),
    "BB": factor(resultant(R, S, b)),
}
for key in expected:
    assert factor(actual[key] - expected[key]) == 0, (key, actual[key])

T5 = M**5 + 5*M**4 + M**3 - 17*M**2 - 4*M + 4
T6 = M**6 + 9*M**5 + 30*M**4 + 42*M**3 + 9*M**2 - 27*M + 8
T4 = 3*M**4 + 19*M**3 + 27*M**2 - 15*M - 16

# The all-M positivity proof is in the note. This finite check is a regression.
for m in range(1, 501):
    t5 = int(T5.subs(M, m))
    t6 = int(T6.subs(M, m))
    t4 = int(T4.subs(M, m))
    assert t5 != 0
    assert t6 > 0
    assert t4 > 0

print("PASS: Q and all four derivative-evaluation identities verified symbolically.")
print("PASS: all four resultant factorizations verified identically in M.")
print("PASS: auxiliary sign factors checked for every 1 <= M <= 500.")
print("The unrestricted positive-integer M conclusion uses the note's inequalities.")
