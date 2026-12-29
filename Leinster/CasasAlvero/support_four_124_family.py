#!/usr/bin/env python3
"""Degree-20 support-four certificates for {1,2,4,u}, u=6..18.

The common Cramer singular factor is G=z(z-1)^2, while
Delta=G(z+2). After dividing the Cramer numerators by G, the generic
resultants have exact z-degrees 390 and 356. Sylvester max-degree and
local-valuation certificates prove that both contain exactly (z+2)^16.
The quotients are coprime modulo 65521, so their exact gcd over Q[z] is 1.
The only common root of the original resultant pair is therefore z=-2,
which is inconsistent with the exact Cramer singular gcd.
"""
from __future__ import annotations

import argparse
import csv
import math
import sys

import sympy as sp
import support_four_123_family as base

x, z = base.x, base.z
P = base.P
SINGULAR_FACTOR = sp.Poly(z * (z - 1) ** 2, z, domain=sp.ZZ)


def support_polynomials(u: int):
    if not 6 <= u <= 18:
        raise ValueError(f"u out of range: {u}")
    D = -math.comb(20, u) * z ** (20 - u)
    matrix = sp.Matrix([[1, 1, 1], [1, 2, 4], [z, z**2, z**4]])
    rhs = sp.Matrix([-1 - D, -20 - u * D, -z**20 - D * z**u])
    delta = sp.Poly(sp.expand(matrix.det()), z, domain=sp.ZZ)
    nums = []
    for j in range(3):
        m = matrix.copy()
        m[:, j] = rhs
        nums.append(sp.Poly(sp.expand(m.det()), z, domain=sp.ZZ))

    common = delta
    for q in nums:
        common = sp.gcd(common, q)
    common = common.primitive()[1]
    if common.LC() < 0:
        common = -common
    if delta != SINGULAR_FACTOR * sp.Poly(z + 2, z, domain=sp.ZZ):
        raise AssertionError(f"unexpected Delta for u={u}: {delta.as_expr()}")
    if common != SINGULAR_FACTOR:
        raise AssertionError(f"unexpected Cramer singular gcd for u={u}: {common.as_expr()}")

    A0, B0, C0 = nums
    # Divide P0 and its Hasse derivatives by G=z(z-1)^2. On the branch
    # Delta != 0, G is nonzero, so common roots are unchanged.
    A = A0.exquo(SINGULAR_FACTOR).as_expr()
    B = B0.exquo(SINGULAR_FACTOR).as_expr()
    C = C0.exquo(SINGULAR_FACTOR).as_expr()
    lead = delta.exquo(SINGULAR_FACTOR).as_expr()  # exactly z+2
    Dexpr = sp.expand(D)

    p_expr = (
        lead*x**20 + A*x + B*x**2 + C*x**4 + Dexpr*lead*x**u
    )
    h2_expr = (
        lead*sp.binomial(20, 2)*x**18 + B
        + sp.binomial(4, 2)*C*x**2
        + sp.binomial(u, 2)*Dexpr*lead*x**(u-2)
    )
    h4_expr = (
        lead*sp.binomial(20, 4)*x**16 + C
        + sp.binomial(u, 4)*Dexpr*lead*x**(u-4)
    )
    return sp.expand(p_expr), sp.expand(h2_expr), sp.expand(h4_expr)


def sylvester_rows(f_expr, g_expr, g_degree):
    f = sp.Poly(f_expr, x, domain=sp.ZZ.poly_ring(z))
    g = sp.Poly(g_expr, x, domain=sp.ZZ.poly_ring(z))
    m, n = f.degree(), g.degree()
    if (m, n) != (20, g_degree):
        raise AssertionError(f"unexpected Sylvester degrees {(m,n)}")
    fc, gc = f.all_coeffs(), g.all_coeffs()
    rows = []
    for shift in range(n):
        rows.append([0]*shift + fc + [0]*(n-1-shift))
    for shift in range(m):
        rows.append([0]*shift + gc + [0]*(m-1-shift))
    return rows


