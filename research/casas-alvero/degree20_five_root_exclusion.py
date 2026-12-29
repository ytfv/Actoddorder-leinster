"""Unconditional exact exclusion of five distinct roots in degree 20.

For each ordered multiplicity tuple, the centroid root is 0 and a second
root is normalized to 1. The remaining roots are x,y,z, with z eliminated
by the centroid equation. Five positive multiplicities summing to 20 imply
that every multiplicity is at most 16, so Hasse derivative orders 16,17,18
apply at every root without an external multiplicity bound.

This script checks all 84 five-part multiplicity profiles, all 885 ordered
tuples after quotienting permutations of the three free roots, and all 32 canonical witness assignments per tuple. The normalization
chooses the first non-centroid witness among orders 18,17,16 as the root
scaled to 1; the all-centroid assignment is included separately. Every
ideal in Q[x,y] has Groebner basis {1}. The exclusion is exact and
unconditional for the five-root case, but it is not a degree-20 or
unrestricted Casas-Alvero proof.
"""
from __future__ import annotations

from itertools import permutations, product

import sympy as sp

from degree20_multiplicity_profiles import multiplicity_partitions

X, Y = sp.symbols("x y")


def elementary_symmetric(values: list[sp.Expr], order: int) -> sp.Expr:
    """Compute e_order by the descending elementary-symmetric recurrence."""
    e = [sp.Integer(1)] + [sp.Integer(0)] * order
    for value in values:
        for k in range(order, 0, -1):
            e[k] = sp.expand(e[k] + value * e[k - 1])
    return sp.expand(e[order])


def five_root_profiles() -> list[tuple[int, ...]]:
    return [p for p in multiplicity_partitions(max_part=16) if len(p) == 5]


def ordered_five_root_cases() -> list[tuple[int, int, int, int, int]]:
    """All ordered multiplicities (centroid, normalized, x, y, z).

    The final three roots are interchangeable, so sort their multiplicities.
    The first two positions remain ordered: centroid root, then normalized
    root. Every assignment is represented after this S_3 quotient.
    """
    cases = {
        tuple(q)
        for profile in five_root_profiles()
        for q in permutations(profile)
        if q[2] <= q[3] <= q[4]
    }
    return sorted(cases)


def root_difference_equations(
    multiplicities: tuple[int, int, int, int, int],
) -> dict[tuple[int, int], sp.Poly]:
    """Return E[j,s] = e_s(Delta_j) for s=2,3,4 in Q[x,y].

    The centroid root is 0 and the normalized root is 1. The weighted
    centroid relation determines z = -(m_2 + m_3*x + m_4*y)/m_5.
    """
    _, m2, m3, m4, m5 = multiplicities
    z = sp.expand(
        -sp.Rational(m2, m5)
        - sp.Rational(m3, m5) * X
        - sp.Rational(m4, m5) * Y
    )
    roots = [sp.Integer(0), sp.Integer(1), X, Y, z]

    equations: dict[tuple[int, int], sp.Poly] = {}
    for j in range(5):
        differences: list[sp.Expr] = []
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


def witness_assignment_is_excluded(
    equations: dict[tuple[int, int], sp.Poly],
    witness_indices: tuple[int, int, int],
) -> bool:
    """Check the exact ideal for derivative orders 18,17,16 is the unit ideal."""
    j18, j17, j16 = witness_indices
    generators = [
        equations[j18, 2],
        equations[j17, 3],
        equations[j16, 4],
    ]
    if any(poly.is_zero for poly in generators):
        return False

    basis = sp.groebner(
        [poly.as_expr() for poly in generators],
        X,
        Y,
        domain=sp.QQ,
    )
    return any(poly.as_expr() == 1 for poly in basis.polys)



def canonical_witness_assignments() -> list[tuple[int, int, int]]:
    """Represent all 5^3 witness assignments after root normalization.

    If any witness is non-centroid, relabel the witness for the first
    derivative order (18, then 17, then 16) that uses a non-centroid root
    as root 1, and scale it to 1. Earlier witness indices are 0; later
    indices remain arbitrary. If all three use the centroid, choose any
    non-centroid root as the normalized root. This gives 25+5+1+1=32
    representatives, while ordered_five_root_cases ranges over all
    multiplicity assignments to the normalized root.
    """
    assignments = [(1, j17, j16) for j17, j16 in product(range(5), repeat=2)]
    assignments += [(0, 1, j16) for j16 in range(5)]
    assignments += [(0, 0, 1), (0, 0, 0)]
    return assignments

def audit_case(
    multiplicities: tuple[int, int, int, int, int],
) -> tuple[int, list[tuple[int, int, int]]]:
    equations = root_difference_equations(multiplicities)
    failures = []
    checked = 0
    for witnesses in canonical_witness_assignments():
        checked += 1
        if not witness_assignment_is_excluded(equations, witnesses):
            failures.append(witnesses)
    return checked, failures


def run_audit() -> dict[str, int]:
    profiles = five_root_profiles()
    cases = ordered_five_root_cases()
    if len(profiles) != 84:
        raise AssertionError(f"expected 84 five-root profiles, got {len(profiles)}")
    if len(cases) != 885:
        raise AssertionError(f"expected 885 ordered cases, got {len(cases)}")

    checked_assignments = 0
    failed_cases = []
    for multiplicities in cases:
        checked, failures = audit_case(multiplicities)
        checked_assignments += checked
        if failures:
            failed_cases.append((multiplicities, failures))

    if checked_assignments != 28_320:
        raise AssertionError(f"unexpected canonical assignment count: {checked_assignments}")
    if failed_cases:
        raise AssertionError(f"non-unit witness ideals remain: {failed_cases[:5]}")

    return {
        "unordered_multiplicity_profiles": len(profiles),
        "ordered_multiplicity_cases": len(cases),
        "witness_assignments": checked_assignments,
        "unit_ideals": checked_assignments,
        "nonunit_or_degenerate_ideals": 0,
    }


def main() -> None:
    result = run_audit()
    for key, value in result.items():
        print(f"{key}: {value}")
    print("PASS: no five-distinct-root degree-20 CA candidate (unconditional)")


if __name__ == "__main__":
    main()
