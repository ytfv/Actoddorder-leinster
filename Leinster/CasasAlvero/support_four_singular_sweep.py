#!/usr/bin/env python3
"""Exact singular-branch gcd certificate for all centroid support-four cases.

After the p=19 centroid-simple-root reduction, every support-four set has
the form {1,s,t,u} with 2 <= s < t < u <= 18.  For each such support, this
script forms the 3x3 Cramer system for A,B,C after eliminating
D = -binom(20,u) z^(20-u), and checks exactly over ZZ[z] that

    gcd(Delta, A0, B0, C0) = z (z - 1)^2.

Thus a singular Cramer branch can occur only at z=0 or z=1.
"""

from __future__ import annotations

import csv
import math
import sys

import sympy as sp


z = sp.Symbol("z")
EXPECTED = sp.Poly(z * (z - 1) ** 2, z, domain=sp.ZZ)


def singular_row(s: int, t: int, u: int) -> tuple[int, ...]:
    """Return one exact certificate row for 2 <= s < t < u <= 18."""
    if not (2 <= s < t < u <= 18):
        raise ValueError(f"invalid support triple {(s, t, u)}")

    D = -math.comb(20, u) * z ** (20 - u)
    matrix = sp.Matrix(
        [
            [1, 1, 1],
            [1, s, t],
            [z, z**s, z**t],
        ]
    )
    rhs = sp.Matrix(
        [
            -1 - D,
            -20 - u * D,
            -z**20 - D * z**u,
        ]
    )

    delta = sp.Poly(sp.expand(matrix.det()), z, domain=sp.ZZ)
    numerators: list[sp.Poly] = []
    for column in range(3):
        replaced = matrix.copy()
        replaced[:, column] = rhs
        numerators.append(
            sp.Poly(sp.expand(replaced.det()), z, domain=sp.ZZ)
        )

    common = delta
    for numerator in numerators:
        common = common.gcd(numerator)

    # Normalize the gcd to its primitive representative with positive
    # leading coefficient before comparing it with z(z-1)^2.
    primitive = common.primitive()[1]
    if primitive.LC() < 0:
        primitive = -primitive
    if primitive != EXPECTED:
        raise ArithmeticError(
            f"unexpected singular gcd for {(s, t, u)}: {primitive.as_expr()}"
        )

    # Independently check the claimed common factor divides each input.
    for polynomial in (delta, *numerators):
        if not polynomial.rem(EXPECTED).is_zero:
            raise ArithmeticError(
                f"z(z-1)^2 does not divide an input for {(s, t, u)}"
            )

    return (
        s,
        t,
        u,
        delta.degree(),
        numerators[0].degree(),
        numerators[1].degree(),
        numerators[2].degree(),
        primitive.degree(),
    )


def main() -> None:
    rows = [
        singular_row(s, t, u)
        for s in range(2, 18)
        for t in range(s + 1, 19)
        for u in range(t + 1, 19)
    ]
    expected_count = math.comb(17, 3)
    if len(rows) != expected_count or expected_count != 680:
        raise AssertionError(
            f"expected 680 support-four triples, found {len(rows)}"
        )

    writer = csv.writer(sys.stdout, lineterminator="\\n")
    writer.writerow(
        [
            "s",
            "t",
            "u",
            "degree_delta",
            "degree_A0",
            "degree_B0",
            "degree_C0",
            "degree_common_gcd",
        ]
    )
    writer.writerows(rows)
    print(
        "PASS: all 680 supports have exact singular gcd z*(z-1)^2",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
