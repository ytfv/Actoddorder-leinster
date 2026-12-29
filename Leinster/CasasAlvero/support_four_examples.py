#!/usr/bin/env python3
"""Reproduce the exact support-four exclusions in Degree20SupportFour.md."""
from __future__ import annotations

import sympy as sp

x, z, c = sp.symbols("x z c")


def gcd_many(polynomials, variable):
    result = sp.Poly(polynomials[0], variable, domain=sp.ZZ)
    for polynomial in polynomials[1:]:
        result = sp.gcd(result, sp.Poly(polynomial, variable, domain=sp.ZZ))
    return result


def generic_branch(r, s, t, u):
    top = sp.binomial(20, u)
    D = -top * z ** (20 - u)
    alpha = sp.binomial(s, r)
    beta = sp.binomial(t, r)
    gamma = sp.binomial(u, r)
    matrix = sp.Matrix([
        [1, 1, 1],
        [1, alpha, beta],
        [z**r, z**s, z**t],
    ])
    rhs = sp.Matrix([
        -1 - D,
        -sp.binomial(20, r) - gamma * D,
        -z**20 - D * z**u,
    ])
    delta = sp.expand(matrix.det())
    numerators = []
    for column in range(3):
        replaced = matrix.copy()
        replaced[:, column] = rhs
        numerators.append(sp.expand(replaced.det()))
    A0, B0, C0 = numerators

    P0 = (
        delta * x**20 + A0 * x**r + B0 * x**s
        + C0 * x**t + D * delta * x**u
    )
    Hs0 = (
        delta * sp.binomial(20, s) * x**(20 - s) + B0
        + sp.binomial(t, s) * C0 * x**(t - s)
        + sp.binomial(u, s) * D * delta * x**(u - s)
    )
    Ht0 = (
        delta * sp.binomial(20, t) * x**(20 - t) + C0
        + sp.binomial(u, t) * D * delta * x**(u - t)
    )
    Rs = sp.resultant(P0, Hs0, x)
    Rt = sp.resultant(P0, Ht0, x)
    return (
        sp.Poly(delta, z, domain=sp.ZZ),
        gcd_many([delta, A0, B0, C0], z),
        sp.Poly(Rs, z, domain=sp.ZZ),
        sp.Poly(Rt, z, domain=sp.ZZ),
        sp.gcd(sp.Poly(Rs, z, domain=sp.ZZ),
               sp.Poly(Rt, z, domain=sp.ZZ)),
    )


def coincident_branch(r, s, t, u):
    coeff = {
        r: sp.Symbol("A"), s: sp.Symbol("B"),
        t: c, u: sp.Symbol("D"),
    }
    A, B, D = coeff[r], coeff[s], coeff[u]
    P = x**20 + sum(value * x**power for power, value in coeff.items())

    def hasse_at_one(order):
        return sp.binomial(20, order) + sum(
            sp.binomial(power, order) * value
            for power, value in coeff.items() if power >= order
        )

    solution = sp.solve(
        [P.subs(x, 1), hasse_at_one(r), hasse_at_one(u)],
        [A, B, D],
        dict=True,
    )
    if len(solution) != 1:
        raise AssertionError(f"unexpected rank in coincident branch {(r,s,t,u)}")
    coeff = {
        power: sp.expand(value.subs(solution[0]))
        for power, value in coeff.items()
    }
    P = sp.expand(
        x**20 + sum(value * x**power for power, value in coeff.items())
    )

    def hasse(order):
        return sp.binomial(20, order) * x ** (20 - order) + sum(
            sp.binomial(power, order) * value * x ** (power - order)
            for power, value in coeff.items() if power >= order
        )

    Rs = sp.resultant(P, hasse(s), x)
    Rt = sp.resultant(P, hasse(t), x)
    return solution[0], sp.gcd(
        sp.Poly(Rs, c, domain=sp.ZZ),
        sp.Poly(Rt, c, domain=sp.ZZ),
    )


def main():
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--family", choices=("all", "123", "124"), default="all",
        help="choose {1,2,3,u}, {1,2,4,u}, or both families",
    )
    parser.add_argument("--u", type=int, help="run only a selected final support index")
    args = parser.parse_args()

    families = {
        "123": [
            ((1, 2, 3, u), "z*(z - 1)**2",
             "z*(z - 1)**2", "z**37*(z - 1)**74")
            for u in range(4, 19)
        ],
        "124": [
            ((1, 2, 4, u), "z*(z - 1)**2*(z + 2)",
             "z*(z - 1)**2", "z**36*(z - 1)**72*(z + 2)**16")
            for u in range(5, 10)
        ],
    }
    selected = ("123", "124") if args.family == "all" else (args.family,)
    cases = [
        (family, case)
        for family in selected
        for case in families[family]
        if args.u is None or case[0][3] == args.u
    ]

    for family, (support, delta_expected, singular_expected, gcd_expected) in cases:
        delta, singular, Rs, Rt, common = generic_branch(*support)
        assert sp.factor(delta.as_expr()) == sp.sympify(delta_expected)
        assert sp.factor(singular.as_expr()) == sp.sympify(singular_expected)
        assert sp.factor(common.as_expr()) == sp.sympify(gcd_expected)
        expected_degrees = (471, 451) if family == "123" else (504, 464)
        assert (Rs.degree(), Rt.degree()) == expected_degrees
        solution, coincident_gcd = coincident_branch(*support)
        assert coincident_gcd.degree() == 0
        print(
            support,
            "deg(Rs)=", Rs.degree(),
            "deg(Rt)=", Rt.degree(),
            "generic_gcd=", sp.factor(common.as_expr()),
            "singular_gcd=", sp.factor(singular.as_expr()),
            "z=1_solution=", solution,
            "z=1_gcd=1",
            flush=True,
        )


if __name__ == "__main__":
    main()
