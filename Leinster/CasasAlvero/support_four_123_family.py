#!/usr/bin/env python3
"""Degree-20 support-four certificates for supports {1,2,3,u}, u=13..18.

For the nonsingular Cramer branch, divide the coefficient numerators by
Delta=z(z-1)^2, form the two remaining Hasse-derivative resultants, and
certify their coprimality modulo p=65521. The exact resultant degrees are
certified by a Sylvester-matrix maximum-degree assignment and its tight-edge
leading-coefficient determinant. The z=1 coincident-witness branch is checked
with exact resultants over ZZ[c].
"""
from __future__ import annotations

import argparse
import csv
import math
import sys

import sympy as sp

x, z, c = sp.symbols("x z c")
P = 65521
EXPECTED_DELTA = sp.Poly(z * (z - 1) ** 2, z, domain=sp.ZZ)


def poly_zz(expr, var):
    return sp.Poly(sp.expand(expr), var, domain=sp.ZZ)


def support_polynomials(u: int):
    """Return Delta, Cramer numerators, and Delta-reduced P,H2,H3."""
    if not 13 <= u <= 18:
        raise ValueError(f"u out of range: {u}")
    D = -math.comb(20, u) * z ** (20 - u)
    matrix = sp.Matrix([[1, 1, 1], [1, 2, 3], [z, z**2, z**3]])
    rhs = sp.Matrix([-1 - D, -20 - u * D, -z**20 - D * z**u])
    delta = sp.Poly(sp.expand(matrix.det()), z, domain=sp.ZZ)
    nums = []
    for j in range(3):
        m = matrix.copy()
        m[:, j] = rhs
        nums.append(sp.Poly(sp.expand(m.det()), z, domain=sp.ZZ))
    if delta != EXPECTED_DELTA:
        raise AssertionError(f"unexpected Delta for u={u}: {delta.as_expr()}")
    common = delta
    for q in nums:
        common = sp.gcd(common, q)
    common = common.primitive()[1]
    if common.LC() < 0:
        common = -common
    if common != EXPECTED_DELTA:
        raise AssertionError(f"unexpected singular gcd for u={u}: {common.as_expr()}")

    A0, B0, C0 = nums
    # The following divisions are exact in ZZ[z]. They are valid in the
    # nonsingular branch Delta(z) != 0.
    A = sp.Poly(A0, z).exquo(delta).as_expr()
    B = sp.Poly(B0, z).exquo(delta).as_expr()
    C = sp.Poly(C0, z).exquo(delta).as_expr()
    Dexpr = sp.expand(D)

    p_expr = x**20 + A*x + B*x**2 + C*x**3 + Dexpr*x**u
    h2_expr = (
        sp.binomial(20, 2)*x**18 + B
        + sp.binomial(3, 2)*C*x
        + sp.binomial(u, 2)*Dexpr*x**(u-2)
    )
    h3_expr = (
        sp.binomial(20, 3)*x**17 + C
        + sp.binomial(u, 3)*Dexpr*x**(u-3)
    )
    return sp.expand(p_expr), sp.expand(h2_expr), sp.expand(h3_expr)


def hungarian_min_cost(cost):
    """Square minimum-cost assignment; return matching and dual potentials."""
    n = len(cost)
    if any(len(row) != n for row in cost):
        raise ValueError("cost matrix must be square")
    u = [0] * (n + 1)
    v = [0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)
    inf = 10**15
    for i in range(1, n + 1):
        p[0] = i
        minv = [inf] * (n + 1)
        used = [False] * (n + 1)
        j0 = 0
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
            if delta == inf:
                raise ArithmeticError("no perfect assignment exists")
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
    matching = [None] * n
    for j in range(1, n + 1):
        matching[p[j] - 1] = j - 1
    return matching, u, v


