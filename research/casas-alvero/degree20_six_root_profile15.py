#!/usr/bin/env python3
"""Exact modular attack on the degree-20 six-root multiplicity profile 15+1^5.

The four active Hasse orders 18, 17, 16, 15 are encoded by root-difference
elementary symmetric polynomials.  A valuation-minimal nonzero root is
normalized to 1, so every other root is integral at the chosen prime.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any

import sympy as sp

X, Y, Z = sp.symbols("x y z")
VARIABLES = (X, Y, Z)
ORDERS = (18, 17, 16, 15)
SYMMETRIC_ORDERS = tuple(20 - k for k in ORDERS)
PRIMES = (101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151,
          157, 163, 167, 173, 179, 181, 191, 193, 197, 199)

# Each tuple is (multiplicity of centroid 0, multiplicity of normalized 1,
# sorted multiplicities attached to the remaining four roots).
CHARTED_PROFILES = (
    (1, 1, 1, 1, 1, 15),
    (1, 15, 1, 1, 1, 1),
    (15, 1, 1, 1, 1, 1),
)


def canonical_witness_assignments(
    multiplicities: tuple[int, int, int, int, int, int],
) -> list[tuple[int, int, int, int]]:
    """Represent all 6^4 witness assignments modulo permutations of roots 2..5.

    The four entries assign the witnesses for Hasse orders 18,17,16,15.
    Roots 0 and 1 are distinguished (centroid and valuation-minimal root).
    The other four roots are unlabeled, so their (multiplicity, witness-mask)
    pairs are sorted.  This quotient is exact even when multiplicities repeat.
    """
    representatives: dict[tuple[Any, ...], tuple[int, int, int, int]] = {}
    for assignment in itertools.product(range(6), repeat=4):
        masks = [0] * 6
        for bit, root_index in enumerate(assignment):
            masks[root_index] |= 1 << bit
        tail = tuple(sorted(
            (multiplicities[j], masks[j]) for j in range(2, 6)
        ))
        key = (masks[0], masks[1], tail)
        if key not in representatives:
            canonical_masks = [masks[0], masks[1]]
            canonical_masks.extend(mask for _, mask in tail)
            canonical_assignment = tuple(
                next(j for j, mask in enumerate(canonical_masks)
                     if (mask >> bit) & 1)
                for bit in range(4)
            )
            representatives[key] = canonical_assignment  # type: ignore[assignment]
    return sorted(representatives.values())


def valid_witness_assignments(
    multiplicities: tuple[int, int, int, int, int, int],
) -> list[tuple[int, int, int, int]]:
    """Discard the impossible order-15 witness at a root of multiplicity 15."""
    return [
        assignment
        for assignment in canonical_witness_assignments(multiplicities)
        if multiplicities[assignment[3]] != 15
    ]


def root_difference_equations(
    multiplicities: tuple[int, int, int, int, int, int],
) -> dict[tuple[int, int], sp.Poly]:
    """Return E[j,s] = e_s({r_j-r_l repeated m_l times}), s=2,3,4,5.

    We set r_0=0 and r_1=1.  The weighted-centroid equation determines
    r_5=-(m_1+m_2*x+m_3*y+m_4*z)/m_5.  The returned polynomials have exact
    rational coefficients and are in Q[x,y,z].
    """
    m0, m1, m2, m3, m4, m5 = multiplicities
    roots = (
        sp.Poly(0, *VARIABLES, domain=sp.QQ),
        sp.Poly(1, *VARIABLES, domain=sp.QQ),
        sp.Poly(X, *VARIABLES, domain=sp.QQ),
        sp.Poly(Y, *VARIABLES, domain=sp.QQ),
        sp.Poly(Z, *VARIABLES, domain=sp.QQ),
        sp.Poly(-(m1 + m2 * X + m3 * Y + m4 * Z) / m5,
                *VARIABLES, domain=sp.QQ),
    )

    equations: dict[tuple[int, int], sp.Poly] = {}
    for j in range(6):
        # e[0]=1 and e[s]=0 initially.  Multiplying by (1+d*t)^m
        # updates the elementary symmetric functions by
        # e_new[s] = sum_q binom(m,q) d^q e_old[s-q].
        e = [sp.Poly(1, *VARIABLES, domain=sp.QQ)]
        e.extend(sp.Poly(0, *VARIABLES, domain=sp.QQ) for _ in range(5))
        for ell in range(6):
            if ell == j:
                continue
            difference = roots[j] - roots[ell]
            multiplicity = multiplicities[ell]
            powers = [sp.Poly(1, *VARIABLES, domain=sp.QQ)]
            for q in range(1, 6):
                powers.append(powers[-1] * difference)
            old = e
            updated = []
            for s in range(6):
                value = sp.Poly(0, *VARIABLES, domain=sp.QQ)
                for q in range(min(s, multiplicity) + 1):
                    value += (old[s - q] * powers[q]
                              * sp.binomial(multiplicity, q))
                updated.append(value)
            e = updated
        for symmetric_order in SYMMETRIC_ORDERS:
            equations[j, symmetric_order] = e[symmetric_order]
    return equations


def _primitive_integer_polynomial(poly: sp.Poly) -> sp.Poly:
    """Clear rational denominators and remove integer content without changing zeros."""
    _, integer_poly = poly.clear_denoms(convert=True)
    _, primitive_poly = integer_poly.primitive()
    return primitive_poly


def modular_unit_certificate(
    equations: dict[tuple[int, int], sp.Poly],
    assignment: tuple[int, int, int, int],
    prime: int,
) -> tuple[bool, int]:
    """Return whether the four assigned equations generate (1) over F_prime."""
    if prime <= 20 or not sp.isprime(prime):
        raise ValueError("the certification prime must be prime and greater than 20")
    generators = [
        _primitive_integer_polynomial(equations[assignment[i], SYMMETRIC_ORDERS[i]])
        for i in range(4)
    ]
    expressions = [
        sp.Poly(poly.as_expr(), *VARIABLES, domain=sp.GF(prime)).as_expr()
        for poly in generators
    ]
    basis = sp.groebner(
        expressions, *VARIABLES, modulus=prime, method="f5b", order="lex"
    )
    is_unit = any(poly.as_expr() == 1 for poly in basis.polys)
    return is_unit, len(basis.polys)


def audit_profile(
    multiplicities: tuple[int, int, int, int, int, int],
    primes: tuple[int, ...] = PRIMES,
) -> list[dict[str, Any]]:
    """Find a modular unit-ideal certificate for every valid canonical assignment."""
    equations = root_difference_equations(multiplicities)
    records = []
    for assignment in valid_witness_assignments(multiplicities):
        chosen_prime = None
        tried = []
        basis_size = None
        for prime in primes:
            is_unit, size = modular_unit_certificate(equations, assignment, prime)
            tried.append(prime)
            if is_unit:
                chosen_prime = prime
                basis_size = size
                break
        records.append({
            "multiplicities": list(multiplicities),
            "witnesses_for_orders_18_17_16_15": list(assignment),
            "prime": chosen_prime,
            "primes_tried": tried,
            "basis_size": basis_size,
        })
    return records


def check_root_difference_identity() -> bool:
    """Cross-check H^[k](f)(r_j)=e_(20-k)(Delta_j) by direct expansion."""
    multiplicities = (1, 2, 3, 4, 5, 5)
    x_value, y_value, z_value = 2, 3, 4
    m0, m1, m2, m3, m4, m5 = multiplicities
    w_value = -(m1 + m2*x_value + m3*y_value + m4*z_value) // m5
    roots = (0, 1, x_value, y_value, z_value, w_value)
    if sum(m * r for m, r in zip(multiplicities, roots)) != 0:
        return False
    if len(set(roots)) != 6:
        return False

    equations = root_difference_equations(multiplicities)
    t = sp.symbols("t")
    polynomial = sp.Poly(
        sp.prod((t - root) ** multiplicity
                for root, multiplicity in zip(roots, multiplicities)),
        t,
    )
    substitutions = {X: x_value, Y: y_value, Z: z_value}
    for j, root in enumerate(roots):
        shifted = sp.Poly(sp.expand(polynomial.as_expr().subs(t, root + t)), t)
        for order, symmetric_order in zip(ORDERS, SYMMETRIC_ORDERS):
            lhs = shifted.nth(order)
            rhs = equations[j, symmetric_order].as_expr().subs(substitutions)
            if sp.Rational(lhs) != sp.Rational(rhs):
                return False
    return True


def run_audit() -> dict[str, Any]:
    """Audit all charts for the unordered multiplicity partition (15,1,1,1,1,1)."""
    expected_counts = (371, 151, 151)
    records: list[dict[str, Any]] = []
    for profile, expected in zip(CHARTED_PROFILES, expected_counts):
        assignments = canonical_witness_assignments(profile)
        if len(assignments) != expected:
            raise AssertionError(
                f"canonical assignment count changed for {profile}: {len(assignments)}"
            )
        profile_records = audit_profile(profile)
        records.extend(profile_records)

    if len(records) != 522:
        raise AssertionError(f"expected 522 valid witness systems, got {len(records)}")
    unresolved = [record for record in records if record["prime"] is None]
    if unresolved:
        raise AssertionError(f"unresolved modular systems remain: {unresolved[:5]}")
    counts = {
        str(profile): sum(record["multiplicities"] == list(profile) for record in records)
        for profile in CHARTED_PROFILES
    }
    return {
        "degree": 20,
        "distinct_roots": 6,
        "unordered_multiplicity_partition": [15, 1, 1, 1, 1, 1],
        "charted_profiles": [list(profile) for profile in CHARTED_PROFILES],
        "canonical_assignment_counts_including_impossible_order15_witness": list(expected_counts),
        "valid_systems_certified": len(records),
        "unresolved_systems": len(unresolved),
        "counts_by_chart": counts,
        "prime_counts": {
            str(prime): sum(record["prime"] == prime for record in records)
            for prime in PRIMES
            if any(record["prime"] == prime for record in records)
        },
        "certificates": records,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output", type=Path,
        help="write the complete per-assignment modular certificate table as JSON",
    )
    parser.add_argument(
        "--profile", type=str,
        help="audit one chart only, as six comma-separated positive multiplicities",
    )
    args = parser.parse_args()

    if args.profile:
        profile = tuple(int(part) for part in args.profile.split(","))
        if len(profile) != 6 or sum(profile) != 20 or min(profile) < 1:
            raise SystemExit("--profile must be six positive integers summing to 20")
        records = audit_profile(profile)
        result = {
            "profile": list(profile),
            "canonical_assignments": len(canonical_witness_assignments(profile)),
            "valid_systems_certified": sum(r["prime"] is not None for r in records),
            "unresolved": [r for r in records if r["prime"] is None],
            "certificates": records,
        }
    else:
        if not check_root_difference_identity():
            raise SystemExit("root-difference identity check failed")
        result = run_audit()

    summary = {key: value for key, value in result.items() if key != "certificates"}
    print(json.dumps(summary, indent=2))
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if result.get("unresolved"):
        raise SystemExit(1)
    print("PASS: every tested witness system has a modular unit-ideal certificate")


if __name__ == "__main__":
    main()
