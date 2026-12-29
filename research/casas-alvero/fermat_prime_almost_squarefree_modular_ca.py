#!/usr/bin/env python3
"""Exact finite-field verifier for the degree-(p-1) geometric-sum model.

Uses only Python's standard library.  The proof of the all-prime classification
is in fermat_prime_almost_squarefree_modular_ca.md; this program is a
reproducibility/regression check, not the proof itself.
"""
from math import comb


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_factors(n: int) -> list[int]:
    factors: list[int] = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def primitive_root(p: int) -> int:
    factors = prime_factors(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // ell, p) != 1 for ell in factors):
            return g
    raise AssertionError(f"no primitive root found modulo {p}")


def v2(k: int) -> int:
    if k <= 0:
        raise ValueError("v2 is defined here only for positive integers")
    return (k & -k).bit_length() - 1


def poly_eval(coeffs: list[int], x: int, p: int) -> int:
    value = 0
    for coefficient in reversed(coeffs):
        value = (value * x + coefficient) % p
    return value


def hasse_eval(coeffs: list[int], k: int, x: int, p: int) -> int:
    """Evaluate sum_{j>=k} binom(j,k) coeffs[j] x^(j-k)."""
    value = 0
    for j in range(len(coeffs) - 1, k - 1, -1):
        value = (value * x + comb(j, k) * coeffs[j]) % p
    return value


def formula_eval(k: int, x: int, p: int) -> int:
    inv2 = pow(2, -1, p)
    left = pow(pow(x + 1, -1, p), k, p)
    right = pow(pow(x - 1, -1, p), k, p)
    sign = -1 if k % 2 else 1
    return sign * inv2 * (left + right) % p


def verify_prime(p: int) -> tuple[int, int, list[int]]:
    if not is_prime(p) or p == 2:
        raise ValueError(f"{p} is not an odd prime")

    n = p - 1
    s = v2(n)
    q = 1 << s
    odd_part = n // q

    # F_p(X) = X^2 + X^4 + ... + X^(p-1).
    coeffs = [0] * (n + 1)
    for exponent in range(2, n + 1, 2):
        coeffs[exponent] = 1

    roots = [x for x in range(p) if poly_eval(coeffs, x, p) == 0]
    expected_roots = [0] + [
        x for x in range(1, p) if x not in (1, p - 1)
    ]
    assert roots == expected_roots
    assert len(roots) == p - 2
    assert coeffs[2] == 1 and coeffs[n] == 1

    # Independently check the closed Hasse formula on all nonzero roots
    # and all proper orders for a small-prime regression range.
    if p <= 41:
        for x in roots:
            if x == 0:
                continue
            for k in range(1, n):
                assert hasse_eval(coeffs, k, x, p) == formula_eval(k, x, p), (
                    p, x, k
                )

    g = primitive_root(p)
    passed: list[int] = []
    missing: list[int] = []

    for k in range(1, n):
        if k % 2 == 1:
            witness = 0
            assert hasse_eval(coeffs, k, witness, p) == 0
            passed.append(k)
            continue

        nu = v2(k)
        if nu < s:
            # This t has exact order 2^(nu+1), hence t^k = -1.
            t = pow(g, odd_part * (1 << (s - nu - 1)), p)
            assert pow(t, k, p) == p - 1
            witness = (1 + t) * pow((1 - t) % p, -1, p) % p
            assert witness not in (0, 1, p - 1)
            assert poly_eval(coeffs, witness, p) == 0
            assert hasse_eval(coeffs, k, witness, p) == 0
            passed.append(k)
        else:
            # No t in F_p^* solves t^k = -1.
            assert k % q == 0
            assert all(pow(t, k, p) != p - 1 for t in range(1, p))
            # At 0 the Hasse derivative equals coeffs[k] = 1.
            assert hasse_eval(coeffs, k, 0, p) == 1
            if p <= 41:
                assert all(
                    hasse_eval(coeffs, k, x, p) != 0
                    for x in roots if x != 0
                )
            missing.append(k)

    expected_missing = list(range(q, n, q))
    assert missing == expected_missing
    assert len(missing) == odd_part - 1
    assert (not missing) == (n == q)
    return len(roots), len(passed), missing




def verify_two_term_family(p: int) -> tuple[int, bool]:
    """Check X^d + X^(2d), d=(p-1)/2, over F_p."""
    n = p - 1
    d = n // 2
    coeffs = [0] * (n + 1)
    coeffs[d] = coeffs[n] = 1
    roots = [x for x in range(p) if poly_eval(coeffs, x, p) == 0]
    expected = [0] + [
        x for x in range(1, p) if pow(x, d, p) == p - 1
    ]
    assert roots == expected
    assert len(roots) == d + 1

    is_ca = (d % 2 == 0)
    for k in range(1, n):
        if k != d:
            assert hasse_eval(coeffs, k, 0, p) == 0
        elif is_ca:
            witness = primitive_root(p)
            assert pow(witness, d, p) == p - 1
            assert hasse_eval(coeffs, k, witness, p) == 0
        else:
            assert hasse_eval(coeffs, k, 0, p) == 1
            assert all(
                hasse_eval(coeffs, k, x, p) == 2
                for x in roots if x != 0
            )
    return len(roots), is_ca


def verify_general_quotient_identity(p: int, d: int) -> None:
    """Check formula (5) for every nonzero root and proper Hasse order."""
    n = p - 1
    assert is_prime(p) and p > 2 and d > 0 and n % d == 0
    coeffs = [0] * (n + 1)
    for exponent in range(d, n + 1, d):
        coeffs[exponent] = 1
    roots = [x for x in range(1, p) if pow(x, d, p) != 1]
    mu_d = [z for z in range(1, p) if pow(z, d, p) == 1]
    assert len(mu_d) == d
    inv_d = pow(d, -1, p)

    for x in roots:
        for k in range(1, n):
            inverse_power_sum = sum(
                pow(pow((x - z) % p, -1, p), k, p) for z in mu_d
            ) % p
            predicted = ((-1) ** k * inv_d * inverse_power_sum) % p
            assert hasse_eval(coeffs, k, x, p) == predicted, (
                p, d, x, k
            )


def check_divisor_quotient_counterexample() -> None:
    """The tempting claim 'every G_(p,d) is CA' fails at (p,d)=(13,4)."""
    p, d, n, k = 13, 4, 12, 4
    coeffs = [0] * (n + 1)
    for exponent in range(d, n + 1, d):
        coeffs[exponent] = 1
    roots = [x for x in range(p) if poly_eval(coeffs, x, p) == 0]
    assert hasse_eval(coeffs, k, 0, p) == 1
    assert all(hasse_eval(coeffs, k, x, p) != 0 for x in roots if x != 0)



def verify_two_term_appell_profile(p: int) -> dict[int, tuple[bool, bool]]:
    """Return (zero-block witness, nonzero-block witness) at each Appell index."""
    assert is_prime(p) and p % 4 == 1 and p > 2
    n = p - 1
    d = n // 2
    coeffs = [0] * (n + 1)
    coeffs[d] = coeffs[n] = 1
    roots = [x for x in range(p) if poly_eval(coeffs, x, p) == 0]
    nonzero_roots = [x for x in roots if x != 0]
    result: dict[int, tuple[bool, bool]] = {}

    for k in range(1, n):
        app = [0] * (k + 1)
        app[k] = 1
        if k >= d:
            app[k - d] = comb(k, d) % p
        has_zero = poly_eval(app, 0, p) == 0
        has_nonzero = any(poly_eval(app, x, p) == 0 for x in nonzero_roots)
        expected_zero = (k != d)
        expected_nonzero = (
            k == d or (k > d and comb(k, d) % p == 1)
        )
        assert (has_zero, has_nonzero) == (
            expected_zero, expected_nonzero
        ), (p, d, k, has_zero, has_nonzero)
        result[k] = (has_zero, has_nonzero)
    return result

def run_extended_checks() -> None:
    print("two-term family: p, distinct_roots, CA")
    for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 73, 97, 193, 257]:
        roots, is_ca = verify_two_term_family(p)
        assert is_ca == (p % 4 == 1)
        print(f"{p}, {roots}, {is_ca}")

    for p, d in [(3, 1), (13, 4), (13, 6), (17, 4), (19, 3), (37, 6), (41, 10)]:
        verify_general_quotient_identity(p, d)
    for p in [5, 13, 17, 29, 37, 41, 73, 97, 193, 257]:
        verify_two_term_appell_profile(p)
    check_divisor_quotient_counterexample()
    print("general quotient identity and (p,d)=(13,4) obstruction: verified")


def main() -> None:
    primes = [
        3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41,
        73, 97, 193, 257,
    ]
    print("p, distinct_roots, witnessed_orders, missing_orders")
    for p in primes:
        root_count, witnessed, missing = verify_prime(p)
        print(f"{p}, {root_count}, {witnessed}, {missing}")
    run_extended_checks()


if __name__ == "__main__":
    main()
