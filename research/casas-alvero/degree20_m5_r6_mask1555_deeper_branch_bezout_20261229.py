#!/usr/bin/env python3
"""Exact conditional exclusion for the all-zero outer-phase subbranch of M=5, r=6, J=1555.

Uses only the Python standard library. Reconstructs the exact binomial-basis
recurrence, the E_1,...,E_5 homogeneous forms over F_19, and 511 modular
Bezout identities excluding every assignment of the unique deeper root t
to a nonempty subset of the free witnesses. This is deliberately only the
all-free-phases-zero subbranch; it does not claim to close the c0=0 branch.
"""
from itertools import product
from math import comb
from pathlib import Path
import json

N, M, P = 20, 5, 19
FREE = (7, 8, 10, 11, 12, 13, 16, 17, 18)
MARKED = set(range(5, 19)) - set(FREE)
ZERO = (0,) * len(FREE)
POS = {i: k for k, i in enumerate(FREE)}


def padd(a, b, scale=1):
    out = dict(a)
    for e, c in b.items():
        v = out.get(e, 0) + scale * c
        if v:
            out[e] = v
        else:
            out.pop(e, None)
    return out


def pscale(a, k):
    return {e: c * k for e, c in a.items() if c * k}


def pmul(a, b, degree):
    out = {}
    for e, x in a.items():
        for f, y in b.items():
            g = tuple(xi + yi for xi, yi in zip(e, f))
            if sum(g) <= degree:
                out[g] = out.get(g, 0) + x * y
    return {e: c for e, c in out.items() if c}


def ypower(i, exponent, degree):
    if i in MARKED:
        return {ZERO: 1}
    if exponent > degree:
        return {}
    e = [0] * len(FREE)
    e[POS[i]] = exponent
    return {tuple(e): 1}


