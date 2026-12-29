#!/usr/bin/env python3
"""Exact modular certificate for the generic branch of {1,2,3,u}, u=13..18.

For P=x^20+A*x+B*x^2+C*x^3+D*x^u, normalise the order-1 witness to 1
and the order-u witness to z.  Cramer's rule gives integer numerator
polynomials A0,B0,C0 over Z[z], with determinant Delta.  The two remaining
witnesses force resultants Rs=Res_x(P0,H2) and Rt=Res_x(P0,H3) to vanish.

The computation is modulo p=65521.  It is upgraded to an exact Q[z]
coprimality certificate as follows.

* The maximum-weight perfect matching in the Sylvester matrix, with entry
  weights deg_z(entry), bounds the degree of the determinant from above.
  The modular resultant attains that bound, so its characteristic-zero
  degree is preserved.
* The minimum-weight perfect matchings with entry weights ord_z(entry) and
  ord_{z=1}(entry) bound the corresponding valuations of the determinant
  from below.  For both resultants these bounds imply divisibility by
  z^37*(z-1)^74 over Z[z].
* The modular gcd is exactly z^37*(z-1)^74.  Since the resultants retain
  their degrees modulo p, every primitive common factor over Q also retains
  its degree modulo p.  Its degree is therefore at most 111; the exact
  common factor already known to divide both resultants has degree 111.
  Hence gcd_Q(Rs,Rt)=z^37*(z-1)^74.

Consequently the two generic-branch resultants have no common root away
from z=0,1 for these six supports.  This is a finite, exact certificate,
not a numerical approximation.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys

import sympy as sp

x, z = sp.symbols("x z")
EXPECTED_FACTOR = z**37 * (z - 1)**74


def hungarian_min(cost: list[list[int]]) -> list[int]:
    """Return a minimum-cost perfect assignment (row -> column)."""
    n = len(cost)
    if n == 0 or any(len(row) != n for row in cost):
        raise ValueError("assignment matrix must be nonempty and square")
    inf = 10**18
    u = [0] * (n + 1)
    v = [0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)

    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [inf] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = inf
            j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            if delta >= inf // 2:
                raise ArithmeticError("Sylvester matrix has no nonzero perfect matching")
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break

    assignment = [-1] * n
    for j in range(1, n + 1):
        if p[j]:
            assignment[p[j] - 1] = j - 1
    if any(j < 0 for j in assignment):
        raise ArithmeticError("incomplete Sylvester assignment")
    return assignment


def valuation(poly: sp.Poly, point: int) -> int | None:
    """Exact multiplicity of z=point as a root; None for the zero polynomial."""
    if poly.is_zero:
        return None
    factor = sp.Poly(z - point, z, domain=sp.ZZ)
    quotient = poly
    order = 0
    while not quotient.is_zero and quotient.eval(point) == 0:
        quotient = quotient.exquo(factor)
        order += 1
    return order


def sylvester_coefficients(f: sp.Expr, g: sp.Expr) -> list[list[sp.Poly | None]]:
    """Sylvester matrix with entries represented as polynomials in Z[z]."""
    pf = sp.Poly(f, x)
    pg = sp.Poly(g, x)
    m, n = pf.degree(), pg.degree()
    if m < 0 or n < 0:
        raise ValueError("zero input polynomial")
    size = m + n
    fcoeffs = [
        sp.Poly(pf.nth(k), z, domain=sp.ZZ)
        for k in range(m, -1, -1)
    ]
    gcoeffs = [
        sp.Poly(pg.nth(k), z, domain=sp.ZZ)
        for k in range(n, -1, -1)
    ]

    rows: list[list[sp.Poly | None]] = []
    for shift in range(n):
        row: list[sp.Poly | None] = [None] * size
        for i, coefficient in enumerate(fcoeffs):
            if not coefficient.is_zero:
                row[shift + i] = coefficient
        rows.append(row)
    for shift in range(m):
        row = [None] * size
        for i, coefficient in enumerate(gcoeffs):
            if not coefficient.is_zero:
                row[shift + i] = coefficient
        rows.append(row)
    if len(rows) != size:
        raise AssertionError("incorrect Sylvester matrix size")
    return rows


def matching_bound(
    matrix: list[list[sp.Poly | None]], kind: str
) -> int:
    """Compute a determinant degree upper bound or root-valuation lower bound."""
    n = len(matrix)
    weights: list[list[int | None]] = [[None] * n for _ in range(n)]
    for i, row in enumerate(matrix):
        for j, coefficient in enumerate(row):
            if coefficient is None or coefficient.is_zero:
                continue
            if kind == "degree":
                weights[i][j] = int(coefficient.degree())
            elif kind == "z0":
                weights[i][j] = valuation(coefficient, 0)
            elif kind == "z1":
                weights[i][j] = valuation(coefficient, 1)
            else:
                raise ValueError(f"unknown matching weight {kind}")

    finite = [w for row in weights for w in row if w is not None]
    if not finite:
        raise ArithmeticError("Sylvester matrix has no nonzero entries")

    if kind == "degree":
        top = max(finite)
        missing_cost = 10**9
        costs = [
            [missing_cost if w is None else top - w for w in row]
            for row in weights
        ]
        assignment = hungarian_min(costs)
        if any(weights[i][j] is None for i, j in enumerate(assignment)):
            raise ArithmeticError("no nonzero perfect matching for degree bound")
        return sum(int(weights[i][j]) for i, j in enumerate(assignment))

    missing_cost = 10**9
    costs = [
        [missing_cost if w is None else w for w in row]
        for row in weights
    ]
    assignment = hungarian_min(costs)
    if any(weights[i][j] is None for i, j in enumerate(assignment)):
        raise ArithmeticError(f"no nonzero perfect matching for {kind} bound")
    return sum(int(weights[i][j]) for i, j in enumerate(assignment))


def generic_inputs(u: int) -> tuple[sp.Expr, sp.Expr, sp.Expr, sp.Expr]:
    """Return Delta, P0, H^[2]_0 and H^[3]_0 over Z[z,x]."""
    if not 13 <= u <= 18:
        raise ValueError("this certificate covers 13 <= u <= 18")
    s, t = 2, 3
    D = -math.comb(20, u) * z ** (20 - u)
    matrix = sp.Matrix([
        [1, 1, 1],
        [1, s, t],
        [z, z**s, z**t],
    ])
    rhs = sp.Matrix([
        -1 - D,
        -20 - u * D,
        -z**20 - D * z**u,
    ])
    delta = sp.expand(matrix.det())
    numerators = []
    for column in range(3):
        replaced = matrix.copy()
        replaced[:, column] = rhs
        numerators.append(sp.expand(replaced.det()))
    A0, B0, C0 = numerators

    P0 = sp.expand(
        delta * x**20 + A0 * x + B0 * x**2 + C0 * x**3
        + D * delta * x**u
    )
    H2 = sp.expand(
        delta * math.comb(20, 2) * x**18
        + B0 + math.comb(3, 2) * C0 * x
        + math.comb(u, 2) * D * delta * x ** (u - 2)
    )
    H3 = sp.expand(
        delta * math.comb(20, 3) * x**17
        + C0 + math.comb(u, 3) * D * delta * x ** (u - 3)
    )
    return delta, P0, H2, H3


def modular_resultant(f: sp.Expr, g: sp.Expr, prime: int) -> sp.Poly:
    """Compute Res_x(f,g) in GF(prime)[z]."""
    ring = sp.GF(prime).poly_ring(z)
    fp = sp.Poly(f, x, domain=ring)
    gp = sp.Poly(g, x, domain=ring)
    return sp.Poly(fp.resultant(gp), z, modulus=prime)


def certificate(u: int, prime: int) -> tuple[int, ...]:
    delta, P0, H2, H3 = generic_inputs(u)
    expected_input_degrees = ((20, 18), (20, 17))
    rows = []
    modular = []

    for g, expected_degrees in ((H2, expected_input_degrees[0]),
                                (H3, expected_input_degrees[1])):
        matrix = sylvester_coefficients(P0, g)
        degree_bound = matching_bound(matrix, "degree")
        z0_bound = matching_bound(matrix, "z0")
        z1_bound = matching_bound(matrix, "z1")

        ring = sp.GF(prime).poly_ring(z)
        fp = sp.Poly(P0, x, domain=ring)
        gp = sp.Poly(g, x, domain=ring)
        actual_degrees = (fp.degree(), gp.degree())
        if actual_degrees != expected_degrees:
            raise ArithmeticError(
                f"x-degree drop for u={u}: {actual_degrees} != {expected_degrees}"
            )

        result = sp.Poly(fp.resultant(gp), z, modulus=prime)
        if result.degree() != degree_bound:
            raise ArithmeticError(
                f"z-degree mismatch for u={u}: modular {result.degree()}, "
                f"matching upper bound {degree_bound}"
            )
        if z0_bound < 37 or z1_bound < 74:
            raise ArithmeticError(
                f"insufficient common-factor valuation for u={u}: "
                f"z^({z0_bound}) and (z-1)^({z1_bound})"
            )
        rows.append((result.degree(), degree_bound, z0_bound, z1_bound))
        modular.append(result)

    common = modular[0].gcd(modular[1]).monic()
    expected = sp.Poly(EXPECTED_FACTOR, z, modulus=prime)
    if common != expected:
        raise ArithmeticError(
            f"unexpected modular resultant gcd for u={u}: "
            f"degree {common.degree()}, factor {sp.factor(common.as_expr(), modulus=prime)}"
        )

    return (
        u,
        rows[0][0], rows[0][1], rows[0][2], rows[0][3],
        rows[1][0], rows[1][1], rows[1][2], rows[1][3],
        common.degree(),
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, default=65521)
    parser.add_argument("--min-u", type=int, default=13)
    parser.add_argument("--max-u", type=int, default=18)
    args = parser.parse_args()

    if not sp.isprime(args.prime):
        raise ValueError(f"--prime must be prime, got {args.prime}")
    if not 13 <= args.min_u <= args.max_u <= 18:
        raise ValueError("require 13 <= min-u <= max-u <= 18")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "u",
        "deg_R2_mod_p", "degree_bound_R2", "ord_z_lower_R2", "ord_z_minus_1_lower_R2",
        "deg_R3_mod_p", "degree_bound_R3", "ord_z_lower_R3", "ord_z_minus_1_lower_R3",
        "modular_gcd_degree",
    ])
    for u in range(args.min_u, args.max_u + 1):
        writer.writerow(certificate(u, args.prime))

    print(
        f"PASS: generic branch excluded for u={args.min_u}..{args.max_u}; "
        f"prime={args.prime}; exact Q[z] gcd z^37*(z-1)^74 for every support",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
