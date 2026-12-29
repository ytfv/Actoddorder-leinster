"""Exact degree-20 exclusions for five six-root multiplicity profiles.

The script imposes only Hasse-derivative conditions of orders 15--18 and the
order-19 centroid condition. It checks every canonical witness assignment
and computes Gröbner bases over QQ.
"""
from __future__ import annotations

from itertools import permutations, product

import sympy as sp

X, Y, Z = sp.symbols("x y z")
PROFILES = (
    (15, 1, 1, 1, 1, 1),
    (14, 2, 1, 1, 1, 1),
    (13, 3, 1, 1, 1, 1),
    (13, 2, 2, 1, 1, 1),
    (12, 4, 1, 1, 1, 1),
)


def elementary_symmetric(values: list[sp.Expr], order: int) -> sp.Expr:
    """Return the elementary symmetric polynomial e_order(values)."""
    e = [sp.Integer(1)] + [sp.Integer(0)] * order
    for value in values:
        for k in range(order, 0, -1):
            e[k] = sp.expand(e[k] + value * e[k - 1])
    return sp.expand(e[order])


def ordered_multiplicity_tuples(
    profile: tuple[int, int, int, int, int, int],
) -> list[tuple[int, ...]]:
    """Order centroid root, normalized root, then sort the four free roots."""
    return sorted(
        {
            tuple(q)
            for q in permutations(profile)
            if q[2] <= q[3] <= q[4] <= q[5]
        }
    )


def canonical_witness_assignments() -> list[tuple[int, int, int, int]]:
    """Represent all 6^4 witness choices under affine root normalization.

    The entries are the witnesses for derivative orders 18, 17, 16, 15.
    Root 0 is the centroid (translated to zero). If the first non-centroid
    witness in that order list exists, relabel it as root 1 and scale it to
    one. Earlier witnesses must then be 0 and later witnesses are arbitrary.
    If all four witnesses are the centroid, root 1 may be any other root.
    """
    assignments = [
        (1, j17, j16, j15)
        for j17, j16, j15 in product(range(6), repeat=3)
    ]
    assignments.extend(
        (0, 1, j16, j15)
        for j16, j15 in product(range(6), repeat=2)
    )
    assignments.extend((0, 0, 1, j15) for j15 in range(6))
    assignments.extend([(0, 0, 0, 1), (0, 0, 0, 0)])
    if len(assignments) != 260 or len(set(assignments)) != 260:
        raise AssertionError("canonical witness enumeration is not 260 unique cases")
    return assignments


def root_difference_equations(
    multiplicities: tuple[int, int, int, int, int, int],
) -> dict[tuple[int, int], sp.Poly]:
    """Return e_s(Delta_j) for roots j=0,...,5 and s=2,3,4,5.

    The roots are (0, 1, x, y, z, w). The weighted-centroid condition
    determines w, so the equations live in QQ[x,y,z].
    """
    _, m1, m2, m3, m4, m5 = multiplicities
    w = sp.expand(
        -sp.Rational(m1, m5)
        - sp.Rational(m2, m5) * X
        - sp.Rational(m3, m5) * Y
        - sp.Rational(m4, m5) * Z
    )
    roots = [sp.Integer(0), sp.Integer(1), X, Y, Z, w]

    equations: dict[tuple[int, int], sp.Poly] = {}
    for j in range(6):
        differences: list[sp.Expr] = []
        for ell in range(6):
            if ell != j:
                differences.extend(
                    [sp.expand(roots[j] - roots[ell])] * multiplicities[ell]
                )
        for order in (2, 3, 4, 5):
            equations[j, order] = sp.Poly(
                elementary_symmetric(differences, order),
                X,
                Y,
                Z,
                domain=sp.QQ,
            )
    return equations


