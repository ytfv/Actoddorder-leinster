#!/usr/bin/env python3
"""Exact degree-20 support-four exclusions for six high-exponent families.

The polynomial is P(X)=X^20+A X^r+B X^s+C X^t+D X^u, with
(r,s,t,u)=(1,2,3,u), 4<=u<=18; (1,2,4,u), 5<=u<=18;
(1,2,5,u), 6<=u<=18; (1,2,6,u), 7<=u<=18; (1,2,7,u), 8<=u<=18;
or (1,2,8,u), 9<=u<=18.
The code treats every possible witness assignment for the four active
Hasse-derivative orders r,s,t,u: normalize the r-witness to 1, use z
for the u-witness, eliminate the coefficients by Cramer's rule, and
check the two remaining derivative conditions by exact resultants.

All calculations are over ZZ/QQ. No multiplicity bound or reduction
modulo a prime is used. Requires SymPy 1.14.0.
"""
from __future__ import annotations

import argparse
import json
import sympy as sp

X, Z, C = sp.symbols("x z c")
A, B, D = sp.symbols("A B D")


FAMILIES = {
    "123": {
        "supports": range(4, 19),
        "delta": "z*(z - 1)**2",
        "singular_gcd": "z*(z - 1)**2",
        "generic_gcd": "z**37*(z - 1)**74",
        "resultant_degrees": (471, 451),
    },
    "124": {
        "supports": range(5, 19),
        "delta": "z*(z - 1)**2*(z + 2)",
        "singular_gcd": "z*(z - 1)**2",
        "generic_gcd": "z**36*(z - 1)**72*(z + 2)**16",
        "resultant_degrees": (504, 464),
    },
    "125": {
        "supports": range(6, 19),
        "delta": "z*(z - 1)**2*(z**2 + 2*z + 3)",
        "singular_gcd": "z*(z - 1)**2",
        "generic_gcd": "z**35*(z - 1)**70*(z**2 + 2*z + 3)**15",
        "resultant_degrees": (535, 475),
    },
    "126": {
        "supports": range(7, 19),
        "delta": "z*(z - 1)**2*(z**3 + 2*z**2 + 3*z + 4)",
        "singular_gcd": "z*(z - 1)**2",
        "generic_gcd": "z**34*(z - 1)**68*(z**3 + 2*z**2 + 3*z + 4)**14",
        "resultant_degrees": (564, 484),
    },
    "127": {
        "supports": range(8, 19),
        "delta": "z*(z - 1)**2*(z**4 + 2*z**3 + 3*z**2 + 4*z + 5)",
        "singular_gcd": "z*(z - 1)**2",
        "generic_gcd": "z**33*(z - 1)**66*(z**4 + 2*z**3 + 3*z**2 + 4*z + 5)**13",
        "resultant_degrees": (591, 491),
    },
    "128": {
        "supports": range(9, 19),
        "delta": "z*(z - 1)**2*(z**5 + 2*z**4 + 3*z**3 + 4*z**2 + 5*z + 6)",
        "singular_gcd": "z*(z - 1)**2",
        "generic_gcd": "z**32*(z - 1)**64*(z**5 + 2*z**4 + 3*z**3 + 4*z**2 + 5*z + 6)**12",
        "resultant_degrees": (616, 496),
    },
}


def centred_support(exponents: tuple[int, int, int, int]) -> tuple[int, ...]:
    """Map X-exponents j to centred support indices m=20-j."""
    return tuple(sorted(20 - j for j in exponents))


def _gcd_many(polynomials, variable):
    result = sp.Poly(polynomials[0], variable, domain=sp.QQ)
    for polynomial in polynomials[1:]:
        result = sp.gcd(result, sp.Poly(polynomial, variable, domain=sp.QQ))
    return result


