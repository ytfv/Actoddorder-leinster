#!/usr/bin/env python3
"""Exact centroid-witness Groebner exclusions for M=5 mask J=10907.

Usage:
  python degree20_m5_J10907_centroid_rootcount_exclusion_20261229.py 5,5,4 2
  python degree20_m5_J10907_centroid_rootcount_exclusion_20261229.py 5,5,3,1 3

The profile lists the multiplicities of the nonzero roots other than the
simple centroid root 1; eliminate_index selects one such root to eliminate
using the first-moment (centroid) identity. Every calculation is over QQ.
"""
import sys
import sympy as sp

T = sp.Symbol("T")
CENTROID_MARKS = (5, 6, 8, 9, 12, 14, 16, 18)
MASK = sum(1 << (i - 5) for i in CENTROID_MARKS)
assert MASK == 10907


def profile_ideal(profile, eliminate_index):
    k = len(profile)
    if k not in (3, 4):
        raise ValueError("This certificate covers root counts 5 and 6 only")
    if not 0 <= eliminate_index < k:
        raise ValueError("invalid eliminated root index")

    free_indices = tuple(i for i in range(k) if i != eliminate_index)
    xs = sp.symbols(f"x0:{k-1}")
    eliminated_root = (
        sp.Integer(19)
        - sum(profile[i] * xs[j] for j, i in enumerate(free_indices))
    ) / profile[eliminate_index]
    roots = [
        eliminated_root if i == eliminate_index else xs[free_indices.index(i)]
        for i in range(k)
    ]

    # Since f(X)=X^5(X-1) prod_j (X-r_j)^m_j,
    # P(T)=f(1+T)/T=(1+T)^5 prod_j (1+T-r_j)^m_j.
    P = (T + 1) ** 5
    for root, multiplicity in zip(roots, profile):
        P *= (T + 1 - root) ** multiplicity
    coeffs = sp.Poly(sp.expand(P), T)
    return xs, {i: coeffs.nth(i - 1) for i in (18, 16, 14, 12)}


def verify(profile, eliminate_index):
    indices = (18, 16, 14) if len(profile) == 3 else (18, 16, 14, 12)
    xs, equations = profile_ideal(profile, eliminate_index)
    selected = [equations[i] for i in indices]

    # Exact incremental Buchberger computation over QQ.
    G = sp.groebner(selected[:2], *xs, order="grevlex", domain=sp.QQ)
    steps = []
    for i, equation in zip(indices[2:], selected[2:]):
        remainder = G.reduce(equation)[1]
        G = sp.groebner(
            [g.as_expr() for g in G.polys] + [remainder],
            *xs,
            order="grevlex",
            domain=sp.QQ,
        )
        steps.append((i, len(G.polys), tuple(g.total_degree() for g in G.polys)))
        if len(G.polys) == 1 and G.polys[0].as_expr() == 1:
            break

    is_unit = len(G.polys) == 1 and G.polys[0].as_expr() == 1
    if not is_unit:
        raise SystemExit(f"FAIL: profile={profile}, steps={steps}, basis={G.polys}")
    print(
        f"PASS profile={profile} eliminate_index={eliminate_index} "
        f"centroid_indices={indices} Groebner_steps={steps}"
    )


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    prof = tuple(int(x) for x in sys.argv[1].split(","))
    elim = int(sys.argv[2])
    verify(prof, elim)
