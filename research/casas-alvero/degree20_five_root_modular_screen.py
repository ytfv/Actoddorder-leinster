#!/usr/bin/env python3
"""Independent modular check of all degree-20 five-root witness systems.

Uses sparse bivariate polynomials and a fraction-free Sylvester determinant
(Bareiss) over F_p. It checks the order 18, 17 and 16 conditions after the
order-19 centroid has been translated to zero. No external root-multiplicity
bound is used: five positive multiplicities summing to 20 are all at most 16.
"""
from __future__ import annotations

import argparse
import json
from itertools import product

PRIMES = (19, 23, 17, 29, 31)
Bi = dict[tuple[int, int], int]
Uni = tuple[int, ...]


def profiles(total=20, ceiling=16, parts=5):
    if parts == 0:
        return [()] if total == 0 else []
    return [
        (a,) + tail
        for a in range(min(total, ceiling), 0, -1)
        for tail in profiles(total - a, a, parts - 1)
    ]


def configurations():
    """Centroid root, root scaled to 1, then the other roots up to S_3."""
    out = set()
    for profile in profiles():
        for i, m0 in enumerate(profile):
            rest = list(profile)
            rest.pop(i)
            for j, m1 in enumerate(rest):
                other = rest.copy()
                other.pop(j)
                out.add((m0, m1, *sorted(other, reverse=True)))
    return sorted(out)


def ut(a, p):
    a = [int(x) % p for x in a]
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def ua(a, b, p):
    n = max(len(a), len(b))
    return ut([(a[i] if i < len(a) else 0) +
               (b[i] if i < len(b) else 0) for i in range(n)], p)


def us(a, b, p):
    n = max(len(a), len(b))
    return ut([(a[i] if i < len(a) else 0) -
               (b[i] if i < len(b) else 0) for i in range(n)], p)


def um(a, b, p):
    if not a or not b:
        return ()
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] = (c[i + j] + x * y) % p
    return ut(c, p)


def udiv(a, b, p):
    a, b = list(ut(a, p)), ut(b, p)
    if not b:
        raise ZeroDivisionError
    if len(a) < len(b):
        return (), tuple(a)
    q = [0] * (len(a) - len(b) + 1)
    ilc = pow(b[-1], -1, p)
    while len(a) >= len(b) and a:
        k = len(a) - len(b)
        c = a[-1] * ilc % p
        q[k] = c
        for j, v in enumerate(b):
            a[k + j] = (a[k + j] - c * v) % p
        while a and a[-1] == 0:
            a.pop()
    return ut(q, p), ut(a, p)


def ugcd(a, b, p):
    a, b = ut(a, p), ut(b, p)
    while b:
        _, r = udiv(a, b, p)
        a, b = b, r
    return ut([x * pow(a[-1], -1, p) for x in a], p) if a else ()


def upow(a, n, p):
    r = (1,)
    while n:
        if n & 1:
            r = um(r, a, p)
        n //= 2
        if n:
            a = um(a, a, p)
    return r


def bt(a, p):
    return {k: v % p for k, v in a.items() if v % p}


def ba(a, b, p):
    c = dict(a)
    for k, v in b.items():
        c[k] = c.get(k, 0) + v
    return bt(c, p)


def bn(a, p):
    return bt({k: -v for k, v in a.items()}, p)


def bs(a, b, p):
    return ba(a, bn(b, p), p)


def bm(a, b, p):
    c = {}
    for (i, j), x in a.items():
        for (k, ell), y in b.items():
            key = (i + k, j + ell)
            c[key] = c.get(key, 0) + x * y
    return bt(c, p)


def bscale(a, c, p):
    return bt({k: c * v for k, v in a.items()}, p)


ZERO: Bi = {}
ONE: Bi = {(0, 0): 1}
X: Bi = {(1, 0): 1}
Y: Bi = {(0, 1): 1}


def root_positions(m, p):
    # Centroid relation: m[1] + m[2]x + m[3]y + m[4]z = 0.
    z_num = ba(ba(bscale(ONE, m[1], p),
                  bscale(X, m[2], p), p),
               bscale(Y, m[3], p), p)
    z = bscale(z_num, -pow(m[4], -1, p), p)
    return [ZERO, ONE, X, Y, z]


def elementary(m, roots, j, order, p):
    e = [ONE] + [ZERO.copy() for _ in range(order)]
    for ell in range(5):
        if ell == j:
            continue
        difference = bs(roots[j], roots[ell], p)
        for _ in range(m[ell]):
            for k in range(order, 0, -1):
                e[k] = ba(e[k], bm(difference, e[k - 1], p), p)
    return e[order]


