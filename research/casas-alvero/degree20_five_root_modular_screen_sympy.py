"""Independent SymPy implementation of the five-root modular exclusion.

This implementation does not import the sparse-polynomial/Bareiss code.
Resultants and gcds are computed by SymPy in exact finite-field arithmetic.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import product

import sympy as sp

PRIMES = (19, 23, 17, 29, 31)
X, Y = sp.symbols("x y")


@lru_cache(None)
def _profiles(total=20, ceiling=16, parts=5):
    if parts == 0:
        return [()] if total == 0 else []
    out = []
    for part in range(min(total, ceiling), 0, -1):
        for tail in _profiles(total - part, part, parts - 1):
            out.append((part,) + tail)
    return out


def configurations():
    result = set()
    for profile in _profiles():
        for i, m0 in enumerate(profile):
            remaining = list(profile)
            remaining.pop(i)
            for j, m1 in enumerate(remaining):
                others = remaining.copy()
                others.pop(j)
                result.add((m0, m1, *sorted(others, reverse=True)))
    return sorted(result)


def _root_polynomials(m, p):
    _, m1, m2, m3, m4 = m
    inv_m4 = pow(m4, -1, p)
    return [
        sp.Poly(0, X, Y, modulus=p),
        sp.Poly(1, X, Y, modulus=p),
        sp.Poly(X, X, Y, modulus=p),
        sp.Poly(Y, X, Y, modulus=p),
        sp.Poly(-(m1 + m2 * X + m3 * Y) * inv_m4, X, Y, modulus=p),
    ]


def _elementary(m, roots, j, order, p):
    e = [sp.Poly(1, X, Y, modulus=p)] + [
        sp.Poly(0, X, Y, modulus=p) for _ in range(order)
    ]
    for ell in range(5):
        if ell == j:
            continue
        difference = roots[j] - roots[ell]
        for _ in range(m[ell]):
            for k in range(order, 0, -1):
                e[k] = e[k] + difference * e[k - 1]
    return e[order]


def _configuration_resultants(m, p):
    roots = _root_polynomials(m, p)
    equations = {}
    for order, name in ((2, "P2"), (3, "P3"), (4, "P4")):
        for j in range(5):
            equations[name, j] = _elementary(m, roots, j, order, p)
    resultants = {}
    for label, left, right in (
        ("R23", "P2", "P3"),
        ("R24", "P2", "P4"),
        ("R34", "P3", "P4"),
    ):
        for j in range(5):
            for k in range(5):
                left_poly = sp.Poly(
                    equations[left, j].as_expr(),
                    Y,
                    domain=sp.GF(p).poly_ring(X),
                )
                right_poly = sp.Poly(
                    equations[right, k].as_expr(),
                    Y,
                    domain=sp.GF(p).poly_ring(X),
                )
                value = left_poly.resultant(right_poly)
                resultants[label, j, k] = sp.Poly(value, X, modulus=p)
    return resultants


def _first_coprime(resultants, witnesses):
    j18, j17, j16 = witnesses
    r23 = resultants["R23", j18, j17]
    r24 = resultants["R24", j18, j16]
    r34 = resultants["R34", j17, j16]
    for name1, name2, a, b in (
        ("R23", "R24", r23, r24),
        ("R23", "R34", r23, r34),
        ("R24", "R34", r24, r34),
    ):
        if a.is_zero or b.is_zero:
            continue
        if sp.gcd(a, b).degree() == 0:
            return (name1, name2, a.degree(), b.degree())
    return None


def run_screen_sympy():
    configs = configurations()
    cases = [
        (m, w)
        for m in configs
        for w in product(range(5), repeat=3)
    ]
    if len(_profiles()) != 84 or len(configs) != 885 or len(cases) != 110_625:
        raise AssertionError("multiplicity/witness enumeration changed")

    remaining, counts, certificates = cases, {}, {}
    for p in PRIMES:
        cache = {
            m: _configuration_resultants(m, p)
            for m in {config for config, _ in remaining}
        }
        next_remaining, removed = [], 0
        for case in remaining:
            m, witnesses = case
            cert = _first_coprime(cache[m], witnesses)
            if cert is None:
                next_remaining.append(case)
            else:
                certificates[case] = (p, cert)
                removed += 1
        counts[p] = removed
        remaining = next_remaining
    return counts, certificates, remaining


if __name__ == "__main__":
    counts, certificates, survivors = run_screen_sympy()
    print("profiles:", len(_profiles()))
    print("canonical configurations:", len(configurations()))
    print("excluded by prime:", counts)
    print("certificates:", len(certificates), "survivors:", len(survivors))
