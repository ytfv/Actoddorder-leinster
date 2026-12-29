#!/usr/bin/env python3
"""Exact setup for the six-distinct-root stratum in degree 20.

The module enumerates multiplicity/witness data and constructs the four
Hasse-derivative equations over a finite prime field. It does not run the
three-variable elimination and makes no exclusion claim.
"""
from __future__ import annotations

from functools import lru_cache
from itertools import permutations, product
from typing import Iterable

import sympy as sp

DERIVATIVE_ORDERS = (18, 17, 16, 15)
SCREENING_PRIMES = (17, 19, 23, 29, 31)
ROOT_COUNT = 6
DEGREE = 20


def multiplicity_profiles(
    total: int = DEGREE,
    ceiling: int = DEGREE - ROOT_COUNT + 1,
    parts: int = ROOT_COUNT,
) -> list[tuple[int, ...]]:
    """Nonincreasing positive compositions of total into parts."""
    if parts == 0:
        return [()] if total == 0 else []
    return [
        (head,) + tail
        for head in range(min(total, ceiling), 0, -1)
        for tail in multiplicity_profiles(total - head, head, parts - 1)
    ]


def canonical_configurations() -> list[tuple[int, ...]]:
    """Enumerate every choice of centroid-root and normalized-root multiplicity.

    The six entries represent roots (0, 1, x, y, z, w). Root 0 is the
    centroid. Root 1 may be any of the other five roots scaled to one; the
    remaining four multiplicities are sorted. This chart family is required
    for the p-adic transfer route, where the normalized root must have
    minimal valuation and need not have maximal multiplicity.
    """
    out: set[tuple[int, ...]] = set()
    for profile in multiplicity_profiles():
        for i, centroid_mult in enumerate(profile):
            remaining = list(profile)
            remaining.pop(i)
            for j, unit_mult in enumerate(remaining):
                other = remaining.copy()
                other.pop(j)
                out.add((centroid_mult, unit_mult, *sorted(other, reverse=True)))
    return sorted(out)


def max_multiplicity_configurations() -> list[tuple[int, ...]]:
    """A smaller chart cover for direct characteristic-zero elimination.

    In characteristic zero, no valuation chart is needed. Among the five
    non-centroid roots choose one of maximal multiplicity and scale it to 1.
    This covers every complex configuration, but it must not replace
    canonical_configurations() in the simple p-adic reduction argument:
    the root of minimal p-adic valuation need not have maximal multiplicity.
    """
    out: set[tuple[int, ...]] = set()
    for profile in multiplicity_profiles():
        for centroid_mult in set(profile):
            remaining = list(profile)
            remaining.remove(centroid_mult)
            unit_mult = max(remaining)
            remaining.remove(unit_mult)
            out.add((centroid_mult, unit_mult, *sorted(remaining, reverse=True)))
    return sorted(out)


def witness_assignments() -> Iterable[tuple[int, int, int, int]]:
    """All raw witness labels for derivative orders 18, 17, 16, and 15."""
    return product(range(ROOT_COUNT), repeat=len(DERIVATIVE_ORDERS))


@lru_cache(maxsize=None)
def canonical_witness_tuples(
    multiplicities: tuple[int, ...],
    number_of_witnesses: int,
) -> tuple[tuple[int, ...], ...]:
    """Represent witness tuples modulo equal-multiplicity root symmetry."""
    if len(multiplicities) != ROOT_COUNT:
        raise ValueError("expected six multiplicities")
    if not 0 <= number_of_witnesses <= 4:
        raise ValueError("number_of_witnesses must lie between 0 and 4")
    stabilizer = []
    for perm in permutations(range(2, ROOT_COUNT)):
        if all(multiplicities[i] == multiplicities[perm[i - 2]]
               for i in range(2, ROOT_COUNT)):
            stabilizer.append((0, 1, *perm))
    representatives = {
        min(tuple(action[j] for j in assignment) for action in stabilizer)
        for assignment in product(range(ROOT_COUNT), repeat=number_of_witnesses)
    }
    return tuple(sorted(representatives))


def canonical_witness_assignments(
    multiplicities: tuple[int, ...],
) -> tuple[tuple[int, int, int, int], ...]:
    """Witness orbits for Hasse orders 18, 17, 16, and 15."""
    return canonical_witness_tuples(multiplicities, len(DERIVATIVE_ORDERS))


def canonical_three_witness_assignments(
    multiplicities: tuple[int, ...],
) -> tuple[tuple[int, int, int], ...]:
    """Witness orbits for the remaining orders 17, 16, and 15."""
    return canonical_witness_tuples(multiplicities, len(DERIVATIVE_ORDERS) - 1)


