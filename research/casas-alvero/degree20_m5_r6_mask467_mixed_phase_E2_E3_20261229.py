#!/usr/bin/env python3
"""Exact mixed-phase E2--E5 lift for degree-20 M=5, r=6, mask 467.

The c0=13 branch is excluded for every free-witness phase assignment.
The c0=0 branch is reduced to all-zero phases; see the exact 256-case deeper-root certificate. Python standard library only.
Run from research/casas-alvero, or pass the checkpoint JSON path.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

P = 19
FREE = [7, 8, 10, 14, 15, 16, 17, 18]
CENTROID = {5, 6, 9, 11, 12, 13}
ZERO_EXP = (0,) * len(FREE)


def zadd(a, b, scale=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + scale * v
        if out[k] == 0:
            del out[k]
    return out


def zmul(a, b, max_q=5):
    out = {}
    for (qa, ea), va in a.items():
        for (qb, eb), vb in b.items():
            q = qa + qb
            if q > max_q:
                continue
            e = tuple(x + y for x, y in zip(ea, eb))
            out[(q, e)] = out.get((q, e), 0) + va * vb
    return {k: v for k, v in out.items() if v}


def zpow(a, n, max_q=3):
    out = {(0, ZERO_EXP): 1}
    for _ in range(n):
        out = zmul(out, a, max_q)
    return out


def qpart(poly, qdegree):
    return {e: v for (q, e), v in poly.items() if q == qdegree and v % P}


def eval_sparse_mod(poly, values, add, mul, scale, zero, one):
    total = zero
    for exponents, coefficient in poly.items():
        term = scale(one, coefficient)
        for value, exponent in zip(values, exponents):
            for _ in range(exponent):
                term = mul(term, value)
        total = add(total, term)
    return total


# Exact sparse polynomial descent in q and the eight independent free phases.
b = {20: {(0, ZERO_EXP): 1}, 19: {(0, ZERO_EXP): -1}}
for i in range(18, 4, -1):
    if i in CENTROID:
        yi = {(0, ZERO_EXP): 1}
    else:
        exponents = [0] * len(FREE)
        exponents[FREE.index(i)] = 1
        yi = {(1, tuple(exponents)): 1}
    total = {}
    for j in range(i + 1, 21):
        total = zadd(total, zmul(b[j], zpow(yi, j - i)),
                     -__import__("math").comb(20 - i, j - i))
    b[i] = total

from math import comb
A = {i: comb(20, i) // 19 for i in range(5, 19)}
E = {(0, ZERO_EXP): -1}
for i in range(5, 19):
    E = zadd(E, b[i], A[i])
E0 = E.get((0, ZERO_EXP), 0)
E1 = qpart(E, 1)
E2 = {e: v % P for e, v in qpart(E, 2).items() if v % P}
E3 = {e: v % P for e, v in qpart(E, 3).items() if v % P}
E4 = {e: v % P for e, v in qpart(E, 4).items() if v % P}
E5 = {e: v % P for e, v in qpart(E, 5).items() if v % P}

assert E0 == -8818498367
assert E0 % 19 == 0 and (E0 // 19) % 19 != 0
assert len(E1) == 3
assert E1 == {
    (0, 1, 0, 0, 0, 0, 0, 0): 27456156000,
    (0, 0, 1, 0, 0, 0, 0, 0): 33675281640,
    (0, 0, 0, 0, 0, 0, 0, 1): 58487378020,
}
assert E2 == {
    (1, 1, 0, 0, 0, 0, 0, 0): 5,
    (2, 0, 0, 0, 0, 0, 0, 0): 7,
    (0, 1, 1, 0, 0, 0, 0, 0): 7,
    (0, 1, 0, 0, 0, 0, 0, 1): 9,
    (0, 0, 1, 0, 0, 0, 0, 1): 14,
    (0, 0, 2, 0, 0, 0, 0, 0): 13,
    (0, 0, 0, 0, 0, 0, 1, 1): 2,
    (0, 0, 0, 0, 0, 0, 2, 0): 18,
    (0, 0, 0, 0, 0, 0, 0, 2): 3,
}
assert len(E3) == 22
# E2 and E3 omit alpha_14 and alpha_15. E2 also omits alpha_16.
assert all(e[3] == e[4] == 0 for e in list(E2) + list(E3))
assert all(e[5] == 0 for e in E2)
assert len(E4) == 51
assert len(E5) == 99

def restrict_to_alpha14_alpha15(part):
    out = {}
    for e, coefficient in part.items():
        if all(e[k] == 0 for k in (0, 1, 2, 5, 6, 7)):
            key = (e[3], e[4])
            out[key] = (out.get(key, 0) + coefficient) % P
    return {key: value for key, value in out.items() if value}

# With alpha_7, alpha_8, alpha_10, alpha_16, alpha_17, alpha_18
# all zero as outer phases, these are the exact remaining leading forms.
E4_two_phase = restrict_to_alpha14_alpha15(E4)
E5_two_phase = restrict_to_alpha14_alpha15(E5)
assert E4_two_phase == {(0, 4): 5}, E4_two_phase
assert E5_two_phase == {(0, 5): 18, (1, 4): 17, (5, 0): 8}, E5_two_phase
# On the all-zero-active branch with alpha_7=alpha_17=0, the q^3
# polynomial specializes exactly to 18*alpha_16^3.
E3_alpha16_only = {
    e[5]: c for e, c in E3.items()
    if all(e[k] == 0 for k in range(8) if k != 5)
}
assert E3_alpha16_only == {3: 18}


# Polynomial arithmetic over F_19, used to certify the finite-field moduli.
def ptrim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def padd(a, b):
    return ptrim([(a[i] if i < len(a) else 0) +
                  (b[i] if i < len(b) else 0)
                  for i in range(max(len(a), len(b)))])


def psub(a, b):
    return padd(a, [(-x) % P for x in b])


def pmul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return ptrim(out)


def prem(a, b):
    a, b = ptrim(a), ptrim(b)
    if not b:
        raise ZeroDivisionError
    inv = pow(b[-1], -1, P)
    while len(a) >= len(b) and a:
        k = len(a) - len(b)
        c = a[-1] * inv % P
        for i, v in enumerate(b):
            a[i + k] = (a[i + k] - c * v) % P
        a = ptrim(a)
    return a


def pgcd(a, b):
    a, b = ptrim(a), ptrim(b)
    while b:
        a, b = b, prem(a, b)
    if not a:
        return []
    inv = pow(a[-1], -1, P)
    return ptrim([inv * x for x in a])


def ppowmod(a, n, modulus):
    out = [1]
    a = prem(a, modulus)
    while n:
        if n & 1:
            out = prem(pmul(out, a), modulus)
        n >>= 1
        if n:
            a = prem(pmul(a, a), modulus)
    return out


X = [0, 1]
F3_EXPECTED = [7, 8, 18, 1]
F5_EXPECTED = [17, 18, 7, 2, 0, 1]
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
    "degree20_m5_r6_p19_e2_phase_checkpoint.json")
if root.is_dir():
    root = root / "degree20_m5_r6_p19_e2_phase_checkpoint.json"
if not root.exists():
    root = Path("research/casas-alvero/degree20_m5_r6_p19_e2_phase_checkpoint.json")
checkpoint = json.loads(root.read_text())
F3 = checkpoint["fieldModuli"]["F3"]
F5 = checkpoint["fieldModuli"]["F5"]
assert F3 == F3_EXPECTED and F5 == F5_EXPECTED
# Rabin irreducibility tests for degrees 3 and 5 (both prime):
# x^(19^d)=x and gcd(x^19-x,h)=1.
for h, degree in ((F3, 3), (F5, 5)):
    assert ppowmod(X, 19 ** degree, h) == X
    assert pgcd(psub(ppowmod(X, 19, h), X), h) == [1]


# F_19^15 = F_19[u,v]/(F3(u),F5(v)); gcd(3,5)=1 makes the tensor
# product of the two finite fields a field. Coordinates are u^i v^j,
# 0<=i<3, 0<=j<5.
ZERO15 = (0,) * 15
ONE15 = (1,) + (0,) * 14


def add15(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def scale15(a, c):
    return tuple((x * c) % P for x in a)


def mul15(a, b):
    c = [[0] * 9 for _ in range(5)]
    for i in range(3):
        for j in range(5):
            aa = a[i * 5 + j]
            if not aa:
                continue
            for k in range(3):
                for ell in range(5):
                    bb = b[k * 5 + ell]
                    if bb:
                        c[i + k][j + ell] = (c[i + k][j + ell] + aa * bb) % P
    for i in range(4, 2, -1):
        for j in range(9):
            x = c[i][j]
            if x:
                for k in range(3):
                    c[i - 3 + k][j] = (c[i - 3 + k][j] - x * F3[k]) % P
    for i in range(3):
        for j in range(8, 4, -1):
            x = c[i][j]
            if x:
                for k in range(5):
                    c[i][j - 5 + k] = (c[i][j - 5 + k] - x * F5[k]) % P
    return tuple(c[i][j] for i in range(3) for j in range(5))


def pow15(a, n):
    out, x = ONE15, a
    while n:
        if n & 1:
            out = mul15(out, x)
        n >>= 1
        if n:
            x = mul15(x, x)
    return out


def h0_13(a):
    return add15(add15(a, scale15(ONE15, 13)), scale15(pow15(a, 14), 5))


def h0p_13(a):
    return add15(ONE15, scale15(pow15(a, 13), 70))


roots15 = []
for raw in checkpoint["vectors"]:
    x = [0] * 15
    x[0], x[5], x[10] = raw[0], raw[1], raw[2]
    for i in range(1, 5):
        x[i] = raw[i + 2]
    roots15.append(tuple(v % P for v in x))
assert len(roots15) == 15 and len(set(roots15)) == 15
assert roots15[0] == ZERO15
for x in roots15[1:]:
    assert h0_13(x) == ZERO15
    assert h0p_13(x) != ZERO15
# Fourteen distinct roots of a degree-14 polynomial proves the phase set
# is complete, not a selected subset.
assert len(roots15) - 1 == 14


# In the c0=13 branch, the three active phases have been classified as
# alpha_8=alpha_10=alpha_18=1. For a=alpha_7 and y=alpha_17,
# E2 = 7a^2+5a+8+18y^2+2y. No other free phase occurs.
zero_pairs = []
product = ONE15
for ia, a in enumerate(roots15):
    for iy, y in enumerate(roots15):
        value = add15(
            add15(scale15(mul15(a, a), 7), scale15(a, 5)),
            add15(scale15(ONE15, 8),
                  add15(scale15(mul15(y, y), 18), scale15(y, 2))),
        )
        if value == ZERO15:
            zero_pairs.append((ia, iy))
        product = mul15(product, value)
assert zero_pairs == []
assert product == scale15(ONE15, 17)


def valuation19(n):
    n = abs(n)
    v = 0
    while n and n % 19 == 0:
        n //= 19
        v += 1
    return v


E1_at_nonzero = sum(E1.values())
assert E1_at_nonzero == 119618815660
assert valuation19(E1_at_nonzero) == 2


# F_19^12 = F_19[zeta]/(Phi_13(zeta)); 19 has order 12 mod 13,
# so Phi_13 is irreducible and its 13 powers are all nonzero phases.
assert next(k for k in range(1, 13) if pow(19, k, 13) == 1) == 12
ZERO12 = (0,) * 12
ONE12 = (1,) + (0,) * 11
PHI13 = [1] * 13


def add12(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def scale12(a, c):
    return tuple((x * c) % P for x in a)


def mul12(a, b):
    c = [0] * 23
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    c[i + j] = (c[i + j] + x * y) % P
    for i in range(22, 11, -1):
        x = c[i]
        if x:
            for k in range(12):
                c[i - 12 + k] = (c[i - 12 + k] - x * PHI13[k]) % P
    return tuple(c[:12])


def pow12(a, n):
    out, x = ONE12, a
    while n:
        if n & 1:
            out = mul12(out, x)
        n >>= 1
        if n:
            x = mul12(x, x)
    return out


zeta = (0, 1) + (0,) * 10
mu13 = []
x = ONE12
for _ in range(13):
    mu13.append(x)
    x = mul12(x, zeta)
assert x == ONE12 and len(set(mu13)) == 13
roots12 = [ZERO12] + mu13

# When c0=0, the residual phase polynomial is z(1-z^13) and
# E2 = 7*alpha_7^2+18*alpha_17^2. Its only zero on (0 union mu_13)^2
# is (0,0). The following is the complete 14x14 check.
zero_pairs_0 = []
for ia, a in enumerate(roots12):
    for iy, y in enumerate(roots12):
        value = add12(scale12(mul12(a, a), 7),
                      scale12(mul12(y, y), 18))
        if value == ZERO12:
            zero_pairs_0.append((ia, iy))
assert zero_pairs_0 == [(0, 0)]

# More strongly, the specialization of E3 after alpha_7=alpha_17=0
# and alpha_8=alpha_10=alpha_18=0 is exactly 18*alpha_16^3.
# Thus every nonzero outer phase alpha_16 in mu_13 is impossible.
for y in mu13:
    alpha = [ZERO12] * 8
    alpha[5] = y  # alpha_16
    value = tuple(v % P for v in eval_sparse_mod(
        E3, alpha, add12, mul12, scale12, ZERO12, ONE12))
    assert value == scale12(pow12(y, 3), 18)
    assert value != ZERO12


print({
    "mask": 467,
    "derived_E0": E0,
    "E1_at_active_phases_exact": E1_at_nonzero,
    "v19_E1": valuation19(E1_at_nonzero),
    "E2_terms_mod19": len(E2),
    "E3_terms_mod19": len(E3),
    "E4_terms_mod19": len(E4),
    "E5_terms_mod19": len(E5),
    "all_zero_active_E4_on_remaining_phases": "5*alpha15^4; excludes alpha15 nonzero",
    "all_zero_active_E5_after_alpha15_zero_phase": "8*alpha14^5; excludes alpha14 nonzero",
    "F19_3_and_F19_5_moduli_irreducible": True,
    "nonzero_active_phase_set_size": len(roots15),
    "nonzero_active_E2_pairs_checked": len(roots15) ** 2,
    "nonzero_active_E2_zero_pairs": zero_pairs,
    "nonzero_active_E2_product": product,
    "all_zero_active_phase_set_size": len(roots12),
    "all_zero_active_E2_pairs_checked": len(roots12) ** 2,
    "all_zero_active_E2_zero_pairs": zero_pairs_0,
    "all_zero_active_E3_specialization": "18*alpha16^3; excludes alpha16 in mu13",
    "remaining_assignment_sieve": (
        "all eight free outer phases are zero; the separate exact "
        "256-subset verifier excludes every choice y_i in {0,t}"
    ),
    "status": "outer-phase reduction complete; exact deeper-root sieve is in the companion JS verifier",
})
