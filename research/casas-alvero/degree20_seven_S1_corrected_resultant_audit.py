#!/usr/bin/env python3
"""Conditional exact finite-field audit of the reported S1 residual obstruction.

The script independently reconstructs the Taylor data and verifies the
factorization/resultant calculations for the specialist-reported residual
polynomial. It does NOT derive that polynomial as a common local polynomial
for the different Hasse-derivative witnesses. The preceding p-adic reduction
and common-root bridge remain separate proof obligations.
"""
from math import comb
import degree20_seven_no18_initial_audit as initial

P = 19
SUPPORT = (3, 4, 10, 12, 14, 15, 19)
L = 2  # From the nonzero-branch residual reduction in the companion note.


def trim(a):
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) +
                 (b[i] if i < len(b) else 0) for i in range(n)])


def neg(a):
    return trim([-x for x in a])


def sub(a, b):
    return add(a, neg(b))


def scale(a, c):
    return trim([c * x for x in a])


def mul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return trim(out)


def divmod_poly(a, b):
    a, b = trim(a[:]), trim(b[:])
    assert b, "division by zero polynomial"
    if len(a) < len(b):
        return [], a
    q = [0] * (len(a) - len(b) + 1)
    inv_lc = pow(b[-1], -1, P)
    while a and len(a) >= len(b):
        shift = len(a) - len(b)
        coeff = a[-1] * inv_lc % P
        q[shift] = coeff
        for j, value in enumerate(b):
            a[shift + j] = (a[shift + j] - coeff * value) % P
        a = trim(a)
    return trim(q), a