def generic_branch(support: tuple[int, int, int, int]):
    """Return Delta, singular gcd, both exact resultants and their gcd.

    The u-witness is z. From H_u(P)(z)=0:
        D(z) = -binom(20,u) z^(20-u).
    The equations P(1)=H_r(P)(1)=P(z)=0 are a 3x3
    linear system for A,B,C. Cramer's numerators are A0,B0,C0.
    """
    r, s, t, u = support
    top = sp.binomial(20, u)
    Dz = -top * Z ** (20 - u)
    alpha = sp.binomial(s, r)
    beta = sp.binomial(t, r)
    gamma = sp.binomial(u, r)

    matrix = sp.Matrix([
        [1, 1, 1],
        [1, alpha, beta],
        [Z**r, Z**s, Z**t],
    ])
    rhs = sp.Matrix([
        -1 - Dz,
        -sp.binomial(20, r) - gamma * Dz,
        -Z**20 - Dz * Z**u,
    ])
    delta = sp.expand(matrix.det())
    numerators = []
    for column in range(3):
        replaced = matrix.copy()
        replaced[:, column] = rhs
        numerators.append(sp.expand(replaced.det()))
    A0, B0, C0 = numerators

    # Audit the Cramer identities exactly; these catch coefficient/sign errors.
    for row in range(3):
        lhs = sp.expand(sum(matrix[row, j] * numerators[j] for j in range(3)))
        assert sp.expand(lhs - rhs[row] * delta) == 0

    P0 = sp.expand(
        delta * X**20 + A0 * X**r + B0 * X**s
        + C0 * X**t + Dz * delta * X**u
    )
    Hs0 = sp.expand(
        delta * sp.binomial(20, s) * X ** (20 - s) + B0
        + sp.binomial(t, s) * C0 * X ** (t - s)
        + sp.binomial(u, s) * Dz * delta * X ** (u - s)
    )
    Ht0 = sp.expand(
        delta * sp.binomial(20, t) * X ** (20 - t) + C0
        + sp.binomial(u, t) * Dz * delta * X ** (u - t)
    )

    Rs = sp.Poly(sp.resultant(P0, Hs0, X), Z, domain=sp.QQ)
    Rt = sp.Poly(sp.resultant(P0, Ht0, X), Z, domain=sp.QQ)
    common = sp.gcd(Rs, Rt)
    singular = _gcd_many([delta, A0, B0, C0], Z)
    return (
        sp.Poly(delta, Z, domain=sp.ZZ),
        singular,
        Rs,
        Rt,
        common,
    )


def coincident_branch(support: tuple[int, int, int, int]):
    """Handle z=1, when the r- and u-witnesses coincide."""
    r, s, t, u = support
    coeff = {r: A, s: B, t: C, u: D}
    P = X**20 + sum(value * X**power for power, value in coeff.items())

    def hasse_at_one(order):
        return sp.binomial(20, order) + sum(
            sp.binomial(power, order) * value
            for power, value in coeff.items() if power >= order
        )

    solutions = sp.solve(
        [P.subs(X, 1), hasse_at_one(r), hasse_at_one(u)],
        [A, B, D],
        dict=True,
    )
    if len(solutions) != 1:
        raise AssertionError(f"unexpected rank in coincident branch {support}")
    solution = solutions[0]
    specialised = {
        power: sp.expand(value.subs(solution))
        for power, value in coeff.items()
    }
    P = sp.expand(X**20 + sum(
        value * X**power for power, value in specialised.items()
    ))

    def hasse(order):
        return sp.expand(
            sp.binomial(20, order) * X ** (20 - order)
            + sum(
                sp.binomial(power, order) * value * X ** (power - order)
                for power, value in specialised.items() if power >= order
            )
        )

    # Recheck the three equations used to solve the coefficients.
    assert sp.expand(P.subs(X, 1)) == 0
    assert sp.expand(hasse(r).subs(X, 1)) == 0
    assert sp.expand(hasse(u).subs(X, 1)) == 0

    Rs = sp.Poly(sp.resultant(P, hasse(s), X), C, domain=sp.QQ)
    Rt = sp.Poly(sp.resultant(P, hasse(t), X), C, domain=sp.QQ)
    return solution, sp.gcd(Rs, Rt)


