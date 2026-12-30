"""Unconditional exact exclusion of five distinct roots in degree 20.

A degree-20 polynomial with five distinct roots has every root multiplicity
at most 16. Thus Hasse derivative orders 16,17,18 apply at every root.
The order-19 Hasse derivative gives the weighted centroid, which must itself
be a root for a Casas-Alvero polynomial.

After translating the centroid to 0 and scaling a second root to 1, the
remaining roots are x,y,z, with z eliminated by the centroid equation.
This script checks all 84 five-part multiplicity profiles, 885 ordered
multiplicity tuples, and 32 canonical witness assignments per tuple.
Every ideal in Q[x,y] has exact Groebner basis {1}.
"""
from __future__ import annotations

from itertools import permutations, product

import sympy as sp

X, Y = sp.symbols("x y")


def multiplicity_partitions(total: int = 20, max_part: int = 16):
    """Nondecreasing integer partitions of total with each part <= max_part."""
    def rec(remaining: int, least: int):
        if remaining == 0:
            yield ()
            return
        for part in range(least, min(max_part, remaining) + 1):
            for tail in rec(remaining - part, part):
                yield (part,) + tail
    yield from rec(total, 1)


def elementary_symmetric(values: list[sp.Expr], order: int) -> sp.Expr:
    e = [sp.Integer(1)] + [sp.Integer(0)] * order
    for value in values:
        for k in range(order, 0, -1):
            e[k] = sp.expand(e[k] + value * e[k - 1])
    return sp.expand(e[order])


def five_root_profiles() -> list[tuple[int, ...]]:
    return [p for p in multiplicity_partitions() if len(p) == 5]


def ordered_five_root_cases() -> list[tuple[int, int, int, int, int]]:
    """Order centroid and normalized-root multiplicities; sort the other three."""
    return sorted({
        tuple(q)
        for profile in five_root_profiles()
        for q in permutations(profile)
        if q[2] <= q[3] <= q[4]
    })


def root_difference_equations(
    multiplicities: tuple[int, int, int, int, int],
) -> dict[tuple[int, int], sp.Poly]:
    """E[j,s] = e_s(Delta_j), s=2,3,4, after centroid normalization."""
    _, m2, m3, m4, m5 = multiplicities
    z = sp.expand(
        -sp.Rational(m2, m5)
        - sp.Rational(m3, m5) * X
        - sp.Rational(m4, m5) * Y
    )
    roots = [sp.Integer(0), sp.Integer(1), X, Y, z]
    equations = {}
    for j in range(5):
        differences = []
        for ell in range(5):
            if ell != j:
                differences.extend(
                    [sp.expand(roots[j] - roots[ell])] * multiplicities[ell]
                )
        for order in (2, 3, 4):
            equations[j, order] = sp.Poly(
                elementary_symmetric(differences, order),
                X,
                Y,
                domain=sp.QQ,
            )
    return equations


def canonical_witness_assignments() -> list[tuple[int, int, int]]:
    """All witness choices modulo relabelling the first non-centroid witness to 1."""
    assignments = [(1, j17, j16) for j17, j16 in product(range(5), repeat=2)]
    assignments += [(0, 1, j16) for j16 in range(5)]
    assignments += [(0, 0, 1), (0, 0, 0)]
    return assignments


def witness_assignment_is_excluded(equations, witness_indices) -> bool:
    j18, j17, j16 = witness_indices
    generators = [equations[j18, 2], equations[j17, 3], equations[j16, 4]]
    if any(poly.is_zero for poly in generators):
        return False
    basis = sp.groebner(
        [poly.as_expr() for poly in generators],
        X,
        Y,
        domain=sp.QQ,
    )
    return any(poly.as_expr() == 1 for poly in basis.polys)


def audit_case(multiplicities):
    equations = root_difference_equations(multiplicities)
    failures = []
    for witnesses in canonical_witness_assignments():
        if not witness_assignment_is_excluded(equations, witnesses):
            failures.append(witnesses)
    return failures


def run_audit():
    profiles = five_root_profiles()
    cases = ordered_five_root_cases()
    if len(profiles) != 84:
        raise AssertionError(f"expected 84 profiles, got {len(profiles)}")
    if len(cases) != 885:
        raise AssertionError(f"expected 885 ordered cases, got {len(cases)}")
    if len(canonical_witness_assignments()) != 32:
        raise AssertionError("expected 32 canonical witness assignments")

    failures = []
    for multiplicities in cases:
        bad = audit_case(multiplicities)
        if bad:
            failures.append((multiplicities, bad))
    if failures:
        raise AssertionError(f"non-unit witness ideals remain: {failures[:5]}")

    return {
        "multiplicity_profiles": len(profiles),
        "ordered_multiplicity_cases": len(cases),
        "canonical_witness_assignments_per_case": 32,
        "unit_ideals": len(cases) * 32,
        "nonunit_or_degenerate_ideals": 0,
    }


if __name__ == "__main__":
    for key, value in run_audit().items():
        print(f"{key}: {value}")
    print("PASS: no degree-20 CA polynomial has exactly five distinct roots")