def y_coefficients(f, p):
    if not f:
        return []
    degree = max(j for _, j in f)
    rows = [{} for _ in range(degree + 1)]
    for (i, j), c in f.items():
        rows[j][i] = c
    return [
        ut([row.get(i, 0) for i in range(max(row, default=-1) + 1)], p)
        for row in rows
    ]


def bareiss_det(matrix, p):
    n = len(matrix)
    if n == 0:
        return (1,)
    a = [[ut(v, p) for v in row] for row in matrix]
    sign, previous = 1, (1,)
    for k in range(n - 1):
        pivot_row = next((i for i in range(k, n) if a[i][k]), None)
        if pivot_row is None:
            return ()
        if pivot_row != k:
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = us(um(pivot, a[i][j], p),
                               um(a[i][k], a[k][j], p), p)
                q, r = udiv(numerator, previous, p)
                if r:
                    raise ArithmeticError("non-exact Bareiss division")
                a[i][j] = q
        for i in range(k + 1, n):
            a[i][k] = ()
        previous = pivot
    return ut([sign * c for c in a[-1][-1]], p)


def resultant_y(f, g, p):
    if not f or not g:
        return ()
    cf, cg = y_coefficients(f, p), y_coefficients(g, p)
    while cf and not cf[-1]:
        cf.pop()
    while cg and not cg[-1]:
        cg.pop()
    if not cf or not cg:
        return ()
    m, n = len(cf) - 1, len(cg) - 1
    if m == 0:
        return upow(cf[0], n, p)
    if n == 0:
        return upow(cg[0], m, p)
    fd, gd = list(reversed(cf)), list(reversed(cg))
    matrix = []
    for shift in range(n):
        matrix.append([()] * shift + fd + [()] * (n - 1 - shift))
    for shift in range(m):
        matrix.append([()] * shift + gd + [()] * (m - 1 - shift))
    return bareiss_det(matrix, p)


def config_resultants(m, p):
    roots = root_positions(m, p)
    polys = {}
    for s, name in ((2, "P2"), (3, "P3"), (4, "P4")):
        for j in range(5):
            polys[name, j] = elementary(m, roots, j, s, p)
    result = {}
    for label, left, right in (
        ("R23", "P2", "P3"),
        ("R24", "P2", "P4"),
        ("R34", "P3", "P4"),
    ):
        for j in range(5):
            for k in range(5):
                result[label, j, k] = resultant_y(
                    polys[left, j], polys[right, k], p
                )
    return result


def first_coprime(resultants, witnesses, p):
    a, b, c = witnesses
    r23 = resultants["R23", a, b]
    r24 = resultants["R24", a, c]
    r34 = resultants["R34", b, c]
    for n1, n2, f, g in (
        ("R23", "R24", r23, r24),
        ("R23", "R34", r23, r34),
        ("R24", "R34", r24, r34),
    ):
        if f and g and len(ugcd(f, g, p)) == 1:
            return (n1, n2, len(f) - 1, len(g) - 1)
    return None


def run_screen():
    configs = configurations()
    cases = [(m, w) for m in configs for w in product(range(5), repeat=3)]
    if len(profiles()) != 84 or len(configs) != 885 or len(cases) != 110_625:
        raise AssertionError("multiplicity/witness enumeration changed")
    remaining, counts, certificates = cases, {}, {}
    for p in PRIMES:
        cache = {
            m: config_resultants(m, p)
            for m in {config for config, _ in remaining}
        }
        next_remaining, removed = [], 0
        for case in remaining:
            m, witnesses = case
            cert = first_coprime(cache[m], witnesses, p)
            if cert is None:
                next_remaining.append(case)
            else:
                certificates[case] = (p, cert)
                removed += 1
        counts[p] = removed
        remaining = next_remaining
    return counts, certificates, remaining


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", help="write all case-by-case modular certificates")
    args = parser.parse_args()
    counts, certs, survivors = run_screen()
    print("five-root profiles:", len(profiles()))
    print("canonical multiplicity configurations:", len(configurations()))
    print("witness systems:", 110_625)
    print("excluded by prime:", json.dumps(counts, sort_keys=True))
    print("certificates:", len(certs), "survivors:", len(survivors))
    if len(certs) != 110_625 or survivors:
        raise SystemExit("finite-field screen is incomplete")
    if args.json:
        rows = []
        for (m, w), (p, cert) in sorted(certs.items()):
            rows.append({
                "multiplicities": list(m),
                "witnesses_orders_18_17_16": list(w),
                "prime": p,
                "coprime_resultants": list(cert[:2]),
                "resultant_degrees": list(cert[2:]),
            })
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(rows, handle, indent=2)
            handle.write("\n")
        print("wrote", args.json)


if __name__ == "__main__":
    main()
