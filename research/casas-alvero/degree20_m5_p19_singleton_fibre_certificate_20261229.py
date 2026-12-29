#!/usr/bin/env python3
"""Exact arithmetic audit for the degree-20 M=5 p=19 valuation gap.

This is deliberately NOT an M=5 exclusion certificate.  It checks:
  * v_19(binomial(20,i)) = 1 for 5 <= i <= 18;
  * the root-factor count giving v(b_i) >= (19-i)t - 1;
  * t >= 1 is needed to force b_5,...,b_17 into 19 O;
  * the exact order-18 Hasse normalization identity;
  * the existing first-residue recurrence for mask J=15566 and its E=0.

Only the Python standard library is required.
"""
from math import comb
from fractions import Fraction
import json

P = 19
N = 20
M = 5
J = 15566


def vp(n: int, p: int) -> int:
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


rows = []
for i in range(M, 19):
    choose = comb(N, i)
    assert vp(choose, P) == 1
    factor_counts = [
        14 - k
        for k in (i - 6, i - 5)
        if 0 <= k <= 14
    ]
    root_factor_lower_bound = min(factor_counts)
    assert root_factor_lower_bound == 19 - i
    rows.append({
        "i": i,
        "binom_20_i": choose,
        "v19_binom": 1,
        "small_root_factor_lower_bound": root_factor_lower_bound,
        "v19_b_i_lower_bound_as_function_of_t":
            f"{19-i}*t - 1",
        "t_threshold_for_b_i_in_19O":
            str(Fraction(2, 19-i)),
    })

# To force every b_i, 5 <= i <= 17, into 19 O, require
# (19-i)t - 1 >= 1 for each i.  The strongest is i=17: t >= 1.
thresholds = [Fraction(2, 19-i) for i in range(M, 18)]
required_t = max(thresholds)
assert required_t == 1

# Exact Hasse-order-18 identity:
# C(j,18) C(20,j) = C(20,18) C(2,j-18).
hasse_identity = []
for j in range(18, 21):
    lhs = comb(j, 18) * comb(20, j)
    rhs = comb(20, 18) * comb(2, j - 18)
    assert lhs == rhs
    hasse_identity.append({"j": j, "lhs": lhs, "rhs": rhs})

# Reconstruct the p=19 first-residue recurrence for this mask.
b = {20: 1, 19: 18}  # b_20=1, b_19=-1 mod 19
for i in range(18, M-1, -1):
    if (J >> (i-M)) & 1:
        b[i] = (
            -sum(comb(20-i, j-i) * b.get(j, 0)
                 for j in range(i+1, 21))
        ) % P
    else:
        b[i] = 0

E = (
    -1 + sum((comb(20, i) // P) * b[i] for i in range(M, 19))
) % P
assert E == 0
assert b[17] == 18

# Conditional contradiction arithmetic (valid only if t >= 1):
A18 = comb(20, 18) // P
assert A18 == 10
conditional_b18 = pow(A18, -1, P)
assert conditional_b18 == 2
witness_branches = {
    str(y): (2*y-y*y) % P
    for y in (0, 1)
}
assert witness_branches == {"0": 0, "1": 1}
assert conditional_b18 not in witness_branches.values()

print(json.dumps({
    "status": "AUDIT ONLY: M=5 NOT CLOSED",
    "prime": P,
    "degree": N,
    "maximum_multiplicity": M,
    "coefficient_valuation_rows": rows,
    "minimum_t_needed_to_force_all_b5_to_b17_divisible_by_19":
        str(required_t),
    "root_fibre_only_supplies": "t > 0",
    "mask_J": J,
    "mask_b_i_mod_19": [[i, b[i]] for i in range(M, 19)],
    "mask_E_mod_19": E,
    "order18_hasse_identity": hasse_identity,
    "conditional_b18_from_E_if_t_ge_1": conditional_b18,
    "order18_witness_branches": witness_branches,
    "precise_gap":
        "No proof that the fourteen non-centroid roots lie in 19 O; "
        "they are only known to lie in the maximal ideal of a possibly "
        "ramified extension.",
}, indent=2, sort_keys=True))
