#!/usr/bin/env python3
"""Exact finite audit of the prime-power binomial valuation identities.

The proof itself is all-size and appears in
prime_power_deficiency_two_cluster_obstruction.md.  This script is a
reproducibility check only; it is not used as a proof by extrapolation.
"""
from math import comb


def vp(n: int, p: int) -> int:
    if n == 0:
        raise ValueError("v_p(0) is infinite; this audit expects nonzero integers")
    n = abs(n)
    value = 0
    while n % p == 0:
        n //= p
        value += 1
    return value


def is_prime(p: int) -> bool:
    if p < 2:
        return False
    d = 2
    while d * d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def audit(max_q: int = 256, max_u: int = 40) -> tuple[int, int]:
    prime_cases = 0
    lower_bound_cases = 0
    for p in range(2, max_q + 1):
        if not is_prime(p):
            continue
        q = p
        while q <= max_q:
            for u in range(1, max_u + 1):
                prime_cases += 1
                b = vp(u, p)
                # Exact valuation and Lucas residue at the first q-index.
                c_q = comb(q * u, q)
                assert vp(c_q, p) == b, (p, q, u, vp(c_q, p), b)
                assert c_q % p == u % p, (p, q, u, c_q % p, u % p)

                # For every 1 <= s < q, v_p(C(q*u,s)) >= v_p(u)+1.
                for s in range(1, q):
                    lower_bound_cases += 1
                    c_s = comb(q * u, s)
                    assert vp(c_s, p) >= b + 1, (
                        p, q, u, s, vp(c_s, p), b + 1
                    )
            q *= p
    return prime_cases, lower_bound_cases


if __name__ == "__main__":
    pc, lc = audit()
    print(f"prime-power parameter cases checked: {pc}")
    print(f"lower-index binomial valuations checked: {lc}")
    print("all exact integer checks passed")
