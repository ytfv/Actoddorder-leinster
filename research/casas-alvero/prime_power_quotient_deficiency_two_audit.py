#!/usr/bin/env python3
"""Exact symbolic and finite-field audit for deficiency-two Hasse-CA quotients."""
from __future__ import annotations

import sympy as sp

X, m, a, b = sp.symbols("X m a b")
Q = X**2 + a*X + b
R1 = m*X + a
R2 = m*(m - 1)/2*X**2 + (m - 1)*a*X + b

res1 = sp.factor(sp.resultant(Q, R1, X))
res2 = sp.factor(sp.resultant(Q, R2, X))
expected1 = m**2*b - (m - 1)*a**2
expected2 = -b*(m - 2)**2 * (
    2*a**2*(m - 1) - b*(m + 1)**2
) / 4
assert sp.factor(res1 - expected1) == 0
assert sp.factor(res2 - expected2) == 0
print("symbolic resultant identities verified")
print(f"Res(Q,R1) = {res1}")
print(f"Res(Q,R2) = {res2}")

# For odd p, the common-root conditions are equivalent to:
# (a == 0 or m^2*b - (m-1)*a^2 == 0), and
# (m == 2 or 2*a^2*(m-1) - b*(m+1)^2 == 0).
# Exhaust all a, nonzero b, and m residues to check the resulting class.
for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
    realized: set[int] = set()
    for mr in range(p):
        for ar in range(p):
            for br in range(1, p):
                first = (
                    ar == 0
                    or (mr*mr*br - (mr - 1)*ar*ar) % p == 0
                )
                second = (
                    (mr - 2) % p == 0
                    or (
                        2*ar*ar*(mr - 1) - br*(mr + 1)*(mr + 1)
                    ) % p == 0
                )
                if first and second:
                    realized.add(mr)

    predicted = {2 % p, (-1) % p}
    predicted |= {
        x for x in range(p) if (x*x - 2*x - 1) % p == 0
    }
    assert realized == predicted, (p, sorted(realized), sorted(predicted))
    print(f"p={p}: deficiency-two residues {sorted(realized)}")

# Characteristic 2 is handled without dividing by 4. For b != 0,
# R1 can share a root with X^(m-2)Q only if a=0. Then R2 and
# Q=X^2+b share a root exactly when binom(m,2) is odd.
for m_mod_4 in range(4):
    choose_m = m_mod_4 if m_mod_4 >= 3 else m_mod_4 + 4
    binom_parity = (choose_m * (choose_m - 1) // 2) % 2
    allowed = (binom_parity == 1)
    assert allowed == (m_mod_4 in (2, 3)), (m_mod_4, choose_m)
print("characteristic 2: top-two-derivative condition is m = 2 or 3 (mod 4)")
print("all exact audits passed")
