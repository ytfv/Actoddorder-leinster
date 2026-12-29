#!/usr/bin/env python3
"""Verify explicit univariate Bezout certificates for all degree-20 support-3 cases.

Each certificate is A*R12+B*R13+C*R23=1 in F_p[u], where Rij is the
resultant in v of Fi,Fj. Any common zero of F1,F2,F3 would force all three
Rij to vanish at the same u, contradicting the identity. The JSON certificate
is XZ-compressed and base64-encoded.

Requires SymPy 1.14.0. The verifier recomputes the resultants and checks each
identity by exact polynomial multiplication in the indicated prime field.
"""
from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import itertools
import json
import lzma
from pathlib import Path

import sympy as sp

from support_three_witness_sweep import PERMUTATIONS, scenario_polynomials

U, V = sp.symbols("u v")
DEFAULT_CERT = Path("support_three_witness_bezout_certificates.json.xz.b64")
DEFAULT_PRIMES = Path("support_three_witness_prime_table.csv")


def load_prime_table(path: Path) -> dict[tuple[int, int, int], int]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        table = {
            (int(row["m1"]), int(row["m2"]), int(row["m3"])): int(row["prime"])
            for row in rows
        }
    expected = set(itertools.combinations(range(2, 20), 3))
    if set(table) != expected:
        raise ValueError("prime table does not contain exactly all 816 supports")
    return table


def decode_sparse_poly(terms: list[list[int]], prime: int) -> sp.Poly:
    data: dict[tuple[int], int] = {}
    for degree, coefficient in terms:
        if degree < 0 or not 0 <= coefficient < prime:
            raise ValueError("invalid sparse polynomial term")
        monomial = (degree,)
        if monomial in data:
            raise ValueError("duplicate polynomial exponent")
        data[monomial] = coefficient
    return sp.Poly.from_dict(data, gens=U, domain=sp.GF(prime))


def pairwise_resultants(equations: list[sp.Expr], prime: int) -> list[sp.Poly]:
    polys = [sp.Poly(f, U, V, modulus=prime) for f in equations]
    return [
        sp.Poly(sp.resultant(polys[i].as_expr(), polys[j].as_expr(), V), U, modulus=prime)
        for i, j in ((0, 1), (0, 2), (1, 2))
    ]


def verify_certificate(
    support: tuple[int, int, int], prime: int, sigma: tuple[int, int, int],
    sparse_bezout: list[list[list[int]]],
) -> tuple[int, int]:
    if len(sparse_bezout) != 3:
        raise ValueError("each system must carry three Bezout polynomials")
    equations = scenario_polynomials(support, sigma)
    resultants = pairwise_resultants(equations, prime)
    multipliers = [decode_sparse_poly(poly, prime) for poly in sparse_bezout]
    lhs = sum(
        (multipliers[i] * resultants[i] for i in range(3)),
        sp.Poly(0, U, modulus=prime),
    )
    if lhs != sp.Poly(1, U, modulus=prime):
        raise ArithmeticError(
            f"Bezout identity failed for support={support}, p={prime}, sigma={sigma}"
        )
    term_count = sum(len(poly) for poly in sparse_bezout)
    max_degree = max(
        (degree for poly in sparse_bezout for degree, _ in poly), default=-1
    )
    return term_count, max_degree


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cert", type=Path, default=DEFAULT_CERT)
    parser.add_argument("--prime-table", type=Path, default=DEFAULT_PRIMES)
    args = parser.parse_args()

    payload_bytes = lzma.decompress(base64.b64decode(args.cert.read_text().strip()))
    payload = json.loads(payload_bytes)
    if payload.get("schema") != "casas-alvero-support-three-univariate-bezout-v1":
        raise ValueError("unrecognized certificate schema")

    prime_table = load_prime_table(args.prime_table)
    expected = {
        (support, prime, sigma)
        for support, prime in prime_table.items()
        for sigma in PERMUTATIONS
    }
    records = payload.get("systems", [])
    seen: set[tuple[tuple[int, int, int], int, tuple[int, int, int]]] = set()
    total_terms = 0
    max_degree = -1
    for support_raw, prime, sigma_raw, sparse_bezout in records:
        support = tuple(int(x) for x in support_raw)
        sigma = tuple(int(x) for x in sigma_raw)
        key = (support, int(prime), sigma)
        if key in seen or key not in expected:
            raise ValueError(f"unexpected or duplicate certificate key: {key}")
        seen.add(key)
        terms, degree = verify_certificate(support, int(prime), sigma, sparse_bezout)
        total_terms += terms
        max_degree = max(max_degree, degree)

    if seen != expected:
        raise ValueError(f"certificate coverage mismatch: {len(seen)} of {len(expected)}")
    print(f"Verified {len(seen)} univariate Bezout identities for 816 supports.")
    print(f"Total nonzero multiplier terms: {total_terms}; max multiplier degree: {max_degree}.")
    print(f"Certificate payload SHA-256: {hashlib.sha256(payload_bytes).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
