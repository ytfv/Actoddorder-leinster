#!/usr/bin/env python3
"""Exact mod-5 exclusion of the degree-20 six-root profile (1,1,1,5,6,6).

This is a conditional, reproducible computer-assisted result, not a proof of
the degree-20 case or of the unrestricted Casas-Alvero conjecture.

The centroid root is fixed at 0. A non-centroid root of minimum 5-adic
valuation is scaled to 1. Its multiplicity is 1, 5, or 6, giving three
charts. In every chart a different simple root is eliminated by the
weighted-centroid equation, so the elimination is integral at 5.

For each chart, all labelled assignments of the Hasse witnesses of orders
18, 17, 16, 15 are checked, modulo only the symmetry swapping the two free
roots of multiplicity 6 when that symmetry is present.
"""
from __future__ import annotations

from itertools import permutations, product

import sympy as sp

PRIME = 5
EXPECTED_SYMPY = "1.14.0"
DEGREE = 20
ORDERS = (18, 17, 16, 15)
SYMMETRIC_ROOTS = ((3, 4), (3, 4), ())
EXPECTED_ORBIT_COUNTS = (776, 776, 1296)
RAW_ASSIGNMENTS = tuple(product(range(6), repeat=4))

# Root labels are (C, M, R1, R2, R3, E):
# C is the simple centroid root at 0; M is the minimum-valuation root at 1;
# E is a different simple root eliminated by the centroid equation.
MULTIPLICITY_CHARTS = (
    (1, 1, 5, 6, 6, 1),  # M is simple
    (1, 5, 1, 6, 6, 1),  # M has multiplicity 5
    (1, 6, 1, 5, 6, 1),  # M has multiplicity 6
)

X, Y, Z, T = sp.symbols("x y z t")


def symmetry_actions(stabilizer_roots: tuple[int, ...]) -> tuple[dict[int, int], ...]:
    """Permutations of equal-multiplicity free roots, fixing C, M and E."""
    actions = []
    for permuted in permutations(stabilizer_roots):
        action = {i: i for i in range(6)}
        action.update(dict(zip(stabilizer_roots, permuted)))
        actions.append(action)
    return tuple(actions)


def canonical_assignments(
    stabilizer_roots: tuple[int, ...],
) -> tuple[tuple[int, ...], ...]:
    """One labelled witness tuple per orbit of the permitted root symmetry."""
    actions = symmetry_actions(stabilizer_roots)
    representatives = {
        min(tuple(action[label] for label in assignment) for action in actions)
        for assignment in RAW_ASSIGNMENTS
    }
    return tuple(sorted(representatives))


def root_coordinates(
    multiplicities: tuple[int, ...],
) -> tuple[sp.Expr, ...]:
    """Coordinates (0,1,x,y,z,w), solving the centroid equation for w.

    The eliminated root E always has multiplicity one, so
        w = -(m_M + m_R1*x + m_R2*y + m_R3*z)
    has integral coefficients. No division by 5 occurs.
    """
    if len(multiplicities) != 6 or multiplicities[0] != 1:
        raise ValueError("expected six roots with simple centroid label C")
    if multiplicities[5] != 1:
        raise ValueError("the eliminated root E must be simple")
    if sum(multiplicities) != DEGREE:
        raise ValueError("multiplicities must sum to 20")
    if max(multiplicities) > 6:
        raise ValueError("this profile has maximum multiplicity six")

    w = -(
        multiplicities[1]
        + multiplicities[2] * X
        + multiplicities[3] * Y
        + multiplicities[4] * Z
    )
    return (sp.Integer(0), sp.Integer(1), X, Y, Z, sp.expand(w))


