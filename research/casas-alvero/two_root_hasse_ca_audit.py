#!/usr/bin/env python3
"""Exact finite audit for two-root Hasse--Casas--Alvero quotients.

For G(X)=X^(N-s) (X-1)^s over F_p, compute H_{N-k}G at 0 and
1 by literal coefficient extraction from G(x+T). Compare the resulting
two-root CA test against disjoint base-p digit support and the equivalent
digit-submask description of s inside N.

No floating point or symbolic algebra package is used.
"""
from __future__ import annotations

from math import comb

PRIMES = (2, 3, 5, 7, 11, 13)


def base_p_digits(value: int, p: int) -> list[int]:
    digits: list[int] = []
    while value:
        digits.append(value % p)
        value //= p
    return digits or [0]


def endpoint_taylor_coefficients(N: int, s: int) -> tuple[list[int], list[int]]:
    """Coefficients of G(T) and G(1+T), in ascending T-degree order."""
    heavy, light = N - s, s
    at_zero = [0] * (N + 1)
    # G(T) = T^(N-s) (T-1)^s.
    for i in range(light + 1):
        at_zero[heavy + i] = (-1) ** (light - i) * comb(light, i)
    # G(1+T) = (1+T)^(N-s) T^s.
    at_one = [0] * (N + 1)
    for j in range(heavy + 1):
        at_one[light + j] = comb(heavy, j)
    return at_zero, at_one


def digit_conditions(N: int, s: int, p: int) -> tuple[bool, bool]:
    heavy = N - s
    nd = base_p_digits(N, p)
    sd = base_p_digits(s, p)
    hd = base_p_digits(heavy, p)
    width = max(len(nd), len(sd), len(hd))
    nd += [0] * (width - len(nd))
    sd += [0] * (width - len(sd))
    hd += [0] * (width - len(hd))
    disjoint = all(not (sd[j] and hd[j]) for j in range(width))
    digit_submask = all(
        sd[j] + hd[j] == nd[j] and sd[j] in (0, nd[j])
        and hd[j] in (0, nd[j])
        for j in range(width)
    )
    return disjoint, digit_submask


def audit_case(p: int, N: int, s: int) -> None:
    at_zero, at_one = endpoint_taylor_coefficients(N, s)
    heavy, light = N - s, s

    # H_{N-k}G(x) is the coefficient of T^(N-k) in G(x+T).
    # As the only roots of G are 0 and 1, every proper Hasse derivative
    # has a common root with G iff at least one endpoint value is zero.
    is_ca = True
    forced_overlap = False
    for k in range(1, N):
        degree = N - k
        value_zero = at_zero[degree] % p
        value_one = at_one[degree] % p

        formula_zero = (
            ((-1) ** k) * comb(light, k) if k <= light else 0
        ) % p
        formula_one = (comb(heavy, k) if k <= heavy else 0) % p
        assert value_zero == formula_zero, (
            "Hasse value at 0 mismatch", p, N, s, k, value_zero, formula_zero
        )
        assert value_one == formula_one, (
            "Hasse value at 1 mismatch", p, N, s, k, value_one, formula_one
        )

        if value_zero != 0 and value_one != 0:
            is_ca = False

        # Marked-witness implication: nonzero derivative value at one
        # endpoint forces the common-root witness to be the other endpoint.
        force_one = comb(light, k) % p != 0
        force_zero = comb(heavy, k) % p != 0
        forced_overlap |= force_one and force_zero
        if force_one:
            assert value_zero != 0
            if is_ca:
                assert value_one == 0
        if force_zero:
            assert value_one != 0
            if is_ca:
                assert value_zero == 0

    disjoint, digit_submask = digit_conditions(N, s, p)
    assert is_ca == (not forced_overlap)
    assert is_ca == disjoint == digit_submask, (
        "classification mismatch", p, N, s, is_ca, disjoint, digit_submask
    )
    if is_ca and N % p:
        assert min(s, N - s) >= N % p


def main() -> None:
    cases = 0
    for p in PRIMES:
        for N in range(2, 100):
            if N % p == 0:
                continue
            for s in range(1, N):
                audit_case(p, N, s)
                cases += 1

    # Non-deficiency-one examples covered by the theorem.
    audit_case(2, 7, 2)
    audit_case(3, 5, 2)

    # "No carries" is too weak: 1 + 1 = 2 in base 3 has no carry,
    # but the two digit supports overlap and H_1(X(X-1))(0),(1) are nonzero.
    p, N, s = 3, 2, 1
    at_zero, at_one = endpoint_taylor_coefficients(N, s)
    assert (at_zero[N - 1] % p, at_one[N - 1] % p) == (2, 1)
    disjoint, _ = digit_conditions(N, s, p)
    assert not disjoint

    print(f"PASS: {cases} exact (p,N,s) cases")
    print("PASS: marked endpoint-forcing checks at every quotient index")
    print("PASS: non-deficiency-one examples (p,N,s)=(2,7,2),(3,5,2)")
    print("PASS: two-root quotient multiplicities >= the units digit N mod p")
    print("PASS: rejected no-carry counterexample (p,N,s)=(3,2,1)")


if __name__ == "__main__":
    main()
