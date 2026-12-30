#!/usr/bin/env python3
"""Exact modular exclusion scan for the degree-20, three-witness support case.

For each S={a,b,c} subset {2,...,19}, the script assumes three distinct
nonzero witnesses theta_a=1, theta_b=u, theta_c=v. The Hasse-derivative
conditions determine the three supported coefficients triangularly.

It then tests, in finite fields, whether the two root equations H(u,v)=0 and
Omega(u,v)=0 can hold at any root of Psi(u)=0. A successful prime gives an
exact characteristic-zero exclusion by Gauss's lemma; see
Degree20ThreeWitnessScan.md for the proof.

Requires SymPy 1.14.0. No floating-point arithmetic is used.
"""

from __future__ import annotations

import argparse
import csv
from itertools import combinations
from collections import Counter
from pathlib import Path
from typing import Sequence

import sympy as sp


PRIMES = (1009, 1013, 1019, 1021, 1031, 1033, 1039, 1049, 1051, 1061, 1063, 1069)
U = sp.Symbol("u")


def trim_fp(poly: Sequence[int], p: int) -> list[int]:
    """Trim an ascending-coefficient polynomial over F_p."""
    out = [int(x) % p for x in poly]
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def add_fp(a: Sequence[int], b: Sequence[int], p: int) -> list[int]:
    n = max(len(a), len(b))
    return trim_fp(
        [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
         for i in range(n)],
        p,
    )


def sub_fp(a: Sequence[int], b: Sequence[int], p: int) -> list[int]:
    n = max(len(a), len(b))
    return trim_fp(
        [(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)
         for i in range(n)],
        p,
    )


def mul_fp(a: Sequence[int], b: Sequence[int], p: int) -> list[int]:
    if list(a) == [0] or list(b) == [0]:
        return [0]
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] = (out[i + j] + int(ai) * int(bj)) % p
    return trim_fp(out, p)


def divmod_fp(a: Sequence[int], b: Sequence[int], p: int) -> tuple[list[int], list[int]]:
    """Polynomial division over F_p; coefficients are in ascending order."""
    aa = trim_fp(a, p)
    bb = trim_fp(b, p)
    if bb == [0]:
        raise ZeroDivisionError("polynomial division by zero")
    quotient = [0] * max(1, len(aa) - len(bb) + 1)
    remainder = aa[:]
    inverse_lc = pow(bb[-1], p - 2, p)

    while remainder != [0] and len(remainder) >= len(bb):
        shift = len(remainder) - len(bb)
        factor = remainder[-1] * inverse_lc % p
        quotient[shift] = factor
        for j, coeff in enumerate(bb):
            remainder[shift + j] = (remainder[shift + j] - factor * coeff) % p
        remainder = trim_fp(remainder, p)

    return trim_fp(quotient, p), remainder


def rem_fp(a: Sequence[int], modulus: Sequence[int], p: int) -> list[int]:
    return divmod_fp(a, modulus, p)[1]


def pad_field_element(poly: Sequence[int], degree: int) -> tuple[int, ...]:
    values = list(poly)
    return tuple(values + [0] * (degree - len(values)))


def field_element(poly: Sequence[int], modulus: Sequence[int], p: int) -> tuple[int, ...]:
    """Element of F_p[u]/(modulus), represented in the power basis."""
    degree = len(modulus) - 1
    return pad_field_element(rem_fp(poly, modulus, p), degree)


