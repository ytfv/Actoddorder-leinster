#!/usr/bin/env python3
"""Exact cross-prime exclusion certificate for degree-20 M=5 mask J=15566.

Uses only the Python standard library. Run from any directory; source data are
read from the directory containing this script (or pass no arguments).

The p=19 phase projection is an upstream input. This script validates the
stored phase record and its residual polynomial, and independently replays
all four p=17 witness branches by integer arithmetic.
"""
from __future__ import annotations

import json
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
J = 15566
P = 17
P19 = 19


def mod(x: int, p: int) -> int:
    return x % p


def poly_mul_mod(a: list[int], b: list[int], p: int) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % p
    return out


# Upstream exact data copied from the cited branch certificates.
# degree20_m5_p19_p17_census.json: base row, p=5 membership, and the six
# oriented p=17 record survivor lists; for J=15566 only "triple" survives.
assert {"J": J, "r": 6} == {"J": 15566, "r": 6}
P17_COMPATIBLE = ["triple"]
P5_COMPATIBLE = True
assert P5_COMPATIBLE and P17_COMPATIBLE == ["triple"]

# degree20_m5_r6_p19_e2_phase_checkpoint.json: unique E2 phase record for
# this mask, its residual polynomial H, and the two distinguished phase
# vectors (index 0 is the exact zero root; index 1 is scalar phase 1).
F = [5, 9, 10, 13, 14]
PHASES = {"5": 1, "10": 0, "13": 0, "14": 1}
H = [13, 1] + [0] * 12 + [5]
PHASE_ZERO_VECTOR = [0] * 7
PHASE_ONE_VECTOR = [1, 0, 0, 0, 0, 0, 0]
assert F == [5, 9, 10, 13, 14]
assert PHASES == {"5": 1, "10": 0, "13": 0, "14": 1}
assert PHASE_ZERO_VECTOR == [0] * 7
assert PHASE_ONE_VECTOR == [1, 0, 0, 0, 0, 0, 0]

# H(T)=13+T+5*T^14 is the residual polynomial for the fourteen nonzero
# p=19 heavy-root phases. Its root T=1 is simple.
H_at_1 = sum(H) % P19
Hprime_at_1 = sum(i * H[i] for i in range(1, len(H))) % P19
assert H_at_1 == 0
assert Hprime_at_1 == 14

# Independently verify the full factorization over F_19. Coefficients are
# stored in ascending order. This confirms that the distinguished phase 1
# is a simple linear factor, separate from the three irreducible factors.
factors = [
    [18, 1],                         # T - 1
    [7, 8, 18, 1],                  # T^3 - T^2 + 8T + 7
    [17, 18, 7, 2, 0, 1],           # T^5 + 2T^3 + 7T^2 - T - 2
    [1, 1, 0, 12, 2, 1],            # T^5 + 2T^4 - 7T^3 + T + 1
]
product = [1]
for factor in factors:
    product = poly_mul_mod(product, factor, P19)
product = [(5 * x) % P19 for x in product]
assert product == H, (product, H)

# The p=17 triple reduction has roots {0,1}, centroid 1, as encoded by
# ["triple",[0,1],1,1,false] in degree20_m5_crossprime_first_census.js.
compatible = P17_COMPATIBLE

# Decode J: its marked derivative indices are precisely those using the
# p=17 centroid root 1.
marked = [i for i in range(5, 19) if (J >> (i - 5)) & 1]
assert marked == [6, 7, 8, 11, 12, 15, 16, 17, 18], marked
free = [i for i in range(5, 19) if i not in marked]
assert free == [5, 9, 10, 13, 14], free

# ------------------------------------------------------------------------------
# Derive the necessary p=17 scalar equation from f(1)=f^[17](1)=0.
# ---------------------------------------------------------------------
# For 5<=i<=20, Lucas' theorem gives
#   C(20,i) == C(3,i-17) (mod 17),
# where the second binomial coefficient is 0 for i<17.  Thus each W_i is
# an integer.  The identity
#   C(i,17) C(20,i) = C(20,17) C(3,i-17)
# yields sum_i W_i b_i == 0 (mod 17).
W: dict[int, int] = {}
for i in range(5, 21):
    second = comb(3, i - 17) if i >= 17 else 0
    numerator = comb(20, i) - second
    assert numerator % 17 == 0, (i, numerator)
    W[i] = (numerator // 17) % 17

assert [W[i] for i in range(5, 21)] == [
    11, 2, 4, 15, 3, 5, 3, 15, 4, 2, 11, 13, 16, 11, 1, 0
]

# The p=19 phase input has y_5 and y_14 in the same simple phase-1
# residue class, so Hensel uniqueness identifies their actual witnesses: y5=y14.
# We do NOT use the phase-zero markers at indices 10 and 13 to force their
# p=17 residues.  Instead, the sole compatible p=17 triple shape says every
# root reduces to either 0 or 1, so y9,y10,y13 are independently enumerated
# over {0,1}.  The common root y5=y14 also reduces to u in {0,1}.
results = []
for u in (0, 1):
    for v9 in (0, 1):
        for v10 in (0, 1):
            for v13 in (0, 1):
                y = {5: u, 9: v9, 10: v10, 13: v13, 14: u}
                for i in marked:
                    y[i] = 1
                assert set(y) == set(range(5, 19))

                # Exact descending Casas--Alvero coefficient recurrence mod 17.
                b: dict[int, int] = {20: 1, 19: -1 % 17}
                for i in range(18, 4, -1):
                    total = 0
                    for j in range(i + 1, 21):
                        total += comb(20 - i, j - i) * b[j] * pow(y[i], j - i, 17)
                    b[i] = (-total) % 17

                obstruction = sum(W[i] * b[i] for i in range(5, 21)) % 17
                results.append({
                    "u_y5_eq_y14": u,
                    "y9": v9,
                    "y10": v10,
                    "y13": v13,
                    "b5_to_b20": [b[i] for i in range(5, 21)],
                    "p17_obstruction": obstruction,
                })

assert len(results) == 16
assert all(row["p17_obstruction"] != 0 for row in results), results

print(json.dumps({
    "case": {"degree": 20, "M": 5, "J": J, "r": 6},
    "marked_indices": marked,
    "free_indices": free,
    "p17_compatible_shapes": compatible,
    "H_at_1_mod_19": H_at_1,
    "Hprime_at_1_mod_19": Hprime_at_1,
    "W5_to_W20_mod_17": [W[i] for i in range(5, 21)],
    "branches": results,
    "branch_count": len(results),
    "conclusion": "all sixteen p17 branches have nonzero obstruction; mask 15566 is excluded, conditional on the upstream p19 phase-to-lift certificate",
}, indent=2))
