#!/usr/bin/env python3
"""Finite-field certificates for the two-interior-label Hermite reduction.

For each endpoint-witness assignment this constructs the two exact integer
polynomials U(A)=n! F_A(0)/A^M and V(A)=n! F_A(1), then finds a prime at which
both degrees are preserved and gcd(U,V)=1. Such a reduction certifies
coprimality over Q for that parameter case.

This is a finite audit, not an all-degree theorem. Standard library only.
"""
from __future__ import annotations

import argparse
import csv
from math import comb, factorial, gcd

PRIMES = [101, 103, 107, 109, 127, 131, 137, 139, 149, 151,
          157, 163, 167, 173, 179, 181, 191, 193, 197, 199,
          211, 223, 227, 229, 233, 239, 241, 251, 257]


def high_derivative_coefficients(delta: int, T: frozenset[int]) -> list[int]:
    """Low-to-high coefficients of monic h, from the two-point recurrence."""
    z = {0: 1}
    b = {0: 1, 1: 0}
    for m in range(2, delta + 1):
        if m in T:
            z[m] = -sum(
                comb(m, j) * z.get(j, 0)
                for j in [0] + sorted(j for j in T if j < m)
            )
            b[m] = z[m]
        else:
            b[m] = 0
    return [comb(delta, k) * b.get(delta - k, 0)
            for k in range(delta + 1)]


def endpoint_polynomial_coefficients(
    M: int, delta: int, T: frozenset[int]
) -> tuple[list[int], list[int]]:
    """Return low-to-high coefficients of U=n!F_A(0)/A^M and V=n!F_A(1)."""
    n = M + delta
    h = high_derivative_coefficients(delta, T)

    u = [0] * (delta + 1)
    for k, hk in enumerate(h):
        u[k] = hk * sum(
            (-1) ** (M + j)
            * (factorial(n) // factorial(M + j))
            * (factorial(k) // factorial(k - j))
            for j in range(k + 1)
        )

    v = [0] * (n + 1)
    for j in range(delta + 1):
        scale = factorial(n) // factorial(M + j)
        for k in range(j, delta + 1):
            coeff = scale * h[k] * (factorial(k) // factorial(k - j))
            low, high = k - j, M + j
            for r in range(high + 1):
                v[low + r] += coeff * (-1) ** r * comb(high, r)
    return trim_integer(u), trim_integer(v)


def trim_integer(a: list[int]) -> list[int]:
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def primitive_integer(a: list[int]) -> list[int]:
    content = 0
    for coefficient in a:
        content = gcd(content, abs(coefficient))
    if content == 0:
        return a[:]
    out = [coefficient // content for coefficient in a]
    if out[-1] < 0:
        out = [-coefficient for coefficient in out]
    return trim_integer(out)


def polynomial_gcd_degree_mod(a: list[int], b: list[int], p: int) -> int:
    """Degree of gcd in F_p[A]; coefficient arrays are low-to-high."""
    def trim(v: list[int]) -> list[int]:
        while len(v) > 1 and v[-1] % p == 0:
            v.pop()
        return [x % p for x in v]

    u, v = trim(a[:]), trim(b[:])
    while not (len(v) == 1 and v[0] == 0):
        inverse = pow(v[-1], -1, p)
        remainder = u[:]
        while not (len(remainder) == 1 and remainder[0] == 0) and len(remainder) >= len(v):
            shift = len(remainder) - len(v)
            factor = remainder[-1] * inverse % p
            for j, coefficient in enumerate(v):
                remainder[shift + j] = (remainder[shift + j] - factor * coefficient) % p
            remainder = trim(remainder)
        u, v = v, remainder
    return len(trim(u)) - 1


def assignments(delta: int):
    """All endpoint assignments; 1 is always witnessed at the centroid 0."""
    middle = list(range(2, delta))
    for mask in range(1 << len(middle)):
        subset = frozenset(middle[i] for i in range(len(middle))
                           if mask & (1 << i))
        yield subset            # h(0)=0 branch
        yield subset | {delta}  # h(1)=0 branch


def audit(max_parameter: int = 12, certificate_path: str | None = None) -> int:
    checked = 0
    prime_counts: dict[int, int] = {}
    rows: list[tuple[int, int, str, int]] = []
    for delta in range(2, max_parameter + 1):
        for T in assignments(delta):
            for M in range(2, max_parameter + 1):
                u, v = endpoint_polynomial_coefficients(M, delta, T)
                u, v = primitive_integer(u), primitive_integer(v)
                chosen = None
                for p in PRIMES:
                    # Preserve both polynomial degrees under reduction.
                    if u[-1] % p == 0 or v[-1] % p == 0:
                        continue
                    if polynomial_gcd_degree_mod(u, v, p) == 0:
                        chosen = p
                        break
                if chosen is None:
                    raise AssertionError(
                        f"no finite-field certificate found: M={M}, delta={delta}, T={sorted(T)}"
                    )
                prime_counts[chosen] = prime_counts.get(chosen, 0) + 1
                rows.append((M, delta, ";".join(map(str, sorted(T))), chosen))
                checked += 1
        print(f"delta={delta}: checked all assignments through M={max_parameter}")

    print(f"Degree-preserving gcd-one certificates: {checked}.")
    print("No common nonzero boundary parameter occurs in the tested box.")
    print("Certificate-prime histogram:", ", ".join(
        f"{p}:{count}" for p, count in sorted(prime_counts.items())
    ))
    print("A finite-field gcd-one certificate proves coprimality over Q for that case.")
    print("The finite box does not establish the all-parameter coprimality conjecture.")
    if certificate_path:
        with open(certificate_path, "w", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream)
            writer.writerow(["M", "delta", "T_indices_at_1", "prime"])
            writer.writerows(rows)
        print(f"Wrote {len(rows)} per-case certificates to {certificate_path}.")
    return checked


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-parameter", type=int, default=12)
    parser.add_argument("--certificate", type=str, default=None,
                        help="write CSV rows (M, delta, T, prime) for each finite-field certificate")
    args = parser.parse_args()
    if args.max_parameter < 2:
        parser.error("--max-parameter must be at least 2")
    audit(args.max_parameter, args.certificate)


if __name__ == "__main__":
    main()