def add_field(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    return tuple((x + y) % p for x, y in zip(a, b))


def sub_field(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    return tuple((x - y) % p for x, y in zip(a, b))


def mul_field(
    a: tuple[int, ...],
    b: tuple[int, ...],
    modulus: Sequence[int],
    p: int,
) -> tuple[int, ...]:
    return field_element(mul_fp(a, b, p), modulus, p)


def inverse_field(
    value: tuple[int, ...],
    modulus: Sequence[int],
    p: int,
) -> tuple[int, ...]:
    """Extended-Euclidean inverse in F_p[u]/(modulus), for irreducible modulus."""
    a = rem_fp(value, modulus, p)
    if a == [0]:
        raise ZeroDivisionError("zero has no inverse in a finite field")

    r0 = list(modulus)
    r1 = a
    s0, s1 = [0], [1]

    while r1 != [0]:
        quotient, remainder = divmod_fp(r0, r1, p)
        r0, r1 = r1, remainder
        s0, s1 = s1, sub_fp(s0, mul_fp(quotient, s1, p), p)

    if len(r0) != 1 or r0[0] == 0:
        raise ArithmeticError("the quotient modulus is not irreducible")

    scale = pow(r0[0], p - 2, p)
    inverse = [(coeff * scale) % p for coeff in s0]
    return field_element(inverse, modulus, p)


def trim_field_polynomial(
    poly: list[tuple[int, ...]],
    zero: tuple[int, ...],
) -> list[tuple[int, ...]]:
    while len(poly) > 1 and poly[-1] == zero:
        poly.pop()
    return poly


def remainder_field_polynomial(
    dividend: list[tuple[int, ...]],
    divisor: list[tuple[int, ...]],
    modulus: Sequence[int],
    p: int,
    zero: tuple[int, ...],
) -> list[tuple[int, ...]]:
    """Remainder in K[v], where K=F_p[u]/(modulus)."""
    if len(divisor) == 1 and divisor[0] == zero:
        raise ZeroDivisionError("polynomial division by zero")

    remainder = dividend[:]
    inverse_lc = inverse_field(divisor[-1], modulus, p)

    while not (len(remainder) == 1 and remainder[0] == zero) and len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        factor = mul_field(remainder[-1], inverse_lc, modulus, p)
        for j, coeff in enumerate(divisor):
            index = shift + j
            correction = mul_field(factor, coeff, modulus, p)
            remainder[index] = sub_field(remainder[index], correction, p)
        remainder = trim_field_polynomial(remainder, zero)

    return remainder


def gcd_degree_over_extension(
    left: list[tuple[int, ...]],
    right: list[tuple[int, ...]],
    modulus: Sequence[int],
    p: int,
) -> int:
    """Degree of gcd(left,right) in K[v], with K=F_p[u]/(modulus)."""
    degree = len(modulus) - 1
    zero = tuple([0] * degree)
    a = trim_field_polynomial(left[:], zero)
    b = trim_field_polynomial(right[:], zero)

    while not (len(b) == 1 and b[0] == zero):
        remainder = remainder_field_polynomial(a, b, modulus, p, zero)
        a, b = b, remainder

    return len(trim_field_polynomial(a, zero)) - 1


def polynomial_data(degree: int, support: tuple[int, int, int]):
    """Return integer polynomials Psi(u), H(u,v), Omega(u,v)."""
    a, b, c = support
    A = -int(sp.binomial(degree, a))
    B = sp.expand(
        -int(sp.binomial(degree, b)) * U**b
        - int(sp.binomial(degree - a, b - a)) * A * U**(b - a)
    )
    V = sp.Symbol("v")
    C = sp.expand(
        -int(sp.binomial(degree, c)) * V**c
        - int(sp.binomial(degree - a, c - a)) * A * V**(c - a)
        - int(sp.binomial(degree - b, c - b)) * B * V**(c - b)
    )

    H = sp.expand(1 + A + B + C)
    Psi = sp.expand(
        U**c - 1 + A * (U ** (c - a) - 1) + B * (U ** (c - b) - 1)
    )
    Omega = sp.expand(
        V**c - 1 + A * (V ** (c - a) - 1) + B * (V ** (c - b) - 1)
    )
    return Psi, H, Omega


def test_prime(
    degree: int,
    support: tuple[int, int, int],
    p: int,
) -> tuple[bool, list[tuple[int, int, int]]]:
    """Check that gcd(H,Omega)=1 over every field factor of Psi mod p.

    Returned factor records are (irreducible_degree, multiplicity, gcd_degree).
    """
    a, b, c = support
    # Preserve the declared degree of H(v) so its resultant specializes
    # faithfully after reduction modulo p (Omega is monic of degree c).
    if int(sp.binomial(degree, c)) % p == 0:
        return False, []
    Psi, _, _ = polynomial_data(degree, support)
    psi_mod = sp.Poly(Psi, U, modulus=p)
    if psi_mod.is_zero or psi_mod.degree() != c:
        return False, []

    _, factors = sp.factor_list(psi_mod)
    factor_records: list[tuple[int, int, int]] = []

    A0 = -int(sp.binomial(degree, a)) % p
    B_coefficients = [0] * (b + 1)
    B_coefficients[b] = -int(sp.binomial(degree, b)) % p
    B_coefficients[b - a] = (
        B_coefficients[b - a]
        - int(sp.binomial(degree - a, b - a)) * A0
    ) % p

    Cc = int(sp.binomial(degree, c)) % p
    Eac = int(sp.binomial(degree - a, c - a)) % p
    Ebc = int(sp.binomial(degree - b, c - b)) % p

    for factor, multiplicity in factors:
        extension_degree = factor.degree()
        q = [int(factor.nth(i)) % p for i in range(extension_degree + 1)]
        inverse_lc = pow(q[-1], p - 2, p)
        q = [(coeff * inverse_lc) % p for coeff in q]  # make q monic

        zero = tuple([0] * extension_degree)
        one = tuple([1] + [0] * (extension_degree - 1))
        A = tuple([A0] + [0] * (extension_degree - 1))
        B = field_element(B_coefficients, q, p)
        K = add_field(add_field(one, A, p), B, p)
        minus_K = sub_field(zero, K, p)

        # H(v)=G(1): coefficients in K at v^0,v^(c-b),v^(c-a),v^c.
        H = [zero for _ in range(c + 1)]
        H[0] = K
        H[c] = tuple([(-Cc) % p] + [0] * (extension_degree - 1))
        H[c - a] = mul_field(
            tuple([(-Eac) % p] + [0] * (extension_degree - 1)), A, q, p
        )
        H[c - b] = mul_field(
            tuple([(-Ebc) % p] + [0] * (extension_degree - 1)), B, q, p
        )

        # Omega(v)=G(v)-G(1); its leading coefficient is 1.
        Omega = [zero for _ in range(c + 1)]
        Omega[0] = minus_K
        Omega[c] = one
        Omega[c - a] = A
        Omega[c - b] = B

        gcd_degree = gcd_degree_over_extension(H, Omega, q, p)
        factor_records.append((extension_degree, multiplicity, gcd_degree))
        if gcd_degree > 0:
            return False, factor_records

    return True, factor_records


def certificate_for_support(
    degree: int,
    support: tuple[int, int, int],
) -> tuple[int, int, int, list[tuple[int, int, int]]] | None:
    """Find a good prime giving a modular exclusion certificate."""
    _, b, c = support
    leading_coefficient_psi = 1 - int(sp.binomial(degree, b))
    leading_coefficient_h = -int(sp.binomial(degree, c))

    for p in PRIMES:
        if (
            not sp.isprime(p)
            or leading_coefficient_psi % p == 0
            or leading_coefficient_h % p == 0
        ):
            continue
        certified, factors = test_prime(degree, support, p)
        if certified:
            return (
                p,
                leading_coefficient_psi % p,
                leading_coefficient_h % p,
                factors,
            )

    return None


def scan_degree_twenty() -> tuple[list[dict[str, str | int]], list[tuple[int, int, int]]]:
    rows: list[dict[str, str | int]] = []
    unresolved: list[tuple[int, int, int]] = []

    for support in combinations(range(2, 20), 3):
        certificate = certificate_for_support(20, support)
        if certificate is None:
            unresolved.append(support)
            continue

        p, lc_psi_mod, lc_h_mod, factors = certificate
        rows.append(
            {
                "degree": 20,
                "support": ",".join(map(str, support)),
                "prime": p,
                "lc_psi_mod_prime": lc_psi_mod,
                "lc_h_mod_prime": lc_h_mod,
                "psi_factor_degrees": ";".join(
                    f"{factor_degree}^{multiplicity}"
                    for factor_degree, multiplicity, _ in factors
                ),
                "extension_gcd_degrees": ";".join(
                    str(gcd_degree) for _, _, gcd_degree in factors
                ),
            }
        )

    return rows, unresolved


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--csv",
        type=Path,
        help="optional path for the 816-row finite-field certificate table",
    )
    args = parser.parse_args()

    rows, unresolved = scan_degree_twenty()
    prime_counts = Counter(int(row["prime"]) for row in rows)

    print("degree 20, support size 3, three distinct nonzero witnesses")
    print(f"support triples: {len(rows) + len(unresolved)}")
    print(f"certified: {len(rows)}")
    print(f"unresolved: {len(unresolved)}")
    print("prime counts: " + ", ".join(
        f"{prime}: {count}" for prime, count in sorted(prime_counts.items())
    ))

    if args.csv is not None:
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        fieldnames = [
            "degree",
            "support",
            "prime",
            "lc_psi_mod_prime",
            "lc_h_mod_prime",
            "psi_factor_degrees",
            "extension_gcd_degrees",
        ]
        with args.csv.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        print(f"wrote certificates: {args.csv}")

    if unresolved:
        print("unresolved supports:")
        for support in unresolved:
            print("  " + ",".join(map(str, support)))
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