def root_positions(
    multiplicities: tuple[int, ...], prime: int, variables=None
) -> list[sp.Poly]:
    """Coordinates (0,1,x,y,z,w), with the weighted centroid at zero.

    The last coordinate is eliminated using the multiplicity-weighted
    centroid identity. All multiplicities are invertible for the selected
    primes because each is at most 15.
    """
    if len(multiplicities) != ROOT_COUNT or sum(multiplicities) != DEGREE:
        raise ValueError("expected six positive multiplicities summing to 20")
    if not all(0 < m <= 15 for m in multiplicities):
        raise ValueError("six positive parts of 20 must each be at most 15")
    if prime not in SCREENING_PRIMES:
        raise ValueError(f"prime must be one of {SCREENING_PRIMES}")
    if variables is None:
        variables = sp.symbols("x y z")
    if len(variables) != 3:
        raise ValueError("exactly three free variables are required")
    x, y, z = variables
    _, m1, m2, m3, m4, m5 = multiplicities
    inv_m5 = pow(m5, -1, prime)
    w = -(m1 + m2 * x + m3 * y + m4 * z) * inv_m5
    return [
        sp.Poly(0, *variables, modulus=prime),
        sp.Poly(1, *variables, modulus=prime),
        sp.Poly(x, *variables, modulus=prime),
        sp.Poly(y, *variables, modulus=prime),
        sp.Poly(z, *variables, modulus=prime),
        sp.Poly(w, *variables, modulus=prime),
    ]


def hasse_witness_equation(
    multiplicities: tuple[int, ...],
    witness_root: int,
    derivative_order: int,
    prime: int,
    variables=None,
) -> sp.Poly:
    """Return H^[k]f(alpha_j) = e_(20-k)(Delta_j) in F_p[x,y,z].

    Delta_j is the multiset with m_l copies of alpha_j-alpha_l for each
    l != j. The identity is valid uniformly because every root multiplicity
    is at most 15 and k >= 15.
    """
    if len(multiplicities) != ROOT_COUNT:
        raise ValueError("expected six multiplicities")
    if not 0 <= witness_root < ROOT_COUNT:
        raise ValueError("witness_root must be in range(6)")
    if derivative_order not in DERIVATIVE_ORDERS:
        raise ValueError("derivative_order must be one of 15, 16, 17, 18")
    if derivative_order < multiplicities[witness_root]:
        raise ValueError("selected derivative order must be at least the root multiplicity")
    q = DEGREE - derivative_order
    roots = root_positions(multiplicities, prime, variables)
    e = [sp.Poly(1, *roots[0].gens, modulus=prime)] + [
        sp.Poly(0, *roots[0].gens, modulus=prime) for _ in range(q)
    ]
    for ell in range(ROOT_COUNT):
        if ell == witness_root:
            continue
        difference = roots[witness_root] - roots[ell]
        for _ in range(multiplicities[ell]):
            for r in range(q, 0, -1):
                e[r] = e[r] + difference * e[r - 1]
    return e[q]


def hasse_witness_equation_moments(
    multiplicities: tuple[int, ...],
    witness_root: int,
    derivative_order: int,
    prime: int,
    variables=None,
) -> sp.Poly:
    """Build the same equation via weighted moments and Newton identities.

    Let mu_r = sum_j m_j * alpha_j**r and let
    p_r(t) = sum_l m_l * (t-alpha_l)**r. With the centroid condition
    mu_1 = 0, the binomial theorem computes p_r from mu_0,...,mu_r.
    Newton's identities then recover e_(20-k) of the root-difference
    multiset. This avoids expanding a product with up to 20 repeated factors.
    """
    if len(multiplicities) != ROOT_COUNT or sum(multiplicities) != DEGREE:
        raise ValueError("expected six positive multiplicities summing to 20")
    if not 0 <= witness_root < ROOT_COUNT:
        raise ValueError("witness_root must be in range(6)")
    if derivative_order not in DERIVATIVE_ORDERS:
        raise ValueError("derivative_order must be one of 15, 16, 17, 18")
    if derivative_order < multiplicities[witness_root]:
        raise ValueError("selected derivative order must be at least the root multiplicity")

    roots = root_positions(multiplicities, prime, variables)
    gens = roots[0].gens
    zero = sp.Poly(0, *gens, modulus=prime)
    one = sp.Poly(1, *gens, modulus=prime)
    target = DEGREE - derivative_order
    moments = [
        sum(
            (multiplicities[j] * roots[j] ** r for j in range(ROOT_COUNT)),
            zero,
        )
        for r in range(target + 1)
    ]
    t = roots[witness_root]
    power_sums: list[sp.Poly] = [zero]
    for r in range(1, target + 1):
        value = zero
        for s in range(r + 1):
            value += (
                (-1) ** s
                * sp.binomial(r, s)
                * t ** (r - s)
                * moments[s]
            )
        power_sums.append(value)

    elementary: list[sp.Poly] = [one]
    for degree in range(1, target + 1):
        numerator = zero
        for r in range(1, degree + 1):
            numerator += (
                (-1) ** (r - 1)
                * elementary[degree - r]
                * power_sums[r]
            )
        elementary.append(numerator.mul_ground(pow(degree, -1, prime)))
    return elementary[target]