def run_audit() -> dict[str, object]:
    assignments = canonical_witness_assignments()
    profile_summaries: list[dict[str, object]] = []
    total_checked = 0
    total_skipped = 0
    failures: list[
        tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]
    ] = []

    expected_tuple_counts = {
        (15, 1, 1, 1, 1, 1): 3,
        (14, 2, 1, 1, 1, 1): 7,
        (13, 3, 1, 1, 1, 1): 7,
        (13, 2, 2, 1, 1, 1): 8,
        (12, 4, 1, 1, 1, 1): 7,
    }

    for profile in PROFILES:
        tuples = ordered_multiplicity_tuples(profile)
        if len(tuples) != expected_tuple_counts[profile]:
            raise AssertionError(
                f"unexpected ordered multiplicity cases for {profile}: {tuples}"
            )

        checked_by_tuple: list[int] = []
        skipped_for_profile = 0

        for multiplicities in tuples:
            equations = root_difference_equations(multiplicities)
            checked = 0

            for witnesses in assignments:
                j18, j17, j16, j15 = witnesses

                # If m_j15=15 then H^[15]f(alpha_j15) is the product of all
                # five nonzero root differences, so it cannot be a witness.
                if multiplicities[j15] == 15:
                    skipped_for_profile += 1
                    continue

                generators = [
                    equations[j18, 2],
                    equations[j17, 3],
                    equations[j16, 4],
                    equations[j15, 5],
                ]
                basis = sp.groebner(
                    [poly.as_expr() for poly in generators],
                    X,
                    Y,
                    Z,
                    order="grevlex",
                    domain=sp.QQ,
                )
                checked += 1
                if not any(poly.as_expr() == 1 for poly in basis.polys):
                    failures.append((profile, multiplicities, witnesses))

            checked_by_tuple.append(checked)

        if profile == (15, 1, 1, 1, 1, 1):
            expected_counts = [217, 216, 216]
            expected_skipped = 131
            expected_ideals = 649
        elif profile == (14, 2, 1, 1, 1, 1):
            expected_counts = [260] * 7
            expected_skipped = 0
            expected_ideals = 1820
        elif profile == (13, 3, 1, 1, 1, 1):
            expected_counts = [260] * 7
            expected_skipped = 0
            expected_ideals = 1820
        elif profile == (13, 2, 2, 1, 1, 1):
            expected_counts = [260] * 8
            expected_skipped = 0
            expected_ideals = 2080
        else:
            expected_counts = [260] * 7
            expected_skipped = 0
            expected_ideals = 1820

        if checked_by_tuple != expected_counts:
            raise AssertionError(
                f"unexpected checked counts for {profile}: {checked_by_tuple}"
            )
        if skipped_for_profile != expected_skipped:
            raise AssertionError(
                f"unexpected degenerate count for {profile}: {skipped_for_profile}"
            )
        if sum(checked_by_tuple) != expected_ideals:
            raise AssertionError(f"unexpected ideal total for {profile}")

        total_checked += sum(checked_by_tuple)
        total_skipped += skipped_for_profile
        profile_summaries.append(
            {
                "profile": profile,
                "ordered_multiplicity_tuples": len(tuples),
                "checked_by_tuple": checked_by_tuple,
                "checked_unit_ideals_over_QQ": sum(checked_by_tuple),
                "degenerate_order_15_witnesses_skipped": skipped_for_profile,
            }
        )

    if total_checked != 8189:
        raise AssertionError(f"expected 8189 exact ideals, got {total_checked}")
    if total_skipped != 131:
        raise AssertionError(f"expected 131 degenerate witnesses, got {total_skipped}")
    if failures:
        raise AssertionError(f"non-unit ideals remain: {failures[:5]}")

    return {
        "profiles": profile_summaries,
        "canonical_witness_assignments_per_tuple": len(assignments),
        "checked_unit_ideals_over_QQ": total_checked,
        "non_unit_ideals": len(failures),
        "degenerate_order_15_witnesses_skipped": total_skipped,
    }


def main() -> None:
    result = run_audit()
    for key, value in result.items():
        print(f"{key}: {value}")
    print("PASS: all five listed six-root degree-20 profiles are excluded")


if __name__ == "__main__":
    main()
