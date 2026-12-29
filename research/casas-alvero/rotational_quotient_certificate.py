#!/usr/bin/env python3
"""Exact checks for rotational_quotient_reduction.md.

Requires SymPy (the repository Casas--Alvero workflow already pins it).
The script verifies coefficient identities modulo alpha**d = beta and checks
the integer inequalities used in the two all-degree propositions over a
finite, explicitly printed parameter box. The paper proof, not this finite
loop, establishes the universal inequalities.
"""
from math import comb


def quotient_coefficient_identity_check():
    import sympy as sp

    x, t, alpha = sp.symbols("x t alpha")
    tested = 0
    for d in range(2, 5):
        for s in range(1, d + 1):
            for m in range(1, 5):
                patterns = {(m,)}
                if m >= 2:
                    patterns.add((1, m - 1))
                    patterns.add((m - 1, 1))
                if m >= 3:
                    patterns.add((1, 1, m - 2))
                for multiplicities in sorted(patterns):
                    betas = [2, 5, 7][: len(multiplicities)]
                    if len(set(betas)) != len(betas):
                        raise AssertionError("test roots must be distinct")
                    p = sp.Integer(1)
                    g = (1 + alpha * t) ** s
                    for beta, multiplicity in zip(betas, multiplicities):
                        p *= (x - beta) ** multiplicity
                        g *= ((1 + alpha * t) ** d - beta * t**d) ** multiplicity
                    p = sp.Poly(sp.expand(p), x)
                    g = sp.Poly(sp.expand(g), t)
                    n = s + d * m
                    relation = sp.Poly(alpha**d - betas[0], alpha)

                    for ell in range(1, m + 1):
                        raw = g.coeff_monomial(t ** (d * ell))
                        reduced = sp.rem(sp.Poly(raw, alpha), relation).as_expr()
                        expected = sp.Integer(0)
                        for h in range(ell + 1):
                            c_h = p.coeff_monomial(x ** (m - h))
                            expected += (
                                c_h
                                * comb(n - d * h, d * (ell - h))
                                * betas[0] ** (ell - h)
                            )
                        if sp.simplify(reduced - expected) != 0:
                            raise AssertionError(
                                f"coefficient identity failed at "
                                f"d={d}, s={s}, m={m}, "
                                f"multiplicities={multiplicities}, ell={ell}"
                            )
                        tested += 1

    print(f"coefficient identity: {tested} exact quotient-ring checks passed")


def universal_inequality_checks():
    checked_q1 = 0
    checked_m2 = 0
    for d in range(2, 31):
        for s in range(1, d + 1):
            for m in range(1, 51):
                n = s + d * m
                c = comb(n, d)
                assert c >= n > m
                checked_q1 += 1

            # Constants for the degree-two quotient P.
            n = s + 2 * d
            c = comb(n, d)
            a = comb(n, 2 * d)
            b = comb(n - d, d)
            k = comb(2 * d, d)

            # Exact identities and strict signs in the proof.
            assert a * k == c * b
            assert a <= c
            assert b >= d + 1 >= 3
            assert c > k
            assert a - c * b + c - 1 < 0
            assert a * (c - 1) - b * c + 1 > 0
            checked_m2 += 1

    print(
        "single-orbit inequality: "
        f"{checked_q1} parameter checks passed"
    )
    print(
        "degree-two quotient inequalities: "
        f"{checked_m2} parameter checks passed"
    )


def main():
    quotient_coefficient_identity_check()
    universal_inequality_checks()
    print("All exact checks passed (finite computation only; see proof note).")


if __name__ == "__main__":
    main()
