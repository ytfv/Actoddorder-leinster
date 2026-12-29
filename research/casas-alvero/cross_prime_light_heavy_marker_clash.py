#!/usr/bin/env python3
"""Exact Lucas-arithmetic audit for the cross-prime light/heavy marker clash.

This is a finite regression check of the infinite congruence family proved in
cross_prime_light_heavy_marker_clash.md. It does not search for CA polynomials
or establish the p-adic marked-contraction theorem.
"""
from math import comb


def lucas_binom(n: int, k: int, p: int) -> int:
    """Return binomial(n,k) modulo p using Lucas's theorem."""
    if n < 0 or k < 0 or k > n:
        return 0
    value = 1
    while n or k:
        ndigit, kdigit = n % p, k % p
        if kdigit > ndigit:
            return 0
        value = (value * comb(ndigit, kdigit)) % p
        n //= p
        k //= p
    return value


def check_two_term_quotient(m: int, d: int, p: int) -> None:
    """Check the hypotheses of the two-term Hasse-CA quotient criterion."""
    assert m > 2 * d, (m, d, p)
    assert d % p != 0, (m, d, p)
    assert lucas_binom(m, d, p) == 1, (m, d, p)


def check_parameter(u: int) -> tuple[int, int, int, int]:
    """Check one member n=78u, delta=12 of the quotient-profile family."""
    assert u >= 1 and u % 36 == 1

    n = 78 * u
    delta = 12
    maximum_multiplicity = n - delta

    # The exact prime powers of 2 and 3 in n are respectively 2 and 3.
    assert n % 4 == 2
    assert n % 3 == 0 and n % 9 != 0

    m2, m3 = n // 2, n // 3
    assert m2 % 4 == 3
    assert m3 % 9 == 8

    # The critical and lower-marker binomial coefficients.
    assert lucas_binom(m2, 3, 2) == 1
    assert lucas_binom(m3, 4, 3) == 1
    assert lucas_binom(m3, 2, 3) == 1

    # Both proposed quotients satisfy the exact two-term CA criterion.
    check_two_term_quotient(m2, 3, 2)
    check_two_term_quotient(m3, 4, 3)

    # Their marked complementary indices agree, and the 3-adic zero
    # residue block has exactly the total maximum-root multiplicity.
    assert 2 * 3 == 3 * 2 == 6 <= delta
    assert 2 < 4
    assert 3 * (m3 - 4) == maximum_multiplicity

    return n, maximum_multiplicity, m2, m3


def check_delta_nine_parameter(t: int) -> tuple[int, int, int, int]:
    """Check one member n=6t, delta=9 of the second profile-pair family."""
    assert t >= 1 and t % 36 == 25

    n = 6 * t
    delta = 9
    maximum_multiplicity = n - delta

    # The exact prime powers of 2 and 3 in n are respectively 2 and 3.
    assert n % 4 == 2
    assert n % 3 == 0 and n % 9 != 0

    m2, m3 = n // 2, n // 3
    assert m2 == 3 * t and m3 == 2 * t
    assert m2 % 4 == 3
    assert m3 % 9 == 5

    assert lucas_binom(m2, 3, 2) == 1
    assert lucas_binom(m3, 3, 3) == 1
    assert lucas_binom(m3, 2, 3) == 1

    check_two_term_quotient(m2, 3, 2)
    check_two_term_quotient(m3, 3, 3)

    assert 2 * 3 == 3 * 2 == 6 <= delta
    assert 2 < 3
    assert 3 * (m3 - 3) == maximum_multiplicity

    return n, maximum_multiplicity, m2, m3


def main() -> None:
    delta12 = [check_parameter(u) for u in range(1, 1000, 36)]
    assert len(delta12) == 28
    assert delta12[0] == (78, 66, 39, 26)
    assert delta12[-1] == (75894, 75882, 37947, 25298)

    delta9 = [check_delta_nine_parameter(t) for t in range(25, 1000, 36)]
    assert len(delta9) == 28
    assert delta9[0] == (150, 141, 75, 50)
    assert delta9[-1] == (5982, 5973, 2991, 1994)

    print("PASS: 28 members of the delta-12 family u = 1 (mod 36).")
    print("PASS: 28 members of the delta-9 family t = 25 (mod 36).")
    print("PASS: all exact prime-power and Lucas congruences.")
    print("PASS: both two-term quotient Hasse-CA hypotheses in each family.")
    print("PASS: common index k=6 and exact heavy-block mass M.")
    print("The infinite families are justified by Lucas's theorem in the note.")


if __name__ == "__main__":
    main()
