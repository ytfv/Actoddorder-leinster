#!/usr/bin/env python3
"""Exact audit of a coarse simultaneous three-prime CA constraint model.

This is NOT a Casas--Alvero polynomial. It checks the weighted residue-block
model, the same marked witness assignment at three prime powers, descent-count
congruences, centroid/geometry, pairwise Pascal budgets, and finite-place
diameter data. It then verifies failure of the actual CA condition at n-2.

Only the Python standard library is required.
"""
from fractions import Fraction
from functools import reduce
from itertools import permutations
from math import comb, gcd


def binomial_mod_prime(n: int, k: int, p: int) -> int:
    """Lucas theorem for binomial coefficients modulo the prime p."""
    if k < 0 or k > n:
        return 0
    result = 1
    while n or k:
        nd, kd = n % p, k % p
        if kd > nd:
            return 0
        result = result * comb(nd, kd) % p
        n //= p
        k //= p
    return result


def descent_count_mod_prime(n: int, descent_set: set[int], p: int) -> int:
    """Compute beta_n(T) modulo p from its exact binomial determinant.

    For T={t_1<...<t_{s-1}}, set C_0=0, C_j=t_j (j<s), C_s=n.
    Then beta_n(T) = det(binomial(C_j,C_{i-1}))_{1<=i,j<=s}.
    The matrix is upper Hessenberg with subdiagonal entries 1. Its determinant
    is evaluated by the O(s^2) recurrence, and every binomial is reduced by
    Lucas' theorem. No enormous factorials or permutation enumeration are
    used for the large n calculation.
    """
    ordered = sorted(descent_set)
    assert len(ordered) == len(descent_set)
    assert all(1 <= x < n for x in ordered)
    C = [0] + ordered + [n]
    size = len(C) - 1
    det_prefix = [1]
    for j in range(1, size + 1):
        value = 0
        for i in range(1, j + 1):
            entry = binomial_mod_prime(C[j], C[i - 1], p)
            term = entry * det_prefix[i - 1]
            value += term if (i + j) % 2 == 0 else -term
        det_prefix.append(value % p)
    return det_prefix[size]


def sanity_check_descent_determinant() -> None:
    """Compare determinant formula with permutations for all T and n<=6."""
    for n in range(2, 7):
        permutations_of_n = list(permutations(range(1, n + 1)))
        for mask in range(1 << (n - 1)):
            T = {i + 1 for i in range(n - 1) if mask & (1 << i)}
            exact = 0
            for pi in permutations_of_n:
                descents = {
                    i + 1 for i in range(n - 1) if pi[i] > pi[i + 1]
                }
                exact += descents == T
            for p in (2, 3, 5):
                assert descent_count_mod_prime(n, T, p) == exact % p