def derive_homogeneous_E(degree=5):
    b = {20: {ZERO: 1}, 19: {ZERO: -1}}
    for i in range(18, 4, -1):
        s = {}
        for j in range(i + 1, 21):
            term = pmul(b[j], ypower(i, j - i, degree), degree)
            s = padd(s, pscale(term, comb(20 - i, j - i)))
        b[i] = pscale(s, -1)
    E = {ZERO: -1}
    for i in range(5, 19):
        E = padd(E, pscale(b[i], comb(20, i) // 19))
    homogeneous = {d: {} for d in range(degree + 1)}
    for exponent, coefficient in E.items():
        d = sum(exponent)
        if coefficient % 19:
            homogeneous[d][exponent] = coefficient % 19
    return E, homogeneous


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def add_z(a, b, scale=1):
    out = [0] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = (a[i] if i < len(a) else 0) + scale * (
            b[i] if i < len(b) else 0
        )
    return trim(out)


def scale_z(a, k):
    return trim([x * k for x in a])


def mul_z(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def power_z(a, n):
    out = [1]
    while n:
        if n & 1:
            out = mul_z(out, a)
        n >>= 1
        if n:
            a = mul_z(a, a)
    return out


def shift_z(a, n):
    return [0] * n + a


def descend_deep_subset(subset):
    """Put y_i=1 on MARKED, y_i=t on subset, and y_i=0 otherwise."""
    b = {20: [1], 19: [-1]}
    for i in range(18, 4, -1):
        if i in MARKED:
            yi = [1]
        elif i in subset:
            yi = [0, 1]
        else:
            yi = [0]
        s = []
        for j in range(i + 1, 21):
            s = add_z(
                s,
                scale_z(mul_z(b[j], power_z(yi, j - i)), comb(20 - i, j - i)),
            )
        b[i] = scale_z(s, -1)
    E = [-1]
    for i in range(5, 19):
        E = add_z(E, scale_z(b[i], comb(20, i) // 19))
    F = []
    for i in range(5, 21):
        F = add_z(F, shift_z(scale_z(b[i], comb(20, i)), i - 5))
    return trim(E), trim(F)


def mod_trim(a, p):
    a = [x % p for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def divrem(a, b, p):
    a, b = mod_trim(a, p), mod_trim(b, p)
    if not b:
        raise ZeroDivisionError
    q = [0] * max(0, len(a) - len(b) + 1)
    inv_lc = pow(b[-1], -1, p)
    while a and len(a) >= len(b):
        k = len(a) - len(b)
        c = a[-1] * inv_lc % p
        q[k] = c
        for j, d in enumerate(b):
            a[k + j] = (a[k + j] - c * d) % p
        a = mod_trim(a, p)
    return mod_trim(q, p), a


def mul_mod(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return mod_trim(out, p)


def add_mod(a, b, p, scale=1):
    out = [0] * max(len(a), len(b))
    for i in range(len(out)):
        out[i] = (
            (a[i] if i < len(a) else 0)
            + scale * (b[i] if i < len(b) else 0)
        ) % p
    return mod_trim(out, p)


def xgcd(a, b, p):
    r0, r1 = mod_trim(a, p), mod_trim(b, p)
    s0, s1, t0, t1 = [1], [0], [0], [1]
    while r1:
        q, r = divrem(r0, r1, p)
        r0, r1 = r1, r
        s0, s1 = s1, add_mod(s0, mul_mod(q, s1, p), p, -1)
        t0, t1 = t1, add_mod(t0, mul_mod(q, t1, p), p, -1)
    if not r0:
        return [], [], []
    unit = pow(r0[-1], -1, p)
    return (
        mod_trim([x * unit for x in r0], p),
        mod_trim([x * unit for x in s0], p),
        mod_trim([x * unit for x in t0], p),
    )


PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
    59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113,
    127, 131, 137, 139, 149, 151, 157, 163, 167, 173, 179, 181,
    191, 193, 197, 199,
)


def find_bezout(E, F):
    degree_E, degree_F = len(E) - 1, len(F) - 1
    for p in PRIMES:
        Ep, Fp = mod_trim(E, p), mod_trim(F, p)
        if len(Ep) - 1 != degree_E or len(Fp) - 1 != degree_F:
            continue
        gcd, U, V = xgcd(Ep, Fp, p)
        if gcd == [1] and add_mod(mul_mod(U, Ep, p), mul_mod(V, Fp, p), p) == [1]:
            return p, U, V
    raise AssertionError(
        f"No good-prime Bezout certificate: deg(E)={degree_E}, deg(F)={degree_F}"
    )


def specialize(homogeneous, fixed_zero):
    out = {}
    for exponent, coefficient in homogeneous.items():
        if any(exponent[POS[i]] for i in fixed_zero):
            continue
        out[exponent] = coefficient % 19
    return {e: c for e, c in out.items() if c}


def verify_phase_reductions():
    _, H = derive_homogeneous_E(5)
    assert H[1] == {
        (0, 1, 0, 0, 0, 0, 0, 0, 0): 8,
        (0, 0, 0, 0, 0, 0, 0, 0, 1): 11,
    }
    expected_E2 = {
        (1, 1, 0, 0, 0, 0, 0, 0, 0): 1,
        (2, 0, 0, 0, 0, 0, 0, 0, 0): 9,
        (0, 1, 0, 0, 0, 0, 0, 0, 1): 7,
        (0, 0, 0, 0, 0, 1, 0, 0, 1): 13,
        (0, 0, 0, 0, 0, 2, 0, 0, 0): 3,
        (0, 0, 0, 0, 0, 0, 0, 1, 1): 13,
        (0, 0, 0, 0, 0, 0, 0, 2, 0): 3,
        (0, 0, 0, 0, 0, 0, 0, 0, 2): 4,
    }
    assert H[2] == expected_E2
    assert specialize(H[3], {7, 8, 13, 17, 18}) == {
        (0, 0, 0, 0, 3, 0, 0, 0, 0): 1,
        (0, 0, 0, 0, 0, 0, 3, 0, 0): 11,
    }
    assert specialize(H[4], {7, 8, 12, 13, 16, 17, 18}) == {
        (0, 0, 0, 4, 0, 0, 0, 0, 0): 11,
    }
    assert specialize(H[5], {7, 8, 11, 12, 13, 16, 17, 18}) == {
        (0, 0, 5, 0, 0, 0, 0, 0, 0): 3,
    }
    # Phi_13 is irreducible over F_19 because ord_13(19)=12.
    assert [pow(19, k, 13) for k in range(1, 13)] == [
        6, 10, 8, 9, 2, 12, 7, 3, 5, 4, 11, 1
    ]
    # In particular, 12 is not in the group of thirteenth roots of unity.
    assert pow(12, 13, 19) == 12 and 12 != 1


def make_certificate():
    verify_phase_reductions()
    rows = []
    for mask in range(1, 1 << len(FREE)):
        subset = {FREE[i] for i in range(len(FREE)) if (mask >> i) & 1}
        E, F = descend_deep_subset(subset)
        p, U, V = find_bezout(E, F)
        rows.append({
            "mask": mask,
            "deep_indices": sorted(subset),
            "prime": p,
            "degree_E": len(E) - 1,
            "degree_F": len(F) - 1,
            "U": U,
            "V": V,
        })
    E_empty, _ = descend_deep_subset(set())
    assert E_empty == [17665471255]
    return {
        "schema": "degree20-m5-r6-J1555-deeper-root-bezout-v1",
        "base_prime_for_phase_reductions": 19,
        "free_indices": list(FREE),
        "marked_indices": sorted(MARKED),
        "empty_subset_E": [str(x) for x in E_empty],
        "nonempty_assignments": len(rows),
        "rows": rows,
    }


def verify_certificate(cert):
    assert cert["schema"] == "degree20-m5-r6-J1555-deeper-root-bezout-v1"
    assert cert["free_indices"] == list(FREE)
    assert cert["marked_indices"] == sorted(MARKED)
    assert cert["empty_subset_E"] == ["17665471255"]
    assert cert["nonempty_assignments"] == 511
    assert len(cert["rows"]) == 511
    seen = set()
    for row in cert["rows"]:
        mask = row["mask"]
        assert 1 <= mask < (1 << len(FREE)) and mask not in seen
        seen.add(mask)
        subset = {FREE[i] for i in range(len(FREE)) if (mask >> i) & 1}
        assert row["deep_indices"] == sorted(subset)
        E, F = descend_deep_subset(subset)
        p = row["prime"]
        assert len(E) - 1 == row["degree_E"]
        assert len(F) - 1 == row["degree_F"]
        Ep, Fp = mod_trim(E, p), mod_trim(F, p)
        assert len(Ep) - 1 == len(E) - 1
        assert len(Fp) - 1 == len(F) - 1
        U, V = row["U"], row["V"]
        assert add_mod(mul_mod(U, Ep, p), mul_mod(V, Fp, p), p) == [1]
    assert seen == set(range(1, 1 << len(FREE)))


def main():
    cert = make_certificate()
    verify_certificate(cert)
    path = Path(__file__).with_name(
        "degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.json"
    )
    path.write_text(json.dumps(cert, separators=(",", ":")) + "\n")
    primes = sorted({row["prime"] for row in cert["rows"]})
    print(json.dumps({
        "status": "PASS: all-zero outer-phase subbranch of J=1555 excluded",
        "scope": "conditional: every free witness has zero outer phase",
        "nonempty_deep_root_assignments": len(cert["rows"]),
        "empty_assignment_E": cert["empty_subset_E"],
        "prime_counts": {
            str(p): sum(row["prime"] == p for row in cert["rows"])
            for p in primes
        },
        "max_bezout_degree": max(
            max(len(row["U"]), len(row["V"])) - 1 for row in cert["rows"]
        ),
        "certificate": path.name,
    }, indent=2))


if __name__ == "__main__":
    main()
