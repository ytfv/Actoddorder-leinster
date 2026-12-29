#!/usr/bin/env python3
"""Valuation-certified finite-field exclusion of degree-20 support size four.

For each prime p, normalize by a nonzero root of minimum p-adic valuation
among all roots, not by an active derivative witness. Marashdeh's triangular
Hasse recurrence then gives a_m = binom(20,m) c_m with c_m p-integral.
The reduction remains a nontrivial Casas--Alvero polynomial.

The script enumerates all 3060 four-element supports, applies conservative
singleton/pair obstructions over F_2, F_5, F_17 and F_19, then excludes the
four survivors over F_13 by exact resultant/gcd certificates. All arithmetic
is exact; SymPy 1.14.0 is required.
"""
from __future__ import annotations

import argparse
from itertools import combinations
import json
from math import comb, gcd

import sympy as sp

D = 20
X, Y = sp.symbols("x y")
PRUNING_PRIMES = (2, 5, 17, 19)
FINAL_PRIME = 13


def singleton_possible(m: int, p: int) -> bool:
    """Necessary and sufficient test for CA with one nonleading term."""
    return comb(D, m) % p == 1


def pair_possible(a: int, b: int, p: int) -> bool:
    """Necessary test for a two-term support {a,b} over algebraic closure F_p.

    This deliberately keeps the degenerate case (K-A)=0 whenever the
    coefficient equation is consistent. Thus False is always a valid
    exclusion certificate; True may be conservative.
    """
    if not (2 <= a < b <= D - 1):
        raise ValueError("require 2 <= a < b <= 19")
    A = comb(D, a) % p
    B = comb(D, b) % p
    K = comb(b, a) % p
    if A == 0 or B == 0:
        raise ValueError("pair indices must survive binomial pruning")

    v = ((A - 1) * pow(B, -1, p)) % p
    if v == 0:
        return False
    denominator = (K - A) % p
    numerator = (v - A + 1) % p
    if denominator == 0:
        return numerator == 0

    t = (numerator * pow(denominator, -1, p)) % p
    u = (A * t - A + 1) % p
    if t == 0 or u == 0:
        return False
    g = gcd(b, b - a)
    return pow(t, b // g, p) == pow(u, (b - a) // g, p)


def residual_subset_may_be_ca(T: tuple[int, ...], p: int) -> bool:
    """Conservative test for a possible reduced support T over F_p."""
    T = tuple(sorted(T))
    if not T:
        return False
    if len(T) == 1:
        return singleton_possible(T[0], p)
    if len(T) == 2:
        return pair_possible(T[0], T[1], p)
    return True


def prime_retains_support(S: tuple[int, ...], p: int) -> bool:
    """Whether any nonempty residual support subset can survive modulo p."""
    eligible = tuple(m for m in S if comb(D, m) % p != 0)
    for size in range(1, len(eligible) + 1):
        for T in combinations(eligible, size):
            if residual_subset_may_be_ca(T, p):
                return True
    return False


def support_sieve() -> dict[str, object]:
    """Run the complete support-size-four sieve."""
    all_supports = list(combinations(range(2, D), 4))
    current = all_supports
    stages = []
    for p in PRUNING_PRIMES:
        current = [S for S in current if prime_retains_support(S, p)]
        stages.append({"prime": p, "survivors": len(current)})
    return {
        "total_supports": len(all_supports),
        "stages": stages,
        "survivors": current,
    }


def support3_equations_mod_p(
    support: tuple[int, int, int], p: int
) -> tuple[sp.Poly, sp.Poly, sp.Poly]:
    """Construct the three exact witness/root equations over F_p.

    The witness for H_{20-m1} is normalized to 1; the other two witnesses
    are x,y. No distinctness assumptions are imposed: x,y may coincide
    with 1 or with each other. For an actual support coefficient nonzero
    modulo p, its corresponding witness cannot be zero.
    """
    if len(support) != 3 or tuple(sorted(support)) != support:
        raise ValueError("support must be a strictly increasing triple")
    a, b, c = support
    if not (2 <= a < b < c <= D - 1):
        raise ValueError("support indices must lie in 2,...,19")
    if any(comb(D, m) % p == 0 for m in support):
        raise ValueError("each support index must survive binomial pruning")

    exponents = (0, a, b, c)
    witnesses = (sp.Integer(1), X, Y)
    coefficients = [sp.Integer(1)]

    for k, mk in enumerate(support, start=1):
        theta = witnesses[k - 1]
        coefficient = -sum(
            (comb(D - mi, mk - mi) % p)
            * coefficients[i]
            * theta ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coefficients.append(sp.expand(coefficient))

    equations = []
    for theta in witnesses:
        # f(theta)/theta^(20-c); theta is nonzero for a CA witness.
        equation = sp.expand(
            theta**c
            + sum(
                coefficients[i + 1] * theta ** (c - support[i])
                for i in range(3)
            )
        )
        equations.append(sp.Poly(equation, X, Y, domain=sp.GF(p)))
    return tuple(equations)


def triple_resultant_certificate(
    support: tuple[int, int, int], p: int = FINAL_PRIME
) -> dict[str, object]:
    """Exclude every witness assignment for a three-term support over F_p."""
    f1, f2, f3 = (
        poly.as_expr() for poly in support3_equations_mod_p(support, p)
    )
    r12 = sp.Poly(sp.resultant(f1, f2, Y), X, domain=sp.GF(p))
    r13 = sp.Poly(sp.resultant(f1, f3, Y), X, domain=sp.GF(p))
    if r12.is_zero or r13.is_zero:
        raise ArithmeticError(f"zero resultant for support {support}")
    common = sp.gcd(r12, r13)
    return {
        "support": list(support),
        "resultant_degrees": [r12.degree(), r13.degree()],
        "gcd_degree": common.degree(),
        "excluded": common.degree() == 0,
    }


def run() -> dict[str, object]:
    sieve = support_sieve()
    survivors = [tuple(S) for S in sieve["survivors"]]
    expected = [
        (3, 4, 10, 19),
        (3, 10, 16, 19),
        (4, 10, 17, 19),
        (10, 16, 17, 19),
    ]
    if survivors != expected:
        raise AssertionError(f"unexpected final supports: {survivors}")

    final_cases = []
    for S in survivors:
        residual = tuple(m for m in S if comb(D, m) % FINAL_PRIME != 0)
        if len(residual) != 3:
            raise AssertionError(f"unexpected residual support {S}: {residual}")

        singleton_checks = {
            str(m): singleton_possible(m, FINAL_PRIME) for m in residual
        }
        pair_checks = {
            f"{a},{b}": pair_possible(a, b, FINAL_PRIME)
            for a, b in combinations(residual, 2)
        }
        if any(singleton_checks.values()) or any(pair_checks.values()):
            raise AssertionError(
                f"proper subset not excluded for {S}: "
                f"{singleton_checks}, {pair_checks}"
            )

        triple = triple_resultant_certificate(residual, FINAL_PRIME)
        if not triple["excluded"]:
            raise AssertionError(f"triple not excluded: {triple}")
        final_cases.append({
            "original_support": list(S),
            "residual_support_mod_13": list(residual),
            "singleton_checks": singleton_checks,
            "pair_checks": pair_checks,
            "triple_resultant": triple,
        })

    return {
        "degree": D,
        "support_size": 4,
        "total_supports": sieve["total_supports"],
        "pruning_stages": sieve["stages"],
        "final_supports_after_2_5_17_19": [list(S) for S in survivors],
        "mod_13_certificates": final_cases,
        "status": "all 3060 support quadruples excluded",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", default=None)
    args = parser.parse_args()
    result = run()
    print(json.dumps(result, indent=2))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")


if __name__ == "__main__":
    main()
