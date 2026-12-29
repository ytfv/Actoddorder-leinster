#!/usr/bin/env python3
"""Modular certificate for every degree-20 support-four z=1 branch.

For support {1,s,t,u}, the coincident-witness branch has the order-1 and
order-u witnesses both equal to 1.  The equations at 1 determine D and
express A,B linearly in a remaining parameter c=C.  The two other required
witnesses force two resultants in c to vanish.

This script computes those resultants modulo a prime.  To make the modular
gcd certificate valid over Q, it also proves that each resultant's degree
in c is preserved: a matching bound on the c-dependent entries of the
Sylvester matrix is an upper bound for the determinant's c-degree, and the
modular resultant attains that bound.  Thus neither resultant can lose
degree on reduction.  A modular gcd of 1 consequently rules out a
nonconstant common factor over Q.

The default run covers all binom(17,3)=680 supports 2 <= s < t < u <= 18.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys

import sympy as sp

x, c = sp.symbols("x c")


def maximum_matching_size(adjacency: list[list[int]], n_columns: int) -> int:
    """Cardinality of a maximum matching in a bipartite graph."""
    matched_row = [-1] * n_columns

    def augment(row: int, seen: list[bool]) -> bool:
        for column in adjacency[row]:
            if seen[column]:
                continue
            seen[column] = True
            if matched_row[column] == -1 or augment(matched_row[column], seen):
                matched_row[column] = row
                return True
        return False

    size = 0
    for row in range(len(adjacency)):
        if augment(row, [False] * n_columns):
            size += 1
    return size


def parameter_degree_bound(
    f_depends: list[bool],
    g_depends: list[bool],
    deg_f: int,
    deg_g: int,
) -> int:
    """Upper-bound deg_c Res_x(f,g) by a Sylvester-matrix matching.

    Each row of the Sylvester matrix is a shifted coefficient row of f or g.
    An entry is marked precisely when that coefficient depends on c.  Every
    determinant monomial selects one entry in each row and column, so the
    number of c-dependent factors in a monomial is at most this maximum
    matching size.  Since all coefficients are affine-linear in c, this is
    an upper bound for the degree in c of the resultant.
    """
    size = deg_f + deg_g
    adjacency: list[list[int]] = []

    # There are deg_g shifted rows of f and deg_f shifted rows of g.
    for shift in range(deg_g):
        adjacency.append(
            [index + shift for index, dependent in enumerate(f_depends) if dependent]
        )
    for shift in range(deg_f):
        adjacency.append(
            [index + shift for index, dependent in enumerate(g_depends) if dependent]
        )

    if len(adjacency) != size:
        raise AssertionError("incorrect Sylvester matrix row count")
    return maximum_matching_size(adjacency, size)


def parameter_flags(expression: sp.Expr, variable: sp.Symbol, parameter: sp.Symbol,
                    degree: int) -> list[bool]:
    """Flags for the c-dependent coefficients, in descending x-degree."""
    polynomial = sp.Poly(expression, variable)
    return [
        sp.Poly(sp.diff(polynomial.nth(degree - index), parameter), parameter).is_zero is False
        for index in range(degree + 1)
    ]


def certificate(s: int, t: int, u: int, prime: int) -> tuple[int, int, int, int]:
    """Return resultant degrees and matching bounds for one support."""
    if not (2 <= s < t < u <= 18):
        raise ValueError(f"invalid support {(s, t, u)}")
    if prime <= 20:
        raise ValueError("prime must exceed 20 so all fixed binomial coefficients survive")

    denominator = s - 1
    D = -math.comb(20, u)

    # B = B0/(s-1), A = A0/(s-1), with c=C.  These follow by solving
    # P(1)=H^[1]P(1)=H^[u]P(1)=0; multiplying through by s-1 clears
    # every denominator without changing the roots or resultant gcd.
    B0 = -19 - (u - 1) * D - (t - 1) * c
    A0 = denominator * (-1 - D - c) - B0

    P = sp.expand(
        denominator * x**20 + A0 * x + B0 * x**s
        + denominator * c * x**t + denominator * D * x**u
    )
    Hs = sp.expand(
        denominator * math.comb(20, s) * x**(20 - s)
        + B0
        + denominator * math.comb(t, s) * c * x**(t - s)
        + denominator * math.comb(u, s) * D * x**(u - s)
    )
    Ht = sp.expand(
        denominator * math.comb(20, t) * x**(20 - t)
        + denominator * c
        + denominator * math.comb(u, t) * D * x**(u - t)
    )

    coefficient_ring = sp.GF(prime).poly_ring(c)
    P_mod = sp.Poly(P, x, domain=coefficient_ring)
    Hs_mod = sp.Poly(Hs, x, domain=coefficient_ring)
    Ht_mod = sp.Poly(Ht, x, domain=coefficient_ring)

    expected_degrees = (20, 20 - s, 20 - t)
    actual_degrees = (P_mod.degree(), Hs_mod.degree(), Ht_mod.degree())
    if actual_degrees != expected_degrees:
        raise ArithmeticError(
            f"input x-degree drop for {(s, t, u)}: "
            f"{actual_degrees} != {expected_degrees}"
        )

    # Specialisation commutes with the Sylvester determinant because the
    # input x-degrees are preserved modulo prime.
    Rs = sp.Poly(P_mod.resultant(Hs_mod), c, modulus=prime)
    Rt = sp.Poly(P_mod.resultant(Ht_mod), c, modulus=prime)

    bound_s = parameter_degree_bound(
        parameter_flags(P, x, c, 20),
        parameter_flags(Hs, x, c, 20 - s),
        20,
        20 - s,
    )
    bound_t = parameter_degree_bound(
        parameter_flags(P, x, c, 20),
        parameter_flags(Ht, x, c, 20 - t),
        20,
        20 - t,
    )

    if Rs.degree() != bound_s or Rt.degree() != bound_t:
        raise ArithmeticError(
            f"resultant degree not certified for {(s, t, u)}: "
            f"deg(Rs)={Rs.degree()} bound={bound_s}; "
            f"deg(Rt)={Rt.degree()} bound={bound_t}"
        )

    gcd_degree = Rs.gcd(Rt).degree()
    if gcd_degree != 0:
        raise ArithmeticError(
            f"nontrivial modular gcd for {(s, t, u)}: degree {gcd_degree}"
        )

    return Rs.degree(), bound_s, Rt.degree(), bound_t


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=65521)
    parser.add_argument("--min-s", type=int, default=2)
    parser.add_argument("--max-s", type=int, default=17)
    args = parser.parse_args()

    if not sp.isprime(args.prime):
        raise ValueError(f"--prime must be prime, got {args.prime}")
    if not (2 <= args.min_s <= args.max_s <= 17):
        raise ValueError("--min-s and --max-s must satisfy 2 <= min <= max <= 17")

    writer = csv.writer(sys.stdout, lineterminator="\\n")
    writer.writerow([
        "s", "t", "u", "deg_Rs_mod_p", "bound_Rs",
        "deg_Rt_mod_p", "bound_Rt", "gcd_degree_mod_p",
    ])

    count = 0
    for s in range(args.min_s, args.max_s + 1):
        for t in range(s + 1, 19):
            for u in range(t + 1, 19):
                deg_rs, bound_rs, deg_rt, bound_rt = certificate(
                    s, t, u, args.prime
                )
                writer.writerow([
                    s, t, u, deg_rs, bound_rs, deg_rt, bound_rt, 0
                ])
                count += 1

    expected = sum(math.comb(18 - s, 2) for s in range(args.min_s, args.max_s + 1))
    if count != expected:
        raise AssertionError(f"enumerated {count} supports, expected {expected}")

    print(
        f"PASS: {count} coincident-witness supports; prime={args.prime}; "
        "input degrees and both resultant degrees preserved; every modular gcd is 1",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
