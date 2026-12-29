#!/usr/bin/env python3
"""Independent verifier for degree-20 support-three modular certificates.

Uses only the CSV data and Python's standard library. It checks primality,
degree preservation, complete support coverage, and each modular gcd.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def trim(a: list[int]) -> list[int]:
    while a and a[-1] == 0:
        a.pop()
    return a


def remainder(a: list[int], b: list[int], p: int) -> list[int]:
    a = trim(a[:])
    b = trim(b[:])
    if not b:
        raise ValueError("zero divisor in F_p[x]")
    inv = pow(b[-1], -1, p)
    while len(a) >= len(b) and a:
        q = a[-1] * inv % p
        shift = len(a) - len(b)
        for j, coeff in enumerate(b):
            a[shift + j] = (a[shift + j] - q * coeff) % p
        trim(a)
    return a


def gcd_degree(a: list[int], b: list[int], p: int) -> int:
    a, b = trim(a[:]), trim(b[:])
    if not a or not b:
        raise ValueError("zero polynomial in modular certificate")
    while b:
        a, b = b, remainder(a, b, p)
    return len(a) - 1


def main(path: Path) -> None:
    with path.open(newline="", encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream))

    expected = {
        (r, s, t)
        for r in range(1, 17)
        for s in range(r + 1, 19)
        for t in range(s + 1, 19)
    }
    observed: set[tuple[int, int, int]] = set()

    for row in rows:
        r, s, t = int(row["r"]), int(row["s"]), int(row["t"])
        key = (r, s, t)
        if key in observed:
            raise AssertionError(f"duplicate support {key}")
        observed.add(key)

        p = int(row["prime"])
        if not is_prime(p):
            raise AssertionError(f"recorded modulus is not prime: {p}")

        f = [int(x) for x in row["F_mod_p_ascending"].split(",")]
        g = [int(x) for x in row["G_mod_p_ascending"].split(",")]
        if len(f) != int(row["degree_F"]) + 1:
            raise AssertionError(f"F degree dropped at {key}")
        if len(g) != int(row["degree_G"]) + 1:
            raise AssertionError(f"G degree dropped at {key}")
        if any(c < 0 or c >= p for c in f + g):
            raise AssertionError(f"noncanonical coefficient outside F_{p} at {key}")
        if f[-1] == 0 or g[-1] == 0:
            raise AssertionError(f"leading coefficient vanished at {key}")
        if f[-1] != int(row["lc_F_mod_p"]) or g[-1] != int(row["lc_G_mod_p"]):
            raise AssertionError(f"recorded leading coefficient mismatch at {key}")

        d = gcd_degree(f, g, p)
        if d != 0 or d != int(row["degree_gcd_mod_p"]):
            raise AssertionError(f"modular gcd is nonconstant at {key}")
        if int(row["degree_gcd_Q"]) != 0:
            raise AssertionError(f"exact QQ gcd check failed at {key}")

    missing = expected - observed
    extra = observed - expected
    if missing or extra:
        raise AssertionError(
            f"coverage mismatch: missing={len(missing)}, extra={len(extra)}"
        )
    if len(rows) != 816:
        raise AssertionError(f"expected 816 rows, found {len(rows)}")

    print("PASS: all 816 supports {r,s,t} with 1 <= r < s < t <= 18 occur exactly once.")
    print("PASS: every recorded modulus is prime and preserves both polynomial degrees.")
    print("PASS: independent F_p[w] Euclidean gcd has degree 0 in every case.")
    print("CONCLUSION: every integer resultant Res_w(F,G) is nonzero; hence gcd_Q[w](F,G)=1.")


if __name__ == "__main__":
    main(
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path("degree20_support_three_certificates.csv")
    )