def det_mod(matrix, modulus):
    """Determinant by modular Gaussian elimination."""
    a = [[int(v) % modulus for v in row] for row in matrix]
    n = len(a)
    det = 1
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col] % modulus), None)
        if pivot is None:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            det = -det
        pv = a[col][col] % modulus
        det = (det * pv) % modulus
        inv = pow(pv, -1, modulus)
        for r in range(col + 1, n):
            if a[r][col] % modulus:
                factor = a[r][col] * inv % modulus
                for j in range(col, n):
                    a[r][j] = (a[r][j] - factor * a[col][j]) % modulus
    return det % modulus


def sylvester_initial_determinant(f_expr, g_expr, g_degree, modulus):
    """Return upper degree bound and its leading coefficient modulo p.

    The permutation expansion of the Sylvester determinant has z-degree at
    most the maximum-weight assignment on its entry-degree matrix. Hungarian
    dual potentials identify all tight entries. The determinant of their
    leading-coefficient matrix is exactly the coefficient at that upper bound.
    A nonzero value proves the bound is attained and survives modulo p.
    """
    f = sp.Poly(f_expr, x, domain=sp.ZZ.poly_ring(z))
    g = sp.Poly(g_expr, x, domain=sp.ZZ.poly_ring(z))
    m = f.degree()
    n = g.degree()
    if (m, n) != (20, g_degree):
        raise AssertionError(f"unexpected Sylvester degrees {(m,n)}")
    fcoeff = f.all_coeffs()
    gcoeff = g.all_coeffs()
    rows = []
    for shift in range(n):
        rows.append([0]*shift + fcoeff + [0]*(n-1-shift))
    for shift in range(m):
        rows.append([0]*shift + gcoeff + [0]*(m-1-shift))
    size = m + n
    if len(rows) != size or any(len(row) != size for row in rows):
        raise AssertionError("bad Sylvester matrix dimensions")

    degree_matrix = []
    lead_matrix = []
    big = 10**9
    for row in rows:
        drow, lrow = [], []
        for entry in row:
            if entry == 0:
                drow.append(None)
                lrow.append(0)
            else:
                cp = sp.Poly(entry, z, domain=sp.ZZ)
                drow.append(cp.degree())
                lrow.append(int(cp.LC()) % modulus)
        degree_matrix.append(drow)
        lead_matrix.append(lrow)

    cost = [[big if d is None else -d for d in row] for row in degree_matrix]
    match, dual_u, dual_v = hungarian_min_cost(cost)
    # Check the entire dual certificate, not merely the matched edges:
    # every nonzero Sylvester entry must satisfy the Hungarian dual inequality.
    for i in range(size):
        for j in range(size):
            if degree_matrix[i][j] is not None:
                reduced_cost = cost[i][j] - dual_u[i+1] - dual_v[j+1]
                if reduced_cost < 0:
                    raise ArithmeticError(
                        f"Hungarian dual infeasible at Sylvester entry {(i,j)}"
                    )

    for i, j in enumerate(match):
        if degree_matrix[i][j] is None:
            raise ArithmeticError("maximum-degree matching used a zero entry")
        if cost[i][j] - dual_u[i+1] - dual_v[j+1] != 0:
            raise ArithmeticError("Hungarian dual failed on matched edge")
    degree_bound = sum(degree_matrix[i][j] for i, j in enumerate(match))
    dual_bound = -(sum(dual_u[1:]) + sum(dual_v[1:]))
    if degree_bound != dual_bound:
        raise ArithmeticError("assignment primal/dual values disagree")

    tight_lead = []
    for i in range(size):
        row = []
        for j in range(size):
            d = degree_matrix[i][j]
            if d is not None and cost[i][j] - dual_u[i+1] - dual_v[j+1] == 0:
                row.append(lead_matrix[i][j])
            else:
                row.append(0)
        tight_lead.append(row)
    leading_det = det_mod(tight_lead, modulus)
    return degree_bound, leading_det