def sylvester_valuation_certificate(f_expr, g_expr, g_degree, point=-2):
    """Certify the exact order of the Sylvester determinant at z=point."""
    w = sp.Symbol("w")
    rows = sylvester_rows(f_expr, g_expr, g_degree)
    size = len(rows)
    valuations, initial_coeffs = [], []
    forbidden = 10**9
    for row in rows:
        vrow, crow = [], []
        for entry in row:
            if entry == 0:
                vrow.append(None)
                crow.append(0)
            else:
                shifted = sp.Poly(
                    sp.expand(entry.subs(z, w + point)), w, domain=sp.ZZ
                )
                valuation = min(mon[0][0] for mon in shifted.terms())
                vrow.append(valuation)
                crow.append(int(shifted.nth(valuation)) % P)
        valuations.append(vrow)
        initial_coeffs.append(crow)

    costs = [
        [forbidden if v is None else v for v in row]
        for row in valuations
    ]
    matching, dual_u, dual_v = base.hungarian_min_cost(costs)
    order = sum(valuations[i][j] for i, j in enumerate(matching))
    dual_order = sum(dual_u[1:]) + sum(dual_v[1:])
    if order != dual_order:
        raise ArithmeticError("valuation assignment primal/dual mismatch")

    tight_initial = []
    for i in range(size):
        row = []
        for j in range(size):
            v = valuations[i][j]
            if v is not None and costs[i][j] - dual_u[i+1] - dual_v[j+1] == 0:
                row.append(initial_coeffs[i][j])
            else:
                row.append(0)
        tight_initial.append(row)
    leading_det = base.det_mod(tight_initial, P)
    return order, leading_det


def modular_generic_certificate(u):
    p_expr, h2_expr, h4_expr = support_polynomials(u)
    degree2, leading2 = base.sylvester_initial_determinant(p_expr, h2_expr, 18, P)
    degree4, leading4 = base.sylvester_initial_determinant(p_expr, h4_expr, 16, P)
    order2, valuation_leading2 = sylvester_valuation_certificate(p_expr, h2_expr, 18)
    order4, valuation_leading4 = sylvester_valuation_certificate(p_expr, h4_expr, 16)

    if (degree2, degree4, order2, order4) != (390, 356, 16, 16):
        raise AssertionError(
            f"unexpected generic certificate data for u={u}: "
            f"{(degree2,degree4,order2,order4)}"
        )
    if not all((leading2, leading4, valuation_leading2, valuation_leading4)):
        raise AssertionError(f"a leading determinant vanished modulo {P} for u={u}")

    domain = sp.GF(P).poly_ring(z)
    pp = sp.Poly(p_expr, x, domain=domain)
    h2 = sp.Poly(h2_expr, x, domain=domain)
    h4 = sp.Poly(h4_expr, x, domain=domain)
    if (pp.degree(), h2.degree(), h4.degree()) != (20, 18, 16):
        raise AssertionError("input x-degree dropped modulo p")
    r2 = sp.Poly(pp.resultant(h2).as_expr(), z, modulus=P)
    r4 = sp.Poly(pp.resultant(h4).as_expr(), z, modulus=P)
    if (r2.degree(), r4.degree()) != (degree2, degree4):
        raise AssertionError("modular resultant degree does not attain exact bound")

    singular_mod = sp.Poly((z + 2)**16, z, modulus=P)
    q2 = r2.exquo(singular_mod)
    q4 = r4.exquo(singular_mod)
    if (q2.degree(), q4.degree()) != (374, 340):
        raise AssertionError("unexpected degrees after removing (z+2)^16")
    residual_gcd = sp.gcd(q2, q4)
    if residual_gcd.degree() != 0:
        raise AssertionError(
            f"residual generic resultants have gcd degree {residual_gcd.degree()} for u={u}"
        )
    return (
        degree2, leading2, degree4, leading4,
        order2, valuation_leading2, order4, valuation_leading4,
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", type=int, choices=range(6, 19), required=True)
    u = parser.parse_args().case
    data = modular_generic_certificate(u)
    print(
        f"PASS u={u}: resultant degrees 390,356; exact (z+2)-orders 16,16; "
        f"residual modular gcd=1",
        file=sys.stderr,
        flush=True,
    )
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "u", "degree_R2", "leading_det_R2_mod_p", "degree_R4",
        "leading_det_R4_mod_p", "order_z_plus_2_R2", "valuation_det_R2_mod_p",
        "order_z_plus_2_R4", "valuation_det_R4_mod_p", "residual_gcd_degree_mod_p",
    ])
    writer.writerow((u, *data, 0))


if __name__ == "__main__":
    main()