def root_difference_equations(
    multiplicities: tuple[int, ...],
) -> tuple[tuple[sp.Expr, ...], dict[tuple[int, int], sp.Expr]]:
    """Return E[j,s]=e_s(Delta_j) over F_5 for s=2,3,4,5.

    For a root alpha_j, Delta_j contains m_l copies of alpha_j-alpha_l
    for each l != j. The Hasse coefficient identity gives
        f^[k](alpha_j) = e_(20-k)(Delta_j).
    """
    roots = root_coordinates(multiplicities)
    equations: dict[tuple[int, int], sp.Expr] = {}

    for j in range(6):
        elementary = [sp.Integer(1)] + [sp.Integer(0)] * 5
        for ell in range(6):
            if ell == j:
                continue
            difference = sp.expand(roots[j] - roots[ell])
            for _ in range(multiplicities[ell]):
                for order in range(5, 0, -1):
                    elementary[order] = sp.expand(
                        elementary[order] + difference * elementary[order - 1]
                    )

        for order in range(2, 6):
            equations[j, order] = sp.Poly(
                elementary[order], X, Y, Z, modulus=PRIME
            ).as_expr()

    return roots, equations


def verify_centroid_hasse_identity(
    multiplicities: tuple[int, ...],
    roots: tuple[sp.Expr, ...],
    equations: dict[tuple[int, int], sp.Expr],
) -> None:
    """Independently expand f(T) at C=0 and check all four Hasse coefficients."""
    shifted = T ** multiplicities[0]
    for ell in range(1, 6):
        shifted *= (T - roots[ell]) ** multiplicities[ell]

    polynomial = sp.Poly(shifted, T, X, Y, Z, modulus=PRIME)
    for order in ORDERS:
        actual = sum(
            coefficient * X ** exponents[1] * Y ** exponents[2] * Z ** exponents[3]
            for exponents, coefficient in polynomial.terms()
            if exponents[0] == order
        )
        expected = equations[0, DEGREE - order]
        difference = sp.Poly(
            actual - expected, X, Y, Z, modulus=PRIME
        )
        if not difference.is_zero:
            raise AssertionError(
                f"direct Hasse expansion failed at order {order}: {difference}"
            )


def is_unit_ideal(generators: list[sp.Expr], method: str) -> bool:
    """Check that the exact ideal in F_5[x,y,z] contains a nonzero constant."""
    basis = sp.groebner(
        generators,
        X,
        Y,
        Z,
        order="grevlex",
        modulus=PRIME,
        method=method,
    )
    return any(poly.total_degree() == 0 and not poly.is_zero for poly in basis.polys)


def check_chart(
    index: int,
    method: str,
) -> dict[str, int]:
    multiplicities = MULTIPLICITY_CHARTS[index]
    stabilizer = SYMMETRIC_ROOTS[index]
    roots, equations = root_difference_equations(multiplicities)
    verify_centroid_hasse_identity(multiplicities, roots, equations)

    representatives = canonical_assignments(stabilizer)
    if len(representatives) != EXPECTED_ORBIT_COUNTS[index]:
        raise AssertionError(
            f"chart {index}: expected {EXPECTED_ORBIT_COUNTS[index]} orbits, "
            f"found {len(representatives)}"
        )

    for witness_tuple in representatives:
        generators = [
            equations[witness_tuple[position], DEGREE - order]
            for position, order in enumerate(ORDERS)
        ]
        if not is_unit_ideal(generators, method):
            raise AssertionError(
                f"surviving system in chart {index}, method {method}, "
                f"witness labels {witness_tuple}"
            )

    return {
        "raw_assignments": len(RAW_ASSIGNMENTS),
        "orbit_representatives": len(representatives),
        "unit_ideals": len(representatives),
    }


def run() -> None:
    if sp.__version__ != EXPECTED_SYMPY:
        raise RuntimeError(
            f"expected SymPy {EXPECTED_SYMPY}, found {sp.__version__}; "
            "do not silently change the arithmetic environment"
        )

    for method in ("buchberger", "f5b"):
        total = 0
        print(f"SymPy {sp.__version__}; prime F_{PRIME}; method {method}")
        for index, multiplicities in enumerate(MULTIPLICITY_CHARTS):
            result = check_chart(index, method)
            total += result["unit_ideals"]
            print(
                f"  chart {index} {multiplicities}: "
                f"{result['raw_assignments']} labelled assignments, "
                f"{result['orbit_representatives']} orbit representatives, "
                f"{result['unit_ideals']} unit ideals"
            )
        if total != sum(EXPECTED_ORBIT_COUNTS):
            raise AssertionError(f"expected 2848 unit ideals, found {total}")
        print(f"PASS: {total} unit ideals; zero survivors ({method})")


if __name__ == "__main__":
    run()