def modular_generic_certificate(u):
    p_expr, h2_expr, h3_expr = support_polynomials(u)
    bound2, lead2 = sylvester_initial_determinant(p_expr, h2_expr, 18, P)
    bound3, lead3 = sylvester_initial_determinant(p_expr, h3_expr, 17, P)
    if (bound2, bound3) != (357, 340):
        raise AssertionError(f"unexpected resultant degree bounds {(bound2,bound3)}")
    if lead2 == 0 or lead3 == 0:
        raise AssertionError(f"leading coefficient vanishes mod p for u={u}")

    domain = sp.GF(P).poly_ring(z)
    pp = sp.Poly(p_expr, x, domain=domain)
    h2 = sp.Poly(h2_expr, x, domain=domain)
    h3 = sp.Poly(h3_expr, x, domain=domain)
    if (pp.degree(), h2.degree(), h3.degree()) != (20, 18, 17):
        raise AssertionError("input x-degree dropped modulo p")
    rs = pp.resultant(h2)
    rt = pp.resultant(h3)
    rs_z = sp.Poly(rs.as_expr(), z, modulus=P)
    rt_z = sp.Poly(rt.as_expr(), z, modulus=P)
    if (rs_z.degree(), rt_z.degree()) != (bound2, bound3):
        raise AssertionError(
            f"modular resultant degree mismatch for u={u}: "
            f"{(rs_z.degree(),rt_z.degree())} != {(bound2,bound3)}"
        )
    modular_gcd = sp.gcd(rs_z, rt_z)
    if modular_gcd.degree() != 0:
        raise AssertionError(
            f"generic resultants have nontrivial modular gcd for u={u}: "
            f"degree {modular_gcd.degree()}"
        )
    return bound2, lead2, bound3, lead3


def coincident_certificate(u):
    c = sp.Symbol("c")
    C20u = math.comb(20, u)
    A = c + 18 - (u - 2) * C20u
    B = -19 + (u - 1) * C20u - 2*c
    D = -C20u
    p_expr = x**20 + A*x + B*x**2 + c*x**3 + D*x**u
    h2_expr = (
        sp.binomial(20, 2)*x**18 + B
        + sp.binomial(3, 2)*c*x
        + sp.binomial(u, 2)*D*x**(u-2)
    )
    h3_expr = (
        sp.binomial(20, 3)*x**17 + c
        + sp.binomial(u, 3)*D*x**(u-3)
    )
    r2 = sp.Poly(sp.expand(sp.resultant(p_expr, h2_expr, x)), c, domain=sp.ZZ)
    r3 = sp.Poly(sp.expand(sp.resultant(p_expr, h3_expr, x)), c, domain=sp.ZZ)
    gcd = sp.gcd(r2, r3)
    if (r2.degree(), r3.degree(), gcd.degree()) != (21, 20, 0):
        raise AssertionError(
            f"coincident branch failed for u={u}: "
            f"degrees {(r2.degree(),r3.degree(),gcd.degree())}"
        )
    return A, B, D, r2.degree(), r3.degree()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", type=int, choices=range(13, 19), required=True)
    args = parser.parse_args()
    u = args.case
    d2, l2, d3, l3 = modular_generic_certificate(u)
    A, B, D, cd2, cd3 = coincident_certificate(u)
    print(
        f"PASS u={u}: generic resultant degrees {d2},{d3}; "
        f"leading determinants mod {P}: {l2},{l3}; "
        f"modular gcd=1; coincident degrees {cd2},{cd3}; gcd=1",
        file=sys.stderr, flush=True,
    )
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "u", "degree_R2", "leading_det_R2_mod_p", "degree_R3",
        "leading_det_R3_mod_p", "generic_gcd_degree_mod_p",
        "A_of_c", "B_of_c", "D", "coincident_resultant_degree_2",
        "coincident_resultant_degree_3",
    ])
    writer.writerow((u, d2, l2, d3, l3, 0, str(A), str(B), D, cd2, cd3))


if __name__ == "__main__":
    main()
