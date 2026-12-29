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


def main() -> None:
    tested = [check_parameter(u) for u in range(1, 1000, 36)]
    assert len(tested) == 28
    assert tested[0] == (78, 66, 39, 26)
    assert tested[-1] == (75894, 75882, 37947, 25298)

    print("PASS: 28 members of u = 1 (mod 36), 1 <= u < 1000.")
    print("PASS: exact 2-adic and 3-adic quotient congruences.")
    print("PASS: both two-term quotient Hasse-CA hypotheses.")
    print("PASS: common index k=6 and exact heavy-block mass M.")
    print("The infinite family is justified by the Lucas congruences in the note.")


if __name__ == "__main__":
    main()
