#!/usr/bin/env python3
"""Exact elimination of every degree-20 support stratum of size three.

For each 1 <= r < s < t <= 18, eliminate A,B,C and the order-s witness v
for P=X^20+A X^r+B X^s+C X^t. This gives necessary univariate equations
F(w)=G(w)=0. Verify gcd_Q[w](F,G)=1 and record modular gcd certificates.
"""
from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

import sympy as sp

DEGREE = 20
W, V = sp.symbols("w v")
PRIMES = (
    1000003, 1000033, 1000037, 1000039, 1000081,
    1000099, 1000117, 1000121, 1000133, 1000151,
    1000159, 1000171, 1000183, 1000187, 1000193,
)


def primitive_integer(poly: sp.Poly) -> sp.Poly:
    _, integral = poly.clear_denoms(convert=True)
    _, primitive = integral.primitive()
    if primitive.LC() < 0:
        primitive = -primitive
    return sp.Poly(primitive, poly.gens[0], domain=sp.ZZ)


def trim_mod(a: list[int]) -> list[int]:
    while a and a[-1] == 0:
        a.pop()
    return a


def rem_mod(a: list[int], b: list[int], p: int) -> list[int]:
    a = trim_mod(a[:])
    b = trim_mod(b[:])
    if not b:
        raise ZeroDivisionError("zero polynomial divisor")
    inv_lc = pow(b[-1], -1, p)
    while len(a) >= len(b):
        q = a[-1] * inv_lc % p
        shift = len(a) - len(b)
        for j, bj in enumerate(b):
            a[shift + j] = (a[shift + j] - q * bj) % p
        trim_mod(a)
    return a


def modular_gcd_degree(f: sp.Poly, g: sp.Poly, p: int) -> int:
    a = trim_mod([int(c) % p for c in reversed(f.all_coeffs())])
    b = trim_mod([int(c) % p for c in reversed(g.all_coeffs())])
    if not a or not b:
        raise ValueError("unexpected zero reduction")
    while b:
        a, b = b, rem_mod(a, b, p)
    if not a:
        raise ValueError("unexpected zero gcd")
    return len(a) - 1


def build_reduced_pair(r: int, s: int, t: int) -> tuple[sp.Poly, sp.Poly]:
    alpha = sp.binomial(s, r)
    beta = sp.binomial(DEGREE, r)
    gamma = sp.binomial(t, r)
    leading_t = sp.binomial(DEGREE, t)
    leading_s = sp.binomial(DEGREE, s)
    cross_st = sp.binomial(t, s)
    if alpha == 1:
        raise AssertionError("binomial(s,r)-1 must be nonzero for s>r")

    # D^[t]P(w)=0 gives C(w)=-binom(20,t) w^(20-t).
    C = -leading_t * W ** (DEGREE - t)

    # A+B+C=-1 and A+alpha*B+gamma*C=-beta, hence
    # (alpha-1)B+(gamma-1)C=1-beta. The minus sign below is essential.
    B = sp.cancel((1 - beta - (gamma - 1) * C) / (alpha - 1))
    A = sp.cancel(-1 - B - C)

    F_expr = sp.together(
        (1 - leading_t) * W ** (DEGREE - r) + A + B * W ** (s - r)
    )
    F_num, F_den = sp.fraction(F_expr)
    if F_den == 0:
        raise AssertionError("zero denominator in F")
    F = sp.Poly(F_num, W, domain=sp.QQ)

    G0 = sp.Poly(
        V ** DEGREE + A * V ** r + B * V ** s + C * V ** t,
        V, domain=sp.QQ[W],
    )
    G1 = sp.Poly(
        leading_s * V ** (DEGREE - s) + B
        + cross_st * C * V ** (t - s),
        V, domain=sp.QQ[W],
    )
    G = sp.Poly(G0.resultant(G1), W, domain=sp.QQ)
    if F.is_zero or G.is_zero:
        raise AssertionError(f"unexpected zero elimination polynomial for {(r,s,t)}")
    return F, G


def certify_support(r: int, s: int, t: int) -> dict[str, object]:
    F, G = build_reduced_pair(r, s, t)
    gcd_q = sp.gcd(F, G)
    if gcd_q.degree() != 0:
        raise AssertionError(
            f"nontrivial Q[w] gcd for support {(r,s,t)}: {gcd_q.as_expr()}"
        )

    Fz, Gz = primitive_integer(F), primitive_integer(G)
    prime_used = None
    modular_degree = None
    for p in PRIMES:
        if int(Fz.LC()) % p == 0 or int(Gz.LC()) % p == 0:
            continue
        d = modular_gcd_degree(Fz, Gz, p)
        if d == 0:
            prime_used, modular_degree = p, d
            break
    if prime_used is None:
        raise AssertionError(f"no modular coprimality witness found for {(r,s,t)}")

    return {
        "r": r, "s": s, "t": t,
        "degree_F": F.degree(), "degree_G": G.degree(),
        "degree_gcd_Q": gcd_q.degree(),
        "prime": prime_used, "degree_gcd_mod_p": modular_degree,
        "lc_F_mod_p": int(Fz.LC()) % prime_used,
        "lc_G_mod_p": int(Gz.LC()) % prime_used,
        "F_mod_p_ascending": ",".join(
            str(int(c) % prime_used) for c in reversed(Fz.all_coeffs())
        ),
        "G_mod_p_ascending": ",".join(
            str(int(c) % prime_used) for c in reversed(Gz.all_coeffs())
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--r-min", type=int, default=1)
    parser.add_argument("--r-max", type=int, default=16)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    if not (1 <= args.r_min <= args.r_max <= 16):
        parser.error("require 1 <= r-min <= r-max <= 16")

    rows: list[dict[str, object]] = []
    for r in range(args.r_min, args.r_max + 1):
        count_before = len(rows)
        for s in range(r + 1, DEGREE - 1):
            for t in range(s + 1, DEGREE - 1):
                rows.append(certify_support(r, s, t))
        print(f"r={r}: certified {len(rows)-count_before} supports", flush=True)

    expected = sum(
        math.comb(DEGREE - 2 - r, 2)
        for r in range(args.r_min, args.r_max + 1)
    )
    if len(rows) != expected:
        raise AssertionError(f"expected {expected} supports, obtained {len(rows)}")
    if any(row["degree_gcd_Q"] != 0 or row["degree_gcd_mod_p"] != 0 for row in rows):
        raise AssertionError("a support was not excluded")

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

    print(f"PASS: all {len(rows)} support triples have gcd_Q[w](F,G)=1.")
    print("PASS: every case also has a degree-preserving modular gcd-1 certificate.")


if __name__ == "__main__":
    main()
