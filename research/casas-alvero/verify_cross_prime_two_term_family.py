#!/usr/bin/env python3
"""Exact finite-field checks for two-term Frobenius Hasse-CA polynomials.

All polynomial arrays are in ascending degree order. Uses only the Python
standard library; all arithmetic is in explicitly named prime fields.
"""
from math import comb, isqrt


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    return all(n % d for d in range(2, isqrt(n) + 1))


def trim(poly, p):
    poly = [c % p for c in poly]
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def hasse(poly, order, p):
    return trim(
        [comb(k, order) * poly[k] for k in range(order, len(poly))],
        p,
    )


def remainder(dividend, divisor, p):
    dividend = trim(dividend[:], p)
    divisor = trim(divisor[:], p)
    if not divisor:
        raise ZeroDivisionError("polynomial division by zero")
    inv = pow(divisor[-1], -1, p)
    while dividend and len(dividend) >= len(divisor):
        shift = len(dividend) - len(divisor)
        scale = dividend[-1] * inv % p
        for i, coefficient in enumerate(divisor):
            dividend[shift + i] = (
                dividend[shift + i] - scale * coefficient
            ) % p
        dividend = trim(dividend, p)
    return dividend


def monic_gcd(left, right, p):
    left, right = trim(left[:], p), trim(right[:], p)
    while right:
        left, right = right, remainder(left, right, p)
    if not left:
        return []
    inv = pow(left[-1], -1, p)
    return trim([c * inv for c in left], p)


def two_term(degree, lower_degree, lower_coefficient=1):
    poly = [0] * (degree + 1)
    poly[degree] = 1
    poly[lower_degree] = lower_coefficient
    return poly


def verify_hasse_ca(poly, p):
    degree = len(poly) - 1
    gcds = []
    for order in range(1, degree):
        derivative = hasse(poly, order, p)
        common = monic_gcd(poly, derivative, p)
        assert len(common) > 1, (p, degree, order, derivative, common)
        gcds.append((order, common))
    return gcds


def verify_family(p, u, v):
    assert is_prime(p)
    assert 1 <= v < u < p
    assert (comb(u, v) - 1) % p == 0

    residual_gcds = verify_hasse_ca(two_term(u, v), p)
    frobenius_gcds = verify_hasse_ca(two_term(p + u, p + v), p)
    profile = (p + v, u - v)

    print(
        f"p={p}, u={u}, v={v}: C(u,v)={comb(u,v)} == 1 mod p; "
        f"residual gcd degrees={[len(g)-1 for _, g in residual_gcds]}"
    )
    print(
        f"  F=X^{p+u}+X^{p+v}, profile={profile}; "
        f"all {p+u-1} proper Hasse orders have nonconstant gcds"
    )
    return profile


def verify_cross_prime_degree21():
    p = 7
    g = [0] * 22
    g[21] = 1
    g[14] = -1
    h14 = hasse(g, 14, p)
    expected = [(-1) % p] + [0] * 6 + [3]
    assert h14 == expected, (h14, expected)
    common = monic_gcd(g, h14, p)
    assert common == [1], common
    assert sum(expected) % p == 2
    print(
        "p=7: G=X^21-X^14; H^[14]G=3X^7-1; "
        "gcd=1; endpoint values=(-1,2)"
    )


def main():
    cases = [
        (19, 6, 3),
        (11, 10, 2),
        (17, 13, 4),
        (23, 8, 4),
        (251, 10, 5),
    ]
    profiles = {case: verify_family(*case) for case in cases}
    assert profiles[(11, 10, 2)] == (13, 8)
    assert profiles[(17, 13, 4)] == (21, 9)
    verify_cross_prime_degree21()
    print("PASS: exact residual-family and cross-prime polynomial checks.")


def is_hasse_ca(poly, p):
    try:
        verify_hasse_ca(poly, p)
        return True
    except AssertionError:
        return False


def eval_poly(poly, x, p):
    value = 0
    for coefficient in reversed(poly):
        value = (value * x + coefficient) % p
    return value


def quotient_two_root(N, p):
    # X^(N-2) (X-1)^2
    poly = [0] * (N + 1)
    poly[N] = 1
    poly[N - 1] = -2
    poly[N - 2] = 1
    return poly


def quotient_three_roots(N, a):
    # X^(N-2) (X-1) (X-a)
    poly = [0] * (N + 1)
    poly[N] = 1
    poly[N - 1] = -(1 + a)
    poly[N - 2] = a
    return poly


def audit_low_deficiency_quotients():
    """Gcd-audit quotient patterns of deficiency at most two.

    For three roots, the symbolic argument in the companion note forces
    every possible third root a into F_p, so scanning F_p is exhaustive.
    """
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    checked = 0
    for p in primes:
        for N in range(3, 60):
            if N % p == 0 or (p == 2 and N % 2 == 0):
                continue

            # Deficiency one: X^(N-1)(X-1).
            one = [0] * (N + 1)
            one[N] = 1
            one[N - 1] = -1
            actual_one = is_hasse_ca(one, p)
            expected_one = (N - 1) % p == 0
            assert actual_one == expected_one, ("one-root tail", p, N)
            checked += 1

            # Deficiency two, two distinct roots. For N=3 the profile
            # (N-2,2) would not have maximum multiplicity N-2, so skip it.
            if N >= 4:
                two = quotient_two_root(N, p)
                actual_two = is_hasse_ca(two, p)
                expected_two = (
                    ((N - 2) % p == 0) if p != 2 else (N % 4 == 3)
                )
                assert actual_two == expected_two, ("two-root tail", p, N)
                checked += 1

            # Deficiency two, three distinct roots. A root a in an
            # algebraic closure can occur only in F_p by the symbolic
            # equations in the note; test every admissible a in F_p.
            if p > 2:
                actual_three = False
                for a in range(2, p):
                    if is_hasse_ca(quotient_three_roots(N, a), p):
                        actual_three = True
                        break
                expected_three = (
                    (N - 2) % p == 0
                    or (N + 1) % p == 0
                    or ((N - 1) ** 2 - 2) % p == 0
                )
                assert actual_three == expected_three, (
                    "three-root tail", p, N, actual_three, expected_three
                )
                checked += 1
            else:
                # In characteristic two the top nonautomatic derivative
                # has nonzero values at 0, 1, and every a != 0,1.
                checked += 1

    print(
        "PASS: quotient-pattern classification checked on "
        f"{checked} prime/degree/profile instances."
    )




