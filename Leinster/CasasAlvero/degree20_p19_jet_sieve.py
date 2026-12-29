#!/usr/bin/env python3
"""Exact first-jet support sieve for degree-20 Casas–Alvero polynomials.

Assume a hypothetical counterexample is written in centroid-centred form
P(X) = X^20 + sum_{j in S} a_j X^j, with a_1 != 0.  Its order-1 witness
beta is a repeated root.  The self-contained 19-adic normalization in
Degree20CentroidSimpleRoot.md lets us scale by beta and obtain

    Q(Y) = Y^20 - Y + 19 R(Y),

where R is integral, has degree at most 18, and has support contained in S.
Every active Hasse-derivative witness reduces to Y=1.  If the repeated root
has multiplicity M, then Q^[i](1)=0 for every i<M as well.

Writing r_j for the residues of the coefficients of R, the necessary
conditions over F_19 are

    sum_{j in S} r_j = 0,
    sum_{j in S, j >= i} binom(j,i) r_j = -c_i  (mod 19)

for every i in S or 1 <= i < M, where c_1=1 and
c_i=binom(20,i)/19 (mod 19) for 2 <= i <= 18.

The system is triangular, so its solution is computed exactly by descending
substitution.  This is a necessary-condition sieve, not a proof that any
surviving support occurs.
"""
from __future__ import annotations

import argparse
import csv
from collections import Counter
from itertools import combinations
from math import comb
import sys

PRIME = 19
DEGREE = 20
C = {1: 1}
for _i in range(2, DEGREE - 1):
    _binom = comb(DEGREE, _i)
    if _binom % PRIME:
        raise AssertionError(f"19 does not divide binom(20,{_i})")
    C[_i] = (_binom // PRIME) % PRIME

EXPECTED_SUPPORT_COUNTS = {
    1: (0, 1),
    2: (0, 17),
    3: (4, 136),
    4: (25, 680),
    5: (122, 2380),
    6: (302, 6188),
    7: (622, 12376),
    8: (997, 19448),
    9: (1268, 24310),
    10: (1268, 24310),
    11: (997, 19448),
    12: (622, 12376),
    13: (302, 6188),
    14: (122, 2380),
    15: (25, 680),
    16: (4, 136),
    17: (0, 17),
    18: (0, 1),
}


def solve_for_multiplicity(support: tuple[int, ...], multiplicity: int):
    """Return (compatible, unique residue vector) for a proposed M >= 2.

    The unknown r_i only exist at indices i in the coefficient support.
    At an unsupported i < M, the derivative equation is a consistency check
    rather than an equation that can solve for a coefficient.
    """
    if not support or support[0] != 1 or len(set(support)) != len(support):
        raise ValueError("support must be strictly increasing and contain 1")
    if any(i < 1 or i > DEGREE - 2 for i in support):
        raise ValueError("support indices must lie in 1,...,18")
    if not 2 <= multiplicity <= DEGREE - 1:
        raise ValueError("multiplicity must lie in 2,...,19")

    S = set(support)
    residues: dict[int, int] = {}
    for i in range(DEGREE - 2, 0, -1):
        required = i in S or i < multiplicity
        if not required:
            continue
        higher_sum = sum(
            comb(j, i) * residues[j]
            for j in residues
            if j > i
        ) % PRIME
        target = (-C[i] - higher_sum) % PRIME
        if i in S:
            residues[i] = target
        elif target != 0:
            return False, residues

    if sum(residues.values()) % PRIME:
        return False, residues
    return True, residues


def maximal_multiplicity(support: tuple[int, ...]):
    """Return all admissible M and the unique M=2 coefficient vector."""
    base_ok, base_residues = solve_for_multiplicity(support, 2)
    if not base_ok:
        return (), base_residues
    admissible = tuple(
        M for M in range(2, DEGREE)
        if solve_for_multiplicity(support, M)[0]
    )
    # Adding repeated-root derivative equations can only remove cases.
    if admissible and admissible != tuple(range(2, max(admissible) + 1)):
        raise AssertionError(
            f"admissible multiplicities are not an initial interval: "
            f"{support}: {admissible}"
        )
    return admissible, base_residues


def enumerate_supports(min_size: int = 3, max_size: int = 18):
    if not 1 <= min_size <= max_size <= 18:
        raise ValueError("support-size range must lie in 1,...,18")
    for size in range(min_size, max_size + 1):
        for tail in combinations(range(2, 19), size - 1):
            yield (1,) + tail


def verify_base_identity() -> None:
    """Check the polynomial congruence used to define R."""
    # In F_19, (1-Y)^20 - 20(1-Y)^19 = Y^20 - Y.
    # Coefficient checks avoid depending on a symbolic algebra package.
    lhs = [0] * (DEGREE + 1)
    for j in range(DEGREE + 1):
        coefficient = (-1) ** j * comb(DEGREE, j)
        if j <= DEGREE - 1:
            coefficient -= 20 * (-1) ** j * comb(DEGREE - 1, j)
        lhs[j] = coefficient % PRIME
    rhs = [0] * (DEGREE + 1)
    rhs[DEGREE] = 1
    rhs[1] = -1 % PRIME
    if lhs != rhs:
        raise AssertionError("base polynomial congruence failed")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-size", type=int, default=1)
    parser.add_argument("--max-size", type=int, default=18)
    parser.add_argument(
        "--survivors-only", action="store_true",
        help="write only supports compatible with at least one M >= 2",
    )
    args = parser.parse_args()
    verify_base_identity()

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "support_size", "support", "compatible_multiplicities",
        "max_multiplicity", "residue_vector_M2", "M2_compatible",
    ])

    total = Counter()
    surviving = Counter()
    multiplicity_profile: dict[int, Counter] = {}
    total_rows = 0
    survivor_rows = 0

    for support in enumerate_supports(args.min_size, args.max_size):
        total_rows += 1
        size = len(support)
        admissible, residues = maximal_multiplicity(support)
        total[size] += 1
        if admissible:
            survivor_rows += 1
            surviving[size] += 1
            multiplicity_profile.setdefault(size, Counter())[max(admissible)] += 1
        if not args.survivors_only or admissible:
            vector = ";".join(f"{i}:{residues[i]}" for i in support if i in residues)
            writer.writerow([
                size, " ".join(map(str, support)),
                ";".join(map(str, admissible)),
                max(admissible) if admissible else 0,
                vector, int(bool(admissible)),
            ])

    for size in sorted(total):
        expected = EXPECTED_SUPPORT_COUNTS.get(size)
        if expected is not None and (surviving[size], total[size]) != expected:
            raise AssertionError(
                f"support-size {size}: got {(surviving[size], total[size])}, "
                f"expected {expected}"
            )

    print(
        f"PASS: {total_rows} supports checked; {survivor_rows} survive the "
        f"19-adic first-jet sieve; prime={PRIME}",
        file=sys.stderr,
    )
    for size in sorted(total):
        profile = ",".join(
            f"Mmax={m}:{count}"
            for m, count in sorted(multiplicity_profile.get(size, {}).items())
        )
        print(
            f"size={size}: {surviving[size]}/{total[size]} survive"
            + (f"; {profile}" if profile else ""),
            file=sys.stderr,
        )


if __name__ == "__main__":
    main()
