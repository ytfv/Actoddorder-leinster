#!/usr/bin/env python3
"""Degree-20 support-five finite-field frontier; deliberately not a full exclusion.

The all-roots minimum-valuation descent in attack-07-four-support-exclusion.md
extends to any finite centred support. This script explores its next case:
all 8,568 five-element supports in {2,...,19}.

It applies conservative exact singleton/pair obstructions in characteristics
2, 5, 17, 19 and 3. It then checks the 16 candidates whose eligible support
modulo 13 has size three using exact resultant gcds. The remaining 38
candidates have four eligible indices modulo 13 and are left unresolved.
No claim is made that degree-20 support size five is excluded.

Requires SymPy 1.14.0.
"""
from __future__ import annotations

import argparse
import itertools
import json
from math import comb, gcd
from pathlib import Path

import sympy as sp

DEGREE = 20
PRUNING_PRIMES = (2, 5, 17, 19, 3)
FINAL_PRIME = 13
X, Y = sp.symbols("x y")


def singleton_possible(m: int, prime: int) -> bool:
    """Exact singleton-support criterion in characteristic prime."""
    return comb(DEGREE, m) % prime == 1


def pair_possible(a: int, b: int, prime: int) -> bool:
    """Conservative necessary test for a two-term residual support.

    A false result is a valid exclusion. The degenerate linear equation
    (K-A)=0 is retained whenever it is consistent, without imposing the
    additional power relation; this can only create false positives.
    """
    if not (2 <= a < b <= DEGREE - 1):
        raise ValueError("require 2 <= a < b <= 19")
    A = comb(DEGREE, a) % prime
    B = comb(DEGREE, b) % prime
    K = comb(b, a) % prime
    if A == 0 or B == 0:
        raise ValueError("pair indices must survive binomial pruning")

    v = ((A - 1) * pow(B, -1, prime)) % prime
    if v == 0:
        return False
    denominator = (K - A) % prime
    numerator = (v - A + 1) % prime
    if denominator == 0:
        return numerator == 0

    t = (numerator * pow(denominator, -1, prime)) % prime
    u = (A * t - A + 1) % prime
    if t == 0 or u == 0:
        return False
    h = gcd(b, b - a)
    return pow(t, b // h, prime) == pow(u, (b - a) // h, prime)


def residual_subset_may_be_ca(T: tuple[int, ...], prime: int) -> bool:
    """Conservative support test; supports of size >=3 are retained."""
    T = tuple(sorted(T))
    if not T:
        return False
    if len(T) == 1:
        return singleton_possible(T[0], prime)
    if len(T) == 2:
        return pair_possible(T[0], T[1], prime)
    return True


def support_retained(S: tuple[int, ...], prime: int) -> bool:
    """Whether some nonempty residual subset of S survives this prime."""
    eligible = tuple(m for m in S if comb(DEGREE, m) % prime != 0)
    return any(
        residual_subset_may_be_ca(T, prime)
        for size in range(1, len(eligible) + 1)
        for T in itertools.combinations(eligible, size)
    )


def support_sieve() -> tuple[list[dict], list[tuple[int, ...]]]:
    """Enumerate every size-five support and apply all pruning primes."""
    all_supports = list(itertools.combinations(range(2, DEGREE), 5))
    current = all_supports
    stages = []
    for prime in PRUNING_PRIMES:
        current = [S for S in current if support_retained(S, prime)]
        stages.append({"prime": prime, "survivors": len(current)})
    return stages, current


def triple_equations(
    support: tuple[int, int, int], prime: int
) -> tuple[sp.Symbol, sp.Symbol, tuple[sp.Poly, sp.Poly, sp.Poly]]:
    """Build the three root equations from the triangular Hasse recurrence."""
    support = tuple(support)
    if len(support) != 3 or tuple(sorted(support)) != support:
        raise ValueError("support must be a strictly increasing triple")
    if not (2 <= support[0] < support[1] < support[2] <= 19):
        raise ValueError("support indices must lie in 2,...,19")
    if any(comb(DEGREE, m) % prime == 0 for m in support):
        raise ValueError("every support index must survive binomial pruning")

    a, b, c = support
    witnesses = (sp.Integer(1), X, Y)
    exponents = (0, a, b, c)
    coefficients = [sp.Integer(1)]

    for k, mk in enumerate(support, start=1):
        theta = witnesses[k - 1]
        coefficient = -sum(
            sp.binomial(DEGREE - mi, mk - mi)
            * coefficients[i]
            * theta ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coefficients.append(sp.expand(coefficient))

    equations = []
    for theta in witnesses:
        # Divide f(theta) by theta^(20-c); each witness is nonzero because
        # the corresponding active coefficient survives modulo prime.
        value = theta**c + sum(
            coefficients[i + 1] * theta ** (c - support[i])
            for i in range(3)
        )
        equations.append(sp.Poly(sp.expand(value), X, Y, domain=sp.GF(prime)))
    return X, Y, tuple(equations)


def triple_certificate(support: tuple[int, int, int], prime: int = FINAL_PRIME) -> dict:
    """Exclude a triple if two exact resultant projections are coprime."""
    x, y, equations = triple_equations(support, prime)
    f1, f2, f3 = (poly.as_expr() for poly in equations)
    r12 = sp.Poly(sp.resultant(f1, f2, y), x, domain=sp.GF(prime))
    r13 = sp.Poly(sp.resultant(f1, f3, y), x, domain=sp.GF(prime))
    if r12.is_zero or r13.is_zero:
        return {
            "support": list(support),
            "resultant_degrees": [
                None if r12.is_zero else r12.degree(),
                None if r13.is_zero else r13.degree(),
            ],
            "gcd_degree": None,
            "excluded": False,
        }
    common = sp.gcd(r12, r13)
    return {
        "support": list(support),
        "resultant_degrees": [r12.degree(), r13.degree()],
        "gcd_degree": common.degree(),
        "excluded": common.degree() == 0,
    }


def run_frontier() -> dict:
    """Return a reproducible, conservative support-five frontier."""
    stages, candidates = support_sieve()
    if stages != [
        {"prime": 2, "survivors": 4200},
        {"prime": 5, "survivors": 1184},
        {"prime": 17, "survivors": 415},
        {"prime": 19, "survivors": 58},
        {"prime": 3, "survivors": 54},
    ]:
        raise AssertionError(f"unexpected sieve stages: {stages}")

    excluded = []
    unresolved = []
    certificates: dict[tuple[int, ...], dict] = {}
    for S in candidates:
        eligible = tuple(m for m in S if comb(DEGREE, m) % FINAL_PRIME != 0)
        if len(eligible) != 3:
            unresolved.append({
                "original_support": list(S),
                "eligible_support_mod_13": list(eligible),
                "reason": "four eligible indices remain; size-four system not certified",
            })
            continue

        singleton_candidates = [
            m for m in eligible if singleton_possible(m, FINAL_PRIME)
        ]
        pair_candidates = [
            list(pair) for pair in itertools.combinations(eligible, 2)
            if pair_possible(*pair, FINAL_PRIME)
        ]
        certificate = certificates.get(eligible)
        if certificate is None:
            certificate = triple_certificate(eligible, FINAL_PRIME)
            certificates[eligible] = certificate

        if not singleton_candidates and not pair_candidates and certificate["excluded"]:
            excluded.append({
                "original_support": list(S),
                "eligible_support_mod_13": list(eligible),
                "triple_certificate": certificate,
            })
        else:
            unresolved.append({
                "original_support": list(S),
                "eligible_support_mod_13": list(eligible),
                "singleton_candidates": singleton_candidates,
                "pair_candidates": pair_candidates,
                "triple_certificate": certificate,
            })

    residual_size_counts = {
        str(size): sum(
            1 for S in candidates
            if sum(1 for m in S if comb(DEGREE, m) % FINAL_PRIME != 0) == size
        )
        for size in range(1, 6)
    }
    return {
        "degree": DEGREE,
        "original_support_size": 5,
        "total_supports": comb(18, 5),
        "pruning_stages": stages,
        "candidates_after_pruning": len(candidates),
        "mod_13_eligible_size_counts": residual_size_counts,
        "eliminated_by_mod_13_triple_certificates": len(excluded),
        "unresolved_supports": len(unresolved),
        "unique_mod_13_triple_certificates": list(certificates.values()),
        "eliminated_cases": excluded,
        "unresolved_cases": unresolved,
        "status": "exploratory frontier only; support size five is not excluded",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, default=None)
    args = parser.parse_args()
    result = run_frontier()
    summary = {key: value for key, value in result.items()
               if key not in {"eliminated_cases", "unresolved_cases"}}
    print(json.dumps(summary, indent=2))
    if args.json is not None:
        args.json.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        print(f"wrote {args.json}")


if __name__ == "__main__":
    main()
