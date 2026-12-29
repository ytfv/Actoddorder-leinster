#!/usr/bin/env python3
"""Exact triangular elimination for degree-20 support-three strata.

For S={r,s,t}, 1 <= r < s < t <= 18, use the three active
Hasse-derivative witnesses u=1, v, w.  The equations at u=1 and
D^[t]P(w)=0 solve A,B,C as polynomials in w.  P(w)=0 gives F(w)=0;
eliminating v from P(v)=D^[s]P(v)=0 gives G(w)=0.  Thus a
support triple is excluded whenever gcd_Q[w](F,G)=1.

This is an exact rational computation.  It is a research check, not a
formal Lean proof and not an independent verification of the external
degree-20 multiplicity/recycling inputs.  No floating-point arithmetic
is used.

Requires SymPy. Example:
  python3 triangular_support_three.py
  python3 triangular_support_three.py --start 0 --stop 100
"""
from __future__ import annotations

import argparse
import json
import math
import sympy as sp


DEGREE = 20
w, v = sp.symbols("w v")
QQW = sp.QQ.poly_ring(w)


def support_triples(max_minimum: int = 6):
    for r in range(1, max_minimum + 1):
        for s in range(r + 1, DEGREE - 1):
            for t in range(s + 1, DEGREE - 1):
                yield (r, s, t)


def eliminate(r: int, s: int, t: int):
    """Return F, G and gcd(F,G), all as exact polynomials in Q[w]."""
    if not (1 <= r < s < t <= DEGREE - 2):
        raise ValueError("require 1 <= r < s < t <= 18")

    alpha = math.comb(s, r)
    beta = math.comb(DEGREE, r)
    gamma = math.comb(t, r)
    top_t = math.comb(DEGREE, t)
    top_s = math.comb(DEGREE, s)
    choose_ts = math.comb(t, s)

    # From D^[t]P(w)=0, after multiplying by w^t (w != 0):
    # C(w) = -binom(20,t) * w^(20-t).
    C = -top_t * w ** (DEGREE - t)

    # P(1)=0 and D^[r]P(1)=0:
    # A+B+C=-1, A+binom(s,r)B+binom(t,r)C=-binom(20,r).
    B = sp.cancel((1 - beta + (gamma - 1) * C) / (alpha - 1))
    A = -1 - B - C

    # P(w)=0 divided by w^r; the C-term combines with w^(20-r).
    F = sp.Poly(
        sp.together(
            (1 - top_t) * w ** (DEGREE - r)
            + A + B * w ** (s - r)
        ),
        w,
        domain=sp.QQ,
    )

    # The remaining active witness v satisfies P(v)=D^[s]P(v)=0.
    P_v = sp.Poly(
        v**DEGREE + A * v**r + B * v**s + C * v**t,
        v,
        domain=QQW,
    )
    Ds_v = sp.Poly(
        top_s * v ** (DEGREE - s)
        + B + choose_ts * C * v ** (t - s),
        v,
        domain=QQW,
    )

    resultant_ring = P_v.resultant(Ds_v)
    G = sp.Poly(resultant_ring.as_expr(), w, domain=sp.QQ)
    common = sp.gcd(F, G)
    return F, G, common


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-minimum", type=int, default=6)
    parser.add_argument("--start", type=int, default=0,
                        help="zero-based first support triple")
    parser.add_argument("--stop", type=int, default=None,
                        help="exclusive support-triple endpoint")
    parser.add_argument("--json", action="store_true",
                        help="print machine-readable per-case results")
    args = parser.parse_args()

    triples = list(support_triples(args.max_minimum))
    stop = len(triples) if args.stop is None else min(args.stop, len(triples))
    if args.start < 0 or args.start > stop:
        raise ValueError("invalid --start/--stop range")

    checked = 0
    nontrivial = []
    for index in range(args.start, stop):
        triple = triples[index]
        F, G, common = eliminate(*triple)
        checked += 1
        record = {
            "index": index,
            "support": triple,
            "degree_F": F.degree(),
            "degree_G": G.degree(),
            "gcd_degree": common.degree(),
            "gcd": str(common.as_expr()),
        }
        if common.degree() > 0 or common.is_zero:
            nontrivial.append(record)
        if args.json:
            print(json.dumps(record, sort_keys=True))
        elif common.degree() > 0 or common.is_zero:
            print("NONTRIVIAL", json.dumps(record, sort_keys=True))

    summary = {
        "sympy_version": sp.__version__,
        "degree": DEGREE,
        "max_minimum": args.max_minimum,
        "total_support_triples": len(triples),
        "range": [args.start, stop],
        "checked": checked,
        "nontrivial_gcds": nontrivial,
        "all_gcds_constant_nonzero": len(nontrivial) == 0,
    }
    print(json.dumps(summary, sort_keys=True))
    if nontrivial:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