def gcd_poly(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b:
        _, r = divmod_poly(a, b)
        a, b = b, r
    if not a:
        return []
    return scale(a, pow(a[-1], -1, P))


def powmod_poly(a, n, modulus):
    out = [1]
    a = divmod_poly(a, modulus)[1]
    while n:
        if n & 1:
            out = divmod_poly(mul(out, a), modulus)[1]
        a = divmod_poly(mul(a, a), modulus)[1]
        n >>= 1
    return trim(out)


def eval_poly(a, x):
    value = 0
    for c in reversed(a):
        value = (value * x + c) % P
    return value


def derivative(a):
    return trim([i * a[i] for i in range(1, len(a))])


def irreducible_rabin(h):
    h = trim(h)
    n = len(h) - 1
    assert n > 0 and h[-1] == 1
    x = [0, 1]
    if powmod_poly(x, P ** n, h) != divmod_poly(x, h)[1]:
        return False
    prime_divisors = []
    q = n
    d = 2
    while d * d <= q:
        if q % d == 0:
            prime_divisors.append(d)
            while q % d == 0:
                q //= d
        d += 1
    if q > 1:
        prime_divisors.append(q)
    for ell in prime_divisors:
        test = sub(powmod_poly(x, P ** (n // ell), h),
                   divmod_poly(x, h)[1])
        if len(gcd_poly(h, test)) != 1:
            return False
    return True


def linear_part(poly, dimension):
    return tuple(poly.get(tuple(int(i == j) for i in range(dimension)), 0) % P
                 for j in range(dimension))


def homogeneous(poly, degree):
    return {e: v % P for e, v in poly.items()
            if sum(e) == degree and v % P}


# Rebuild G, A_2, A_3 from the normalized coefficient recurrence.
indices, G, A = initial.build(SUPPORT)
assert indices == SUPPORT[:-1]
zero = (0,) * len(indices)
assert initial.const(G, zero) == 0
assert initial.const(A[2], zero) == 0
assert initial.const(A[3], zero) == 1

G1 = linear_part(homogeneous(G, 1), 6)
A2_linear = linear_part(homogeneous(A[2], 1), 6)
assert G1 == (14, 0, 12, 12, 0, 0), G1
assert A2_linear == (10, 0, 17, 9, 18, 0), A2_linear

# On the reduced nonzero chart, normalize a=1 and use c=d=e=1.
# The coefficient A_2/a therefore has residue q=10+17+9+18=-3.
q = (A2_linear[0] + A2_linear[2] +
     A2_linear[3] + A2_linear[4]) % P
assert q == (-L - 1) % P == 16

# Reconstruct the specialized G_2 polynomial.  Its terms in b,f are
# 6 + 8 b^2 + 3 b + f^2 + 17 f.
G2 = homogeneous(G, 2)
specialized = {}
for exponent, coefficient in G2.items():
    b_exp, f_exp = exponent[1], exponent[5]
    # a,c,d,e are set to 1.
    key = (b_exp, f_exp)
    specialized[key] = (specialized.get(key, 0) + coefficient) % P
specialized = {key: value for key, value in specialized.items() if value}
assert specialized == {
    (0, 0): 6, (1, 0): 3, (2, 0): 8, (0, 1): 17, (0, 2): 1
}, specialized

# Conditional input from the specialist's nonzero-branch reduction:
# the proposed common residual factor is P(Z)=L Z^17+Z-(L+1),
# with L=2. This verifier checks its exact F_19 arithmetic only; it does
# not derive a common integral root polynomial for the distinct Hasse
# derivatives or prove that every witness lift is a root of this P.
RESIDUAL_POLY = [(-L - 1) % P, 1] + [0] * 15 + [L]
OLD_POLY = [P - 2, 1] + [0] * 15 + [1]
assert RESIDUAL_POLY == [16, 1] + [0] * 15 + [2]

# Complete factorization over F_19 (the four non-linear factors
# are irreducible by Rabin, so the splitting field has degree 10).
FACTORS = [
    [P - 1, 1],                         # Z - 1
    [4, P - 4, 1],                      # (Z - 2)^2
    [P - 5, 6, 1],                      # Z^2 + 6 Z - 5
    [P - 8, 9, 1],                      # Z^2 + 9 Z - 8
    [4, 0, 9, 9, 2, 1],                 # Z^5 + 2 Z^4 + 9 Z^3 + 9 Z^2 + 4
    [14, 3, 18, 8, 7, 1],               # Z^5 + 7 Z^4 + 8 Z^3 + 18 Z^2 + 3 Z + 14
]
factor_product = [1]
for factor in FACTORS:
    factor_product = mul(factor_product, factor)
assert RESIDUAL_POLY == scale(factor_product, 2)
assert all(irreducible_rabin(FACTORS[i]) for i in (2, 3, 4, 5))

# Root multiplicities of the proposed residual polynomial. Simplicity at
# 1 would give Hensel uniqueness only after a common-polynomial bridge is
# established; this program does not establish that bridge. Root 2 is
# exactly double and is never treated as simple.
dROOT = derivative(RESIDUAL_POLY)
ddROOT = derivative(dROOT)
assert eval_poly(RESIDUAL_POLY, 1) == 0
assert eval_poly(dROOT, 1) == 16 == (1 - 2 * L) % P
assert eval_poly(RESIDUAL_POLY, 2) == 0
assert eval_poly(dROOT, 2) == 0
assert eval_poly(ddROOT, 2) != 0

# The older Z^17+Z-2 model is not the same residual polynomial.
# They have only Z=1 in common.
assert gcd_poly(RESIDUAL_POLY, OLD_POLY) == [P - 1, 1]

# On the branch a=c=d=e=1, G_2=0 gives
# f^2 - 2 f + 8 b^2 + 3 b + 6 = 0.
# Put A(b)=-8b^2-3b-6, so f^2=2f+A(b).
A_b = [P - 6, P - 3, P - 8]

# Reduce f^17 modulo f^2-2f-A(b):
# f^n=r0_n(b)+r1_n(b)f, with
# r0_(n+1)=A*r1_n, r1_(n+1)=r0_n+2*r1_n.
r0, r1 = [1], []
for _ in range(17):
    r0, r1 = mul(A_b, r1), add(r0, scale(r1, 2))

# R0+R1*f is the remainder of P(f)=L*f^17+f-(L+1).
R0 = sub(scale(r0, L), [L + 1])
R1 = add(scale(r1, L), [1])

# Norm/resultant over the quadratic relation, whose roots have
# sum 2 and product -A_b:
# Res_f(Q, R0+R1 f)=R0^2+2R0R1-A_b*R1^2.
resultant = add(
    add(mul(R0, R0), scale(mul(R0, R1), 2)),
    scale(mul(A_b, mul(R1, R1)), -1),
)
assert len(resultant) - 1 == 34
assert gcd_poly(RESIDUAL_POLY, resultant) == [1]

# The pair checks include zero leading residues separately. They are
# conditional leading-residue arithmetic, not a proof that zero-residue
# witness lifts are exactly zero or that no higher-order term intervenes.
assert resultant[0] == 16
assert gcd_poly(RESIDUAL_POLY, [6, 3, 8]) == [1]  # f=0
assert 6 != 0  # b=f=0

print("PASS: S1 Taylor recurrence gives G1 and H2/19 linear data exactly.")
print("PASS: the nonzero chart a=c=d=e=1 gives q=-3 and L=2.")
print("PASS: specialist-reported residual factor P is 2 Z^17 + Z - 3.")
print("PASS: factorization and Rabin irreducibility checks over F_19.")
print("PASS: Z=1 is simple (derivative 16); Z=2 is exactly double.")
print("PASS: old Z^17+Z-2 model shares only Z=1 with the corrected polynomial.")
print("PASS: degree-34 resultant is coprime to 2 b^17+b-3.")
print("PASS: the specialized quadratic is nonzero on every pair from {0} union roots(P).")
print("Scope: conditional finite arithmetic only. The prior residue reduction,")
print("common-root/Hensel bridge across different Hasse derivatives, and a=0")
print("exceptional branch remain unproved by this verifier.")
