#!/usr/bin/env python3
"""Exact finite arithmetic certificate for the degree-20 M=5 p=19 lift.

The mathematical proof is in the accompanying
degree20_m5_p19_singleton_fibre_contradiction_20261229.md file.

This script checks every integer/binomial constant used in the valuation
argument, the Hasse normalization identity for order 18, and both possible
residue classes of the order-18 witness.  Standard library only.
"""
from math import comb
import json

P = 19
N = 20
M = 5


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
    assert vp(choose, P) == 1, (i, choose, vp(choose, P))
    quotient = choose // P

    # P(X)=prod_{j=1}^{14}(X-alpha_j), alpha_j in 19 O.
    # In X^5(X-1)P, a_i=c_(i-6)-c_(i-5); the least number
    # of small-root factors in either nonzero summand is 19-i.
    small_root_factors = []
    for k in (i - 6, i - 5):
        if 0 <= k <= 14:
            small_root_factors.append(14 - k)
    coefficient_valuation_lower_bound = min(small_root_factors)
    assert coefficient_valuation_lower_bound == 19 - i

    b_valuation_lower_bound = coefficient_valuation_lower_bound - 1
    if i <= 17:
        assert b_valuation_lower_bound >= 1
    else:
        assert i == 18 and b_valuation_lower_bound == 0

    rows.append({
        "i": i,
        "binom_20_i": choose,
        "v19_binom": 1,
        "binom_20_i_div_19": quotient,
        "v19_a_i_lower_bound": coefficient_valuation_lower_bound,
        "v19_b_i_lower_bound": b_valuation_lower_bound,
    })

# E = -1 + sum_{i=5}^{18} (binom(20,i)/19) b_i = 0.
# The terms i=5,...,17 vanish mod 19; the final coefficient is 10.
A18 = comb(20, 18) // 19
assert A18 == 10
b18_required = pow(A18, -1, P)
assert b18_required == 2

# Hasse order 18 identity:
# binom(j,18) binom(20,j) = binom(20,18) binom(2,j-18).
hasse_identity = []
for j in range(18, 21):
    lhs = comb(j, 18) * comb(20, j)
    rhs = comb(20, 18) * comb(2, j - 18)
    assert lhs == rhs
    hasse_identity.append({"j": j, "lhs": lhs, "rhs": rhs})

# The only root residues are 0 and 1.  From b18=2*y-y^2 these
# produce 0 and 1, neither the value 2 forced by the centroid equation.
witness_branches = []
for ybar in (0, 1):
    value = (2 * ybar - ybar * ybar) % P
    assert value in (0, 1)
    assert value != b18_required
    witness_branches.append({
        "y18_mod_19": ybar,
        "b18_mod_19_from_Hasse": value,
    })

print(json.dumps({
    "prime": P,
    "degree": N,
    "maximum_multiplicity": M,
    "coefficient_rows": rows,
    "A18_mod_19": A18,
    "b18_mod_19_from_f1": b18_required,
    "hasse_order_18_identity": hasse_identity,
    "witness_residue_branches": witness_branches,
    "result": "PASS: both possible witness residue classes contradict E",
}, indent=2, sort_keys=True))
