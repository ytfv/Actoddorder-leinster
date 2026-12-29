#!/usr/bin/env python3
"""Exact/modular certificate for degree-20 support-three strata.

Requires SymPy. For each support {r,s,t} with 1 <= r < s < t <= 18
and r <= 10, this checks that the necessary univariate equations F(w)=0
and Res_v(G0(v,w), G1(v,w))=0 have no common root.

The integer resultant is computed over ZZ[w]. A modular resultant is
computed over GF(p)[w]. The script checks that both polynomial degrees are
preserved modulo p and that the modular gcd is 1. By Gauss' lemma, a
nonconstant common factor over Q would then remain nonconstant modulo p,
contradicting the modular gcd certificate.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys

import sympy as sp
from sympy.polys.domains import GF, ZZ

w, v = sp.symbols("w v")


def certificate(r: int, s: int, t: int, p: int) -> tuple[int, int, int]:
    """Return exact deg(F), exact deg(Res), and modular gcd degree."""
    # Clear the sole denominator alpha - 1 in A(w), B(w), C(w).
    d = math.comb(s, r) - 1
    if d <= 0 or d >= p:
        raise ValueError(f"prime {p} is not suitable for denominator d={d}")

    beta = math.comb(20, r)
    gamma = math.comb(t, r)
    top = math.comb(20, t)
    middle = math.comb(20, s)
    cross = math.comb(t, s)
    if (d * middle) % p == 0:
        raise ValueError(
            f"prime {p} kills the leading coefficient of G1 for {(r, s, t)}"
        )

    # d*C, d*B, d*A. Multiplying both witness polynomials by d
    # changes their resultant only by a nonzero rational scalar.
    C = -d * top * w ** (20 - t)
    B = (1 - beta) + (gamma - 1) * top * w ** (20 - t)
    A = -d - B - C

    # Check the two linear equations at the normalised witness u=1.
    # A, B, C are d times the original polynomial coefficients.
    alpha = d + 1
    if sp.expand(A + B + C + d) != 0:
        raise ArithmeticError(f"normalisation equation failed at {(r, s, t)}")
    if sp.expand(d * beta + A + alpha * B + gamma * C) != 0:
        raise ArithmeticError(f"Hasse equation at u=1 failed at {(r, s, t)}")

    # d times the P(w)=0 equation after using H^[t]P(w)=0.
    F = d * (1 - top) * w ** (20 - r) + A + B * w ** (s - r)

    # d*P(v) and d*H^[s]P(v), with the same coefficients.
    G0 = d * v**20 + A * v**r + B * v**s + C * v**t
    G1 = d * middle * v ** (20 - s) + B + cross * C * v ** (t - s)

    # Exact characteristic-zero degrees.
    zpoly = ZZ.poly_ring(w)
    P0z = sp.Poly(G0, v, domain=zpoly)
    P1z = sp.Poly(G1, v, domain=zpoly)
    Rz = P0z.resultant(P1z)
    Fz = sp.Poly(F, w, domain=ZZ)
    deg_f = Fz.degree()
    deg_r = sp.Poly(Rz, w, domain=ZZ).degree()

    # Independent finite-field reduction of the same Sylvester resultant.
    fpoly = GF(p).poly_ring(w)
    P0p = sp.Poly(G0, v, domain=fpoly)
    P1p = sp.Poly(G1, v, domain=fpoly)
    # The Sylvester resultant commutes with coefficient reduction only when
    # the degrees in v of both inputs are preserved. Check these explicitly.
    if P0p.degree() != P0z.degree() or P1p.degree() != P1z.degree():
        raise ArithmeticError(
            f"input degree drop at {(r, s, t)} modulo {p}: "
            f"G0 {P0z.degree()}->{P0p.degree()}, "
            f"G1 {P1z.degree()}->{P1p.degree()}"
        )
    Rp = P0p.resultant(P1p)
    Fp = sp.Poly(F, w, modulus=p)
    Rmod = sp.Poly(Rp, w, modulus=p)

    # Degree preservation prevents a nonconstant Q-factor from collapsing
    # to a constant on reduction. The denominator d is a unit mod p.
    if Fp.degree() != deg_f or Rmod.degree() != deg_r:
        raise ArithmeticError(
            f"degree drop at {(r, s, t)} modulo {p}: "
            f"F {deg_f}->{Fp.degree()}, Res {deg_r}->{Rmod.degree()}"
        )

    gcd_degree = Fp.gcd(Rmod).degree()
    if gcd_degree != 0:
        raise ArithmeticError(
            f"nontrivial modular gcd at {(r, s, t)} modulo {p}: "
            f"degree {gcd_degree}"
        )
    return deg_f, deg_r, gcd_degree


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=65521)
    parser.add_argument(
        "--max-min-support", type=int, default=10,
        help="use the degree-20 multiplicity bound M <= this value",
    )
    args = parser.parse_args()

    p = args.prime
    if not sp.isprime(p):
        raise ValueError(f"--prime must be prime, got {p}")
    if not 1 <= args.max_min_support <= 17:
        raise ValueError("--max-min-support must lie between 1 and 17")

    writer = csv.writer(sys.stdout)
    writer.writerow(["r", "s", "t", "deg_F_over_Q", "deg_resultant_over_Q",
                     "gcd_degree_mod_p"])
    count = 0
    for r in range(1, args.max_min_support + 1):
        for s in range(r + 1, 19):
            for t in range(s + 1, 19):
                deg_f, deg_r, gcd_degree = certificate(r, s, t, p)
                writer.writerow([r, s, t, deg_f, deg_r, gcd_degree])
                count += 1

    expected = sum(math.comb(18 - r, 2) for r in range(1, args.max_min_support + 1))
    if count != expected:
        raise AssertionError(f"enumerated {count} supports, expected {expected}")
    print(
        f"# PASS: {count} support triples; p={p}; "
        "all degrees preserved and all modular gcds equal 1",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
