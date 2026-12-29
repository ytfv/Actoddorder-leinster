#!/usr/bin/env python3
"""Degree-preserving modular certificates for all degree-20 support-four
coincident-witness branches (the order-1 and order-u witnesses both equal 1).

For each support {1,s,t,u}, the equations P(1)=P^[1](1)=P^[u](1)=0
solve A,B,D as affine functions of c=C. The remaining two Casas--Alvero
conditions force two resultants in c to have a common root.

The resultants are computed modulo the prime 65521. Their degree in c is
bounded by a maximum matching in the Sylvester matrix: any determinant term
can use c-dependent entries only in a set of positions with distinct rows
and columns. Interpolation at d+1 points reconstructs a polynomial of
known degree at most d exactly over the finite field. Attaining the matching
bound proves that the characteristic-zero resultant has the same degree.
Consequently, modular gcd 1 proves exact gcd 1 over Q[c].
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import math
import sys
import time

import sympy as sp

P_MOD = 65521  # prime
x = sp.Symbol("x")


def max_matching_degree(
    m: int,
    n: int,
    f_exponents: tuple[int, ...],
    g_exponents: tuple[int, ...],
) -> int:
    """Maximum c-entry matching in the Sylvester matrix of f (deg m), g (deg n)."""
    size = m + n
    adjacency: list[list[int]] = []
    # There are n shifted rows of f and m shifted rows of g.
    for shift in range(n):
        adjacency.append([shift + m - exponent for exponent in f_exponents])
    for shift in range(m):
        adjacency.append([shift + n - exponent for exponent in g_exponents])

    matched_row = [-1] * size

    def augment(row: int, seen: list[bool]) -> bool:
        for column in adjacency[row]:
            if 0 <= column < size and not seen[column]:
                seen[column] = True
                if matched_row[column] < 0 or augment(matched_row[column], seen):
                    matched_row[column] = row
                    return True
        return False

    return sum(augment(row, [False] * size) for row in range(size))


def scalar_resultant(s: int, t: int, u: int, c_value: int, order: int) -> int:
    """Evaluate a denominator-cleared resultant at c=c_value in GF(P_MOD)."""
    p = P_MOD
    scale = s - 1
    d = -math.comb(20, u)
    c_mod = c_value % p

    # B_scaled=(s-1)B and A_scaled=(s-1)A are integral.
    b_scaled = -(19 + (t - 1) * c_mod + (u - 1) * d) % p
    a_scaled = (-scale - b_scaled - scale * c_mod - scale * d) % p

    f_terms = {
        20: scale,
        1: a_scaled,
        s: b_scaled,
        t: scale * c_mod,
        u: scale * d,
    }
    if order == s:
        g_terms = {
            20 - s: scale * math.comb(20, s),
            0: b_scaled,
            t - s: scale * math.comb(t, s) * c_mod,
            u - s: scale * math.comb(u, s) * d,
        }
    elif order == t:
        g_terms = {
            20 - t: scale * math.comb(20, t),
            0: scale * c_mod,
            u - t: scale * math.comb(u, t) * d,
        }
    else:
        raise ValueError(f"order must be s or t, got {order}")

    f = sp.Poly.from_dict(
        {(exponent,): coefficient % p for exponent, coefficient in f_terms.items()
         if coefficient % p},
        (x,), modulus=p,
    )
    g = sp.Poly.from_dict(
        {(exponent,): coefficient % p for exponent, coefficient in g_terms.items()
         if coefficient % p},
        (x,), modulus=p,
    )
    # The Sylvester matching bounds below use these characteristic-zero
    # input degrees. Refuse any modular degree drop before taking a resultant.
    if f.degree() != 20 or g.degree() != 20 - order:
        raise ArithmeticError(
            f"input degree dropped modulo {p}: "
            f"deg(f)={f.degree()}, deg(g)={g.degree()}, order={order}"
        )
    return int(f.resultant(g)) % p


def interpolate_from_values(values: list[int]) -> list[int]:
    """Newton forward interpolation at 0,...,d; return low-first coefficients."""
    p = P_MOD
    degree_bound = len(values) - 1
    differences = [value % p for value in values]
    answer = [0] * (degree_bound + 1)
    # The kth Newton basis polynomial is binomial(X,k).
    basis = [1]

    for k in range(degree_bound + 1):
        leading_difference = differences[0]
        for index, coefficient in enumerate(basis):
            answer[index] = (answer[index] + leading_difference * coefficient) % p
        differences = [
            (differences[index + 1] - differences[index]) % p
            for index in range(len(differences) - 1)
        ]
        if k < degree_bound:
            inverse = pow(k + 1, -1, p)
            next_basis = [0] * (len(basis) + 1)
            for index, coefficient in enumerate(basis):
                next_basis[index] = (
                    next_basis[index] - k * coefficient * inverse
                ) % p
                next_basis[index + 1] = (
                    next_basis[index + 1] + coefficient * inverse
                ) % p
            basis = next_basis

    while len(answer) > 1 and answer[-1] == 0:
        answer.pop()
    return answer


def support_certificate(s: int, t: int, u: int) -> tuple:
    """Return modular gcd and Sylvester degree-bound data for one support."""
    if not (2 <= s < t < u <= 18):
        raise ValueError(f"invalid support {(s, t, u)}")

    # In P, c occurs only at X, X^s, X^t. In H^[s], it occurs at
    # 1 and X^(t-s); in H^[t], it occurs only at 1.
    bound_s = max_matching_degree(20, 20 - s, (1, s, t), (0, t - s))
    bound_t = max_matching_degree(20, 20 - t, (1, s, t), (0,))

    values_s = [scalar_resultant(s, t, u, k, s) for k in range(bound_s + 1)]
    values_t = [scalar_resultant(s, t, u, k, t) for k in range(bound_t + 1)]
    coefficients_s = interpolate_from_values(values_s)
    coefficients_t = interpolate_from_values(values_t)

    degree_s = len(coefficients_s) - 1
    degree_t = len(coefficients_t) - 1
    if degree_s != bound_s or degree_t != bound_t:
        raise ArithmeticError(
            f"degree not preserved at {(s,t,u)}: "
            f"R_s {degree_s}/{bound_s}, R_t {degree_t}/{bound_t}"
        )

    resultant_s = sp.Poly.from_list(list(reversed(coefficients_s)), gens=sp.Symbol("c"), modulus=P_MOD)
    resultant_t = sp.Poly.from_list(list(reversed(coefficients_t)), gens=sp.Symbol("c"), modulus=P_MOD)
    gcd_mod = sp.gcd(resultant_s, resultant_t).monic()

    # Independent interpolation checks at points not used in reconstruction.
    for order, coefficients in ((s, coefficients_s), (t, coefficients_t)):
        for point in (1001, 23456, P_MOD - 1):
            actual = scalar_resultant(s, t, u, point, order)
            predicted = sum(
                coefficient * pow(point, exponent, P_MOD)
                for exponent, coefficient in enumerate(coefficients)
            ) % P_MOD
            if actual != predicted:
                raise ArithmeticError(
                    f"interpolation check failed at {(s,t,u,order,point)}"
                )

    digest_s = hashlib.sha256(
        b"".join(value.to_bytes(4, "big") for value in coefficients_s)
    ).hexdigest()[:16]
    digest_t = hashlib.sha256(
        b"".join(value.to_bytes(4, "big") for value in coefficients_t)
    ).hexdigest()[:16]
    return (
        s, t, u, degree_s, bound_s, degree_t, bound_t,
        gcd_mod.degree(), str(gcd_mod.as_expr()), digest_s, digest_t,
    )


def main() -> None:
    if not sp.isprime(P_MOD):
        raise RuntimeError(f"certificate modulus {P_MOD} is not prime")

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=int, default=0,
                        help="inclusive zero-based support index (default: 0)")
    parser.add_argument("--stop", type=int, default=680,
                        help="exclusive zero-based support index (default: 680)")
    args = parser.parse_args()

    all_supports = [
        (s, t, u)
        for s in range(2, 18)
        for t in range(s + 1, 19)
        for u in range(t + 1, 19)
    ]
    if not (0 <= args.start < args.stop <= len(all_supports)):
        parser.error(f"require 0 <= --start < --stop <= {len(all_supports)}")

    started = time.time()
    rows = []
    exceptions = []
    for count, support in enumerate(all_supports[args.start:args.stop], 1):
        row = support_certificate(*support)
        rows.append(row)
        if row[7] != 0 or row[8] != "1":
            exceptions.append(row)
        if count % 25 == 0:
            print(
                f"checked {args.start + count}/{args.stop}; "
                f"nontrivial gcds={len(exceptions)}; "
                f"elapsed={time.time() - started:.1f}s",
                file=sys.stderr,
                flush=True,
            )

    if exceptions:
        raise AssertionError(f"nontrivial modular gcds: {exceptions[:10]}")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "s", "t", "u", "degree_Rs_mod", "bound_Rs", "degree_Rt_mod",
        "bound_Rt", "degree_gcd_mod", "gcd_mod", "coeff_sha256_Rs",
        "coeff_sha256_Rt",
    ])
    writer.writerows(rows)
    print(
        f"PASS: supports {args.start}:{args.stop}; all {len(rows)} resultants "
        f"attain their Sylvester degree bounds and all modular gcds are 1; "
        f"elapsed={time.time() - started:.1f}s",
        file=sys.stderr,
        flush=True,
    )


if __name__ == "__main__":
    main()
