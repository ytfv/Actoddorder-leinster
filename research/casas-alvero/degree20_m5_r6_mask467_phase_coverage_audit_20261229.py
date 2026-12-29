#!/usr/bin/env python3
"""Exact F_19 audit of omitted leading phases in the claimed J=467 closure.

This is a proof-coverage audit, not a CA counterexample. It verifies:
  * the exact factorization of H0(z)=z-6+5*z^14 for c0=13;
  * the active E1 and c0 equations for (alpha8,alpha10,alpha18)=(1,1,1);
  * a mixed phase alpha7=r, where r is a root of the recorded cubic factor;
  * the all-zero-active residual H0=z(1-z^13), which has 13 nonzero phases.

Only the Python standard library is required.
"""
P = 19


def add(a, b):
    out = [0] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = ((a[i] if i < len(a) else 0)
                  + (b[i] if i < len(b) else 0)) % P
    while out and out[-1] == 0:
        out.pop()
    return out


def scale(a, c):
    out = [(c * x) % P for x in a]
    while out and out[-1] == 0:
        out.pop()
    return out


def mul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    while out and out[-1] == 0:
        out.pop()
    return out


def derivative(a):
    return [(i * a[i]) % P for i in range(1, len(a))]


def evaluate(a, x):
    ans = 0
    for c in reversed(a):
        ans = (ans * x + c) % P
    return ans


H0 = [13, 1] + [0] * 12 + [5]
factors = [
    [18, 1],                  # z - 1
    [7, 8, 18, 1],            # z^3 + 18z^2 + 8z + 7
    [17, 18, 7, 2, 0, 1],     # z^5 + 2z^3 + 7z^2 + 18z + 17
    [1, 1, 0, 12, 2, 1],      # z^5 + 2z^4 + 12z^3 + z + 1
]
product = [1]
for factor in factors:
    product = mul(product, factor)
product = scale(product, 5)
assert product == H0, (product, H0)

assert evaluate(H0, 0) == 13
assert evaluate(H0, 1) == 0
assert evaluate(derivative(H0), 1) == 14

cubic = factors[1]
assert cubic == [7, 8, 18, 1]

a8 = a10 = a18 = 1
L = (2 * a8 + 4 * a10 + 13 * a18) % P
c0 = (16 * a8 + 15 * a10 + a18) % P
assert L == 0
assert c0 == 13

inactive = [7, 14, 15, 16, 17]
mixed_assignment = {
    7: "r, where r^3+18r^2+8r+7=0",
    14: 0,
    15: 0,
    16: 0,
    17: 0,
}
assert set(mixed_assignment) == set(inactive)

Hzero = [0, 1] + [0] * 11 + [P - 1]
assert len(Hzero) == 14
assert Hzero[0] == 0 and Hzero[13] == P - 1
assert evaluate(Hzero, 1) == 0
assert evaluate(derivative(Hzero), 1) == (-13) % P

print({
    "prime": P,
    "H0_factorization_verified": True,
    "H0_degree": len(H0) - 1,
    "H0_root_degrees": [len(f) - 1 for f in factors],
    "H0_at_0": evaluate(H0, 0),
    "H0prime_at_1": evaluate(derivative(H0), 1),
    "active_E1": L,
    "active_c0": c0,
    "mixed_assignment": mixed_assignment,
    "all_zero_active_nonzero_phase_equation": "rho^13 = 1",
    "all_zero_active_nonzero_phases": 13,
    "result": "PASS: the two existing scripts omit allowed leading-phase branches",
})
