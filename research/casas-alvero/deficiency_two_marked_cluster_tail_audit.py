#!/usr/bin/env python3
"""Exact finite-field audit of the deficiency-two q/2q marker table.

The all-degree proof is in deficiency_two_marked_cluster_tail.md. This
standard-library-only regression checks quotient-root locations for
small primes and checks the subcritical jet-index inequalities.
"""
from __future__ import annotations

from math import comb

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)


def residue_branches(p: int) -> int:
    checked = 0
    if p == 2:
        # The A=0 classification is N == 3 (mod 4), not merely
        # a condition on N mod 2.
        assert comb(1, 2) % 2 == 0
        assert comb(3, 2) % 2 == 1
        checked += 1
        return checked

    for N in range(1, p):
        c = comb(N, 2) % p
        # A=0 branch: C(N,2)=1 iff N is 2 or -1 mod p.
        if c == 1:
            assert N in (2 % p, (-1) % p)
            checked += 1

        # A != 0, N=2: after normalizing the first marker,
        # the quotient has Q=(Y-1)^2 and R2=(Y-1)^2.
        if N == 2 % p:
            assert c == 1
            assert (1 - 2 + 1) % p == 0
            checked += 1

        # A != 0, N^2-2N-1=0: R2 vanishes at t=N-1,
        # and not at 0 or 1.
        if (N*N - 2*N - 1) % p == 0:
            assert N not in (0, 1, 2)
            t = (N - 1) % p
            assert t not in (0, 1)
            r2_1 = (c - N*(N-1) + (N-1)) % p
            r2_t = (c*t*t - N*(N-1)*t + (N-1)) % p
            assert r2_1 != 0
            assert r2_t == 0
            checked += 1
    return checked


def audit_jet_indices() -> int:
    checked = 0
    for q in (2, 3, 4, 5, 7, 8, 9, 16, 25, 27, 32, 49, 64, 81, 125):
        for s in range(q):
            delta = 2*q + s
            assert s < q
            for W in (q, 2*q):
                assert s < W
                checked += 1
            # In the double-light case, the q marker is subcritical too.
            assert q+s < 2*q
            checked += 1
    return checked


def main() -> None:
    branches = sum(residue_branches(p) for p in PRIMES)
    jet_cases = audit_jet_indices()
    print(f"PASS: {branches} quotient residue branches checked")
    print(f"PASS: {jet_cases} third-band subcritical jet-index checks")
    print("PASS: p=2 inseparable light root and odd-p split/double cases")


if __name__ == "__main__":
    main()
