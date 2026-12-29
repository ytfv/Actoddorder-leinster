#!/usr/bin/env python3
"""Independent moment/Newton audit of the degree-20 (10,2,2,2,2,2) case.

The existing checker builds e_2,...,e_5 by repeated-factor elementary
symmetric recurrences and runs SymPy's default Groebner strategy.  This
checker instead builds the same equations from weighted power moments and
Newton identities, compares all 6 x 4 root/order equations in each chart,
and reruns the 673 unit-ideal checks with SymPy's F5B strategy.

This is an independent algebraic construction and algorithmic replay, not
an independent computer algebra system and not a Lean proof of valuation
transfer.  The mathematical scope remains the single multiplicity profile.
"""
from __future__ import annotations

from itertools import permutations, product

import sympy as sp

from degree20_six_root_10_2_profile import equations as recurrence_equations

P = 19
X, Y, Z = sp.symbols("x y z")
VARIABLES = (X, Y, Z)
RAW_WITNESSES = tuple(product(range(6), repeat=4))

# The unique multiplicity-10 root is respectively the centroid, the
# valuation-normalised root, or one of the remaining roots.  The listed
# stabilisers fix roots 0 and 1 and permute only equal-multiplicity roots.
CHARTS = (
    ((10, 2, 2, 2, 2, 2), (2, 3, 4, 5), 151),
    ((2, 10, 2, 2, 2, 2), (2, 3, 4, 5), 151),
    ((2, 2, 10, 2, 2, 2), (3, 4, 5), 371),
)


def zero() -> sp.Poly:
    return sp.Poly(0, *VARIABLES, modulus=P)


def one() -> sp.Poly:
    return sp.Poly(1, *VARIABLES, modulus=P)


def roots_from_centroid(multiplicities: tuple[int, ...]) -> list[sp.Poly]:
    """Construct (0,1,x,y,z,w) by solving the weighted centroid equation."""
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("expected six positive multiplicities summing to 20")
    if any(not 0 < m <= 10 for m in multiplicities):
        raise ValueError("this audit is only for (10,2,2,2,2,2)")
    m0, m1, m2, m3, m4, m5 = multiplicities
    if m5 % P == 0:
        raise ValueError("the eliminated multiplicity must be invertible mod 19")

    x = sp.Poly(X, *VARIABLES, modulus=P)
    y = sp.Poly(Y, *VARIABLES, modulus=P)
    z = sp.Poly(Z, *VARIABLES, modulus=P)
    numerator = (
        sp.Poly(m1, *VARIABLES, modulus=P)
        + x.mul_ground(m2)
        + y.mul_ground(m3)
        + z.mul_ground(m4)
    )
    w = -numerator.mul_ground(pow(m5, -1, P))
    return [zero(), one(), x, y, z, w]


def moment_newton_equations(
    multiplicities: tuple[int, ...],
) -> dict[tuple[int, int], sp.Poly]:
    """Return e_s(Delta_j) from weighted moments, independently of products.

    For t = alpha_j, the power sums of Delta_j are
        p_r(t) = sum_{s=0}^r (-1)^s binom(r,s) t^(r-s) mu_s,
    where mu_s = sum_l m_l alpha_l^s.
    Newton's identities then recover the elementary symmetric functions.
    """
    roots = roots_from_centroid(multiplicities)
    mus: list[sp.Poly] = [
        sp.Poly(sum(multiplicities), *VARIABLES, modulus=P)
    ]
    for r in range(1, 6):
        moment = zero()
        for multiplicity, root in zip(multiplicities, roots):
            moment += (root ** r).mul_ground(multiplicity)
        mus.append(moment)

    result: dict[tuple[int, int], sp.Poly] = {}
    for witness, t in enumerate(roots):
        power_sums: list[sp.Poly] = [zero()]
        for r in range(1, 6):
            power_sum = zero()
            for s in range(r + 1):
                exponent = r - s
                t_power = one() if exponent == 0 else t ** exponent
                coefficient = (-1) ** s * int(sp.binomial(r, s))
                term = (t_power * mus[s]).mul_ground(coefficient)
                power_sum += term
            power_sums.append(power_sum)

        elementary: list[sp.Poly] = [one()]
        for degree in range(1, 6):
            numerator = zero()
            for r in range(1, degree + 1):
                sign = (-1) ** (r - 1)
                term = elementary[degree - r] * power_sums[r]
                numerator += term.mul_ground(sign)
            elementary.append(numerator.mul_ground(pow(degree, -1, P)))

        for degree in range(2, 6):
            result[witness, degree] = elementary[degree]

    return result