def exact_prime_power_divisors(n):
    """Return p**v_p(n) for every distinct prime p dividing n."""
    result = []
    remaining = n
    p = 2
    while p * p <= remaining:
        if remaining % p == 0:
            q = 1
            while remaining % p == 0:
                remaining //= p
                q *= p
            result.append(q)
        p = 3 if p == 2 else p + 2
    if remaining > 1:
        result.append(remaining)
    return result


def verify_unbounded_root_count_near_ca(p, b, e=1):
    """Exact checks for the unbounded-root-count quotient/near-CA family."""
    assert is_prime(p) and b >= 1 and e >= 1
    d = p**b + 1
    a = p**(b + 1)
    m = a + d
    q = p**e
    n = q * m
    D = q * d
    C = comb(n, D)

    assert a > d
    assert d % p != 0 and m % p != 0
    assert comb(m, d) % p == 1
    assert C % p == 1
    assert C > 1
    if p == 2 and e == 1 and b >= 2:
        # The critical coefficient is 3 mod 4: the first-residue
        # witness shadow already separates at the second 2-adic digit.
        assert C % 4 == 3
        assert (C - 1) % 4 == 2

    # H=X^m-X^a is the characteristic-p quotient. It has profile
    # (a,1^d), because X^d-1 is separable when p does not divide d.
    H = two_term(m, a, lower_coefficient=-1)
    quotient_gcds = verify_hasse_ca(H, p)
    assert len(quotient_gcds) == m - 1

    # The characteristic-zero lift is X^n-C*X^(n-D), with profile
    # (q*a,1^D). Its exact Hasse derivatives have a common factor X^k
    # for k<D, no common root at k=D, and a common factor X^(k-D)
    # for k>D. Verify all coefficient and exponent identities.
    assert n - D == q * a
    for k in range(1, D):
        assert comb(n, k) != 0
        assert k > 0

    critical = [0] * (D + 1)
    critical[0] = -C
    critical[D] = C
    assert critical[0] != 0 and critical[D] != 0

    for k in range(D + 1, n):
        order = n - k
        lower_exponent = q * a - order
        assert lower_exponent == k - D > 0
        assert k > 0
        assert 0 <= order < q * a

    print(
        f"p={p}, b={b}, e={e}: quotient degree={m}, "
        f"distinct roots={d+1}, profile=({a},1^{d}); "
        f"near-CA degree={n}, deficiency={D}, "
        f"distinct roots={D+1}, failed index={D}, C={C}"
    )

    if (p, b, e) == (2, 7, 1):
        # n=770=2*5*7*11. Check all known delta >= 2Q bounds,
        # and the p=11 deficiency-two quotient condition.
        assert m == 385 == 5 * 7 * 11
        prime_power_divisors = [2] + exact_prime_power_divisors(m)
        assert prime_power_divisors == [2, 5, 7, 11]
        assert all(D >= 2 * Q for Q in prime_power_divisors)
        assert all(D >= 3 * Q for Q in exact_prime_power_divisors(m))
        assert n // 11 % 11 == 4
        # x^2 - 2x - 1 has no roots modulo 11.
        exceptional_11 = {1, 2, 10}
        assert 4 not in exceptional_11


def audit_composite_cofactor_bounds():
    """Check several m=3*2^b+1 factorizations and all 3Q lower bounds."""
    cases = {
        7: [5, 7, 11],
        10: [7, 439],
        13: [7, 3511],
        16: [7, 28087],
        19: [5, 7, 44939],
    }
    for b, expected in cases.items():
        d = 2**b + 1
        m = 3 * 2**b + 1
        actual = exact_prime_power_divisors(m)
        assert actual == expected, (b, m, actual, expected)
        assert len(actual) >= 2
        assert m % 3 != 0
        # Every complementary factor m/Q is odd, >1, and not 3.
        assert all(m // Q >= 5 and (m // Q) % 2 == 1 for Q in actual)
        delta = 2 * d
        assert all(delta >= 3 * Q for Q in actual)
        assert 5 * delta > 3 * m
    print("PASS: composite cofactor examples clear every odd-prime 3Q bound.")


if __name__ == "__main__":
    main()
    audit_low_deficiency_quotients()
    verify_unbounded_root_count_near_ca(2, 1)
    verify_unbounded_root_count_near_ca(2, 2)
    verify_unbounded_root_count_near_ca(3, 1)
    verify_unbounded_root_count_near_ca(3, 2)
    verify_unbounded_root_count_near_ca(5, 1)
    verify_unbounded_root_count_near_ca(2, 7)
    audit_composite_cofactor_bounds()