def main() -> None:
    sanity_check_descent_determinant()

    q = {2: 2**10, 3: 3**6, 5: 5**4}
    n = q[2] * q[3] * q[5]
    delta = (q[2] + q[3] + q[5]) // 2
    M = n - delta

    multiplicity = {
        "A": M,
        "X": delta - q[2],
        "Y": delta - q[3],
        "Z": delta - q[5],
    }
    assert (n, delta, M) == (466_560_000, 1_189, 466_558_811)
    assert multiplicity == {"A": 466_558_811, "X": 165, "Y": 460, "Z": 564}
    assert sum(multiplicity.values()) == n

    partitions = {
        2: (("A", "X"), ("Y", "Z")),
        3: (("A", "Y"), ("X", "Z")),
        5: (("A", "Z"), ("X", "Y")),
    }
    coordinates = {"A": 0, "X": 8, "Y": 423, "Z": 6_617_525}

    for p in q:
        cofactor = n // q[p]
        assert q[p] <= delta < 2 * q[p]
        assert delta > q[p]
        assert cofactor % p == 1
        residues, block_masses = [], []
        for block in partitions[p]:
            res = {coordinates[label] % p for label in block}
            assert len(res) == 1
            residues.append(next(iter(res)))
            block_masses.append(sum(multiplicity[label] for label in block))
        assert len(set(residues)) == 2
        assert all(w % q[p] == 0 for w in block_masses)
        assert sorted(block_masses) == sorted((n - q[p], q[p]))

    # Weighted centroid is the root X=8.
    first_moment = sum(multiplicity[a] * coordinates[a] for a in multiplicity)
    assert first_moment == n * coordinates["X"]

    # Same original witness-label assignment for all three quotient maps.
    all_indices = set(range(1, delta + 1))
    T2 = set(range(2, 165)) | {625, 1024}
    T3 = all_indices - T2
    T5 = all_indices
    assert len(T2) == 165 and len(T3) == 1024
    assert T2.isdisjoint(T3) and T2 | T3 == all_indices
    assert 1 not in T2 and 1 in T3
    assert {625, 1024} <= T2 and 729 in T3
    # The chosen q_p witnesses are in the corresponding light blocks.
    marked = {1024: "Y", 729: "X", 625: "Y"}
    for p, label in ((2, "Y"), (3, "X"), (5, "Y")):
        assert label in partitions[p][1]

    # The first binary descent-number congruence at every p is met.
    beta_residues = {
        2: descent_count_mod_prime(n, T2, 2),
        3: descent_count_mod_prime(n, T3, 3),
        5: descent_count_mod_prime(n, T5, 5),
    }
    assert beta_residues == {2: 0, 3: 0, 5: 0}

    # Abstract witness loads: K_X=T3, K_Y=T2, K_A=K_Z=empty.
    loads = {"A": 0, "X": len(T3), "Y": len(T2), "Z": 0}
    assert loads == {"A": 0, "X": 1024, "Y": 165, "Z": 0}
    assert sum(loads.values()) == delta
    for label in ("X", "Y", "Z"):
        assert multiplicity[label] + loads[label] <= delta
    for i in multiplicity:
        for j in multiplicity:
            if i < j:
                assert multiplicity[i] + loads[i] + multiplicity[j] + loads[j] <= n

    light = {p: set(partitions[p][1]) for p in q}
    assert light[2] & light[3] == {"Z"}
    assert light[2] & light[5] == {"Y"}
    assert light[3] & light[5] == {"X"}
    assert light[2] & light[3] & light[5] == set()

    # Same finite-place diameter for integer roots and abstract skeleton.
    labels = list(coordinates)
    root_differences = [
        abs(coordinates[a] - coordinates[b])
        for i, a in enumerate(labels) for b in labels[i + 1:]
    ]
    skeleton = ["A", "X", "Y"]
    skeleton_differences = [
        abs(coordinates[a] - coordinates[b])
        for i, a in enumerate(skeleton) for b in skeleton[i + 1:]
    ]
    assert reduce(gcd, root_differences) == 1
    assert reduce(gcd, skeleton_differences) == 1
    root_diameter = max(coordinates.values()) - min(coordinates.values())
    skeleton_diameter = max(coordinates[x] for x in skeleton) - min(
        coordinates[x] for x in skeleton
    )
    assert root_diameter == 6_617_525 and skeleton_diameter == 423

    # Exact order-(n-2) Hasse derivative evaluation for the polynomial
    # X^M (X-8)^165 (X-423)^460 (X-6617525)^564.
    S = first_moment
    S2 = sum(multiplicity[a] * coordinates[a] ** 2 for a in multiplicity)
    assert (S * S - S2) % 2 == 0
    e2 = (S * S - S2) // 2
    evals = {
        label: (n * (n - 1) // 2) * coordinates[label] ** 2
        - (n - 1) * S * coordinates[label]
        + e2
        for label in labels
    }
    assert all(value != 0 for value in evals.values())
    assert evals == {
        "A": 6_953_354_233_489_414_800,
        "X": -12_349_226_780_665_200,
        "Y": 18_744_804_501_476_571_334_800,
        "Z": 4_766_231_573_841_158_162_627_401_414_800,
    }

    print("prime powers:", q)
    print("degree / deficiency / maximum multiplicity:", n, delta, M)
    print("cofactor residues:", {p: (n // q[p]) % p for p in q})
    print("multiplicities:", multiplicity)
    print("centroid root:", coordinates["X"])
    print("marked q-witnesses:", marked)
    print("marked descent-count residues:", beta_residues)
    print("pairwise Pascal/load budgets: PASS")
    print("light-block intersections:", {
        "2&3": light[2] & light[3],
        "2&5": light[2] & light[5],
        "3&5": light[3] & light[5],
        "2&3&5": light[2] & light[3] & light[5],
    })
    print("root/skeleton difference gcds:",
          reduce(gcd, root_differences), reduce(gcd, skeleton_differences))
    print("root / skeleton real diameters:",
          root_diameter, skeleton_diameter, Fraction(skeleton_diameter, root_diameter))
    print("Hasse order n-2 values:", evals)
    print("PASS: coarse model meets listed constraints; associated polynomial is not CA")


if __name__ == "__main__":
    main()