def witness_orbit_representatives(
    stabiliser_roots: tuple[int, ...],
) -> list[tuple[int, int, int, int]]:
    """Enumerate witness orbits independently of the production helper."""
    actions: list[dict[int, int]] = []
    for image_tuple in permutations(stabiliser_roots):
        action = {index: index for index in range(6)}
        action.update(dict(zip(stabiliser_roots, image_tuple)))
        actions.append(action)

    representatives = set()
    for raw in RAW_WITNESSES:
        orbit = [
            tuple(action[label] for label in raw)
            for action in actions
        ]
        representatives.add(min(orbit))
    return sorted(representatives)


def verify_equation_builders() -> int:
    """Compare all root/order equations against the original recurrence code."""
    checked = 0
    for multiplicities, _stabiliser, _expected in CHARTS:
        independently_built = moment_newton_equations(multiplicities)
        _roots, recurrence = recurrence_equations(multiplicities)
        for witness in range(6):
            for degree in range(2, 6):
                reference = sp.Poly(
                    recurrence[witness, degree],
                    *VARIABLES,
                    modulus=P,
                )
                candidate = independently_built[witness, degree]
                if candidate != reference:
                    raise AssertionError(
                        "moment/Newton equation mismatch: "
                        f"multiplicities={multiplicities}, witness={witness}, "
                        f"elementary_degree={degree}\n"
                        f"moment={candidate.as_expr()}\n"
                        f"recurrence={reference.as_expr()}"
                    )
                checked += 1
    return checked


def is_unit_ideal(generators: list[sp.Poly]) -> bool:
    """Test whether the ideal is the unit ideal using SymPy's F5B engine."""
    basis = sp.groebner(
        [generator.as_expr() for generator in generators],
        *VARIABLES,
        order="grevlex",
        modulus=P,
        method="f5b",
    )
    return any(
        polynomial.total_degree() == 0 and not polynomial.is_zero
        for polynomial in basis.polys
    )


def audit_all_unit_ideals() -> tuple[int, list[dict[str, int]]]:
    """Recompute all 673 representative systems using moment equations + F5B."""
    total = 0
    summaries: list[dict[str, int]] = []
    degrees = (2, 3, 4, 5)

    for multiplicities, stabiliser, expected in CHARTS:
        representatives = witness_orbit_representatives(stabiliser)
        if len(representatives) != expected:
            raise AssertionError(
                f"orbit count mismatch for {multiplicities}: "
                f"{len(representatives)} != {expected}"
            )

        equations = moment_newton_equations(multiplicities)
        checked = 0
        survivors: list[tuple[int, int, int, int]] = []
        for assignment in representatives:
            generators = [
                equations[witness, degree]
                for witness, degree in zip(assignment, degrees)
            ]
            if not is_unit_ideal(generators):
                survivors.append(assignment)
            checked += 1

        if survivors:
            raise AssertionError(
                f"non-unit F5B ideal(s) for {multiplicities}: {survivors[:10]}"
            )
        summaries.append({"orbit_representatives": len(representatives),
                          "F5B_unit_ideals": checked})
        total += checked

    if total != 673:
        raise AssertionError(f"expected 673 unit ideals, obtained {total}")
    return total, summaries


def main() -> None:
    equation_count = verify_equation_builders()
    total, summaries = audit_all_unit_ideals()
    print(f"PASS: moment/Newton construction matches {equation_count} "
          "root/order equations.")
    for multiplicities, summary in zip((chart[0] for chart in CHARTS), summaries):
        print(
            f"PASS: profile {multiplicities}: "
            f"{summary['F5B_unit_ideals']} / "
            f"{summary['orbit_representatives']} F5B unit ideals."
        )
    print(
        f"PASS: all {total} exact finite-field systems have unit ideal "
        "over F_19 (independent moment/Newton builder + F5B strategy)."
    )


if __name__ == "__main__":
    main()