def equations_for_assignment(
    multiplicities: tuple[int, ...],
    witnesses: tuple[int, int, int, int],
    prime: int,
    variables=None,
) -> tuple[sp.Poly, ...]:
    """Four necessary equations ordered by derivative orders 18,17,16,15."""
    if len(witnesses) != len(DERIVATIVE_ORDERS):
        raise ValueError("need one witness root for each of four derivative orders")
    return tuple(
        hasse_witness_equation(multiplicities, witness, order, prime, variables)
        for order, witness in zip(DERIVATIVE_ORDERS, witnesses)
    )


def union_witness_equations(
    multiplicities: tuple[int, ...],
    prime: int,
    variables=None,
) -> tuple[sp.Poly, ...]:
    """Encode each existential Hasse-witness condition by one product.

    Let S(T)=product_j (T-alpha_j) be the monic polynomial of the six
    distinct roots, and let H^[k]f be the k-th Hasse derivative. Then

        Res_T(S(T), H^[k]f(T)) = product_j H^[k]f(alpha_j).

    The right side is exactly the product of the six root-specific
    equations returned by hasse_witness_equation. Its vanishing is
    equivalent to the existence of at least one root witness for order k.
    The four returned polynomials therefore encode the full existential
    witness conditions for orders 18,17,16,15 without enumerating 6^4
    witness assignments. This is an algebraic compression only; the
    expanded product polynomials may be harder to Groebner-eliminate.
    """
    if len(multiplicities) != ROOT_COUNT or sum(multiplicities) != DEGREE:
        raise ValueError("expected six positive multiplicities summing to 20")
    if variables is None:
        variables = sp.symbols("x y z")
    zero_roots = root_positions(multiplicities, prime, variables)
    gens = zero_roots[0].gens
    one = sp.Poly(1, *gens, modulus=prime)
    products = []
    for order in DERIVATIVE_ORDERS:
        product_poly = one
        for witness_root in range(ROOT_COUNT):
            product_poly *= hasse_witness_equation(
                multiplicities, witness_root, order, prime, variables
            )
        products.append(product_poly)
    return tuple(products)


def witness_normalized_case_counts() -> tuple[int, int, int, int, int, int, int, int]:
    """Count the order-18 witness-normalized systems in the two exhaustive cases.

    If the order-18 witness is not the centroid, scale it to root 1; there
    are three remaining witness labels. If it is the centroid root 0, choose
    a maximal-multiplicity non-centroid root for normalization. Return raw
    and symmetry-reduced counts in each case, followed by their totals.
    """
    noncentroid_charts = canonical_configurations()
    noncentroid_raw = len(noncentroid_charts) * ROOT_COUNT**3
    noncentroid_orbits = sum(
        len(canonical_three_witness_assignments(configuration))
        for configuration in noncentroid_charts
    )

    centroid_charts = max_multiplicity_configurations()
    centroid_raw = len(centroid_charts) * ROOT_COUNT**3
    centroid_orbits = sum(
        len(canonical_three_witness_assignments(configuration))
        for configuration in centroid_charts
    )
    return (
        len(noncentroid_charts),
        noncentroid_raw,
        noncentroid_orbits,
        len(centroid_charts),
        centroid_raw,
        centroid_orbits,
        noncentroid_raw + centroid_raw,
        noncentroid_orbits + centroid_orbits,
    )


def enumeration_counts() -> tuple[int, int, int, int, int, int, int]:
    """Return exhaustive residue charts and smaller characteristic-zero charts."""
    profiles = multiplicity_profiles()
    valuation_charts = canonical_configurations()
    valuation_raw = len(valuation_charts) * ROOT_COUNT**4
    valuation_orbits = sum(
        len(canonical_witness_assignments(configuration))
        for configuration in valuation_charts
    )
    max_charts = max_multiplicity_configurations()
    max_raw = len(max_charts) * ROOT_COUNT**4
    max_orbits = sum(
        len(canonical_witness_assignments(configuration))
        for configuration in max_charts
    )
    return (
        len(profiles),
        len(valuation_charts),
        valuation_raw,
        valuation_orbits,
        len(max_charts),
        max_raw,
        max_orbits,
    )


if __name__ == "__main__":
    (profiles_count, valuation_chart_count, valuation_raw,
     valuation_orbits, max_chart_count, max_raw, max_orbits) = enumeration_counts()
    print(f"six-part multiplicity profiles: {profiles_count}")
    print(f"all root-normalization charts (needed for valuation transfer): {valuation_chart_count}")
    print(f"raw witness systems in valuation charts: {valuation_raw}")
    print(f"inequivalent witness systems in valuation charts: {valuation_orbits}")
    print(f"max-multiplicity charts (enough for exact QQ elimination): {max_chart_count}")
    print(f"raw witness systems in max-multiplicity charts: {max_raw}")
    print(f"inequivalent witness systems in max-multiplicity charts: {max_orbits}")
    print("order-18 witness-normalized cases (charts, raw, orbits; non-centroid then centroid):")
    print(witness_normalized_case_counts())
    print("No elimination or exclusion is performed by this setup.")