def expected_z1_solution(support):
    r, s, t, u = support
    T = sp.binomial(20, u)
    if (r, s, t) == (1, 2, 3):
        return {
            A: C + 18 - (u - 2) * T,
            B: -2 * C - 19 + (u - 1) * T,
            D: -T,
        }
    if (r, s, t) == (1, 2, 4):
        return {
            A: 2 * C + 18 - (u - 2) * T,
            B: -3 * C - 19 + (u - 1) * T,
            D: -T,
        }
    if (r, s, t) == (1, 2, 6):
        return {
            A: 4 * C + 18 - (u - 2) * T,
            B: -5 * C - 19 + (u - 1) * T,
            D: -T,
        }
    if (r, s, t) == (1, 2, 7):
        return {
            A: 5 * C + 18 - (u - 2) * T,
            B: -6 * C - 19 + (u - 1) * T,
            D: -T,
        }
    if (r, s, t) == (1, 2, 8):
        return {
            A: 6 * C + 18 - (u - 2) * T,
            B: -7 * C - 19 + (u - 1) * T,
            D: -T,
        }
    return {
        A: 3 * C + 18 - (u - 2) * T,
        B: -4 * C - 19 + (u - 1) * T,
        D: -T,
    }


def audit_support(support):
    support = tuple(support)
    if support[:3] == (1, 2, 3):
        family = "123"
    elif support[:3] == (1, 2, 4):
        family = "124"
    elif support[:3] == (1, 2, 5):
        family = "125"
    elif support[:3] == (1, 2, 6):
        family = "126"
    elif support[:3] == (1, 2, 7):
        family = "127"
    elif support[:3] == (1, 2, 8):
        family = "128"
    else:
        raise ValueError(f"unsupported support family: {support}")
    expected = FAMILIES[family]
    delta, singular, Rs, Rt, common = generic_branch(support)

    assert sp.factor(delta.as_expr()) == sp.sympify(expected["delta"])
    assert sp.factor(singular.as_expr()) == sp.sympify(expected["singular_gcd"])
    assert sp.factor(common.as_expr()) == sp.sympify(expected["generic_gcd"])
    assert (Rs.degree(), Rt.degree()) == expected["resultant_degrees"]

    solution, coincident_gcd = coincident_branch(support)
    target = expected_z1_solution(support)
    assert all(sp.expand(solution[key] - value) == 0 for key, value in target.items())
    assert coincident_gcd.degree() == 0

    return {
        "exponents": list(support),
        "centred_support": list(centred_support(support)),
        "family": family,
        "delta": sp.factor(delta.as_expr()).__str__(),
        "singular_consistency_gcd": sp.factor(singular.as_expr()).__str__(),
        "resultant_degrees": [Rs.degree(), Rt.degree()],
        "generic_resultant_gcd": sp.factor(common.as_expr()).__str__(),
        "coincident_branch_gcd_degree": coincident_gcd.degree(),
        "status": "excluded",
    }


def support_cases(family="all", u=None):
    selected = ("123", "124", "125", "126", "127", "128") if family == "all" else (family,)
    out = []
    for name in selected:
        for last in FAMILIES[name]["supports"]:
            if u is not None and last != u:
                continue
            prefix = {
                "123": (1, 2, 3),
                "124": (1, 2, 4),
                "125": (1, 2, 5),
                "126": (1, 2, 6),
                "127": (1, 2, 7),
                "128": (1, 2, 8),
            }[name]
            out.append((*prefix, last))
    return out


def run_audit(family="all", u=None):
    cases = support_cases(family, u)
    results = [audit_support(support) for support in cases]
    return {
        "degree": 20,
        "supports_checked": len(results),
        "excluded": sum(row["status"] == "excluded" for row in results),
        "centred_supports": [row["centred_support"] for row in results],
        "cases": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family", choices=("all", "123", "124", "125", "126", "127", "128"), default="all")
    parser.add_argument("--u", type=int, help="run only a selected final exponent")
    parser.add_argument("--json", help="write the full per-support certificate index")
    args = parser.parse_args()

    result = run_audit(args.family, args.u)
    print(json.dumps({k: v for k, v in result.items() if k != "cases"}, indent=2))
    for row in result["cases"]:
        print(json.dumps(row, sort_keys=True))
    if args.json:
        with open(args.json, "w", encoding="utf-8") as handle:
            json.dump(result, handle, indent=2)
            handle.write("\n")
        print("wrote", args.json)


if __name__ == "__main__":
    main()
