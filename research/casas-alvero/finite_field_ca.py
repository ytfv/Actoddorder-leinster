"""Exact Hasse-derivative tests for polynomials over prime fields.

Polynomials are tuples (a_0, ..., a_d), with coefficients in increasing
order, interpreted modulo the supplied prime p.

The gcd test is over F_p[X]. A nonconstant gcd is equivalent to a common
root over the algebraic closure, so this detects the Casas--Alvero property
without constructing finite extension fields.
"""

from __future__ import annotations

from math import comb, isqrt
from typing import Iterable

Poly = tuple[int, ...]


def _is_prime(p: int) -> bool:
    if p < 2:
        return False
    if p % 2 == 0:
        return p == 2
    for d in range(3, isqrt(p) + 1, 2):
        if p % d == 0:
            return False
    return True


def _trim(poly: Iterable[int], p: int) -> Poly:
    values = [int(a) % p for a in poly]
    while values and values[-1] == 0:
        values.pop()
    return tuple(values)


def _require_prime(p: int) -> None:
    if not _is_prime(p):
        raise ValueError(f"modulus must be prime, got {p}")


def degree(poly: Iterable[int], p: int) -> int:
    """Return the degree, or -1 for the zero polynomial."""
    _require_prime(p)
    return len(_trim(poly, p)) - 1


def hasse_derivative(poly: Iterable[int], order: int, p: int) -> Poly:
    r"""Return H_order(f), where f(X+T)=sum_i H_i(f)(X) T^i."""
    _require_prime(p)
    if order < 0:
        raise ValueError("Hasse derivative order must be nonnegative")
    f = _trim(poly, p)
    if order >= len(f):
        return ()
    out = [0] * (len(f) - order)
    for exponent in range(order, len(f)):
        out[exponent - order] = (comb(exponent, order) * f[exponent]) % p
    return _trim(out, p)


def _divmod_poly(dividend: Poly, divisor: Poly, p: int) -> tuple[Poly, Poly]:
    if not divisor:
        raise ZeroDivisionError("polynomial division by zero")
    remainder = list(dividend)
    quotient = [0] * max(0, len(dividend) - len(divisor) + 1)
    inverse_lead = pow(divisor[-1], -1, p)

    while remainder and len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        factor = (remainder[-1] * inverse_lead) % p
        quotient[shift] = factor
        for j, coefficient in enumerate(divisor):
            remainder[shift + j] = (remainder[shift + j] - factor * coefficient) % p
        while remainder and remainder[-1] == 0:
            remainder.pop()

    return _trim(quotient, p), tuple(remainder)


def polynomial_gcd(a: Iterable[int], b: Iterable[int], p: int) -> Poly:
    """Return the monic gcd in F_p[X]; gcd(f, 0) is the monic associate of f."""
    _require_prime(p)
    left, right = _trim(a, p), _trim(b, p)
    while right:
        _, remainder = _divmod_poly(left, right, p)
        left, right = right, remainder
    if not left:
        return ()
    inverse_lead = pow(left[-1], -1, p)
    return _trim((coefficient * inverse_lead for coefficient in left), p)


def has_common_root_over_algebraic_closure(
    a: Iterable[int], b: Iterable[int], p: int
) -> bool:
    """Whether a and b have a common root over the algebraic closure of F_p."""
    return degree(polynomial_gcd(a, b, p), p) > 0


def has_casas_alvero_property_over_algebraic_closure(
    poly: Iterable[int], p: int
) -> bool:
    """Check gcd(f, H_i(f)) != 1 for every 1 <= i < deg(f)."""
    _require_prime(p)
    f = _trim(poly, p)
    d = len(f) - 1
    if d < 1:
        raise ValueError("the polynomial must be nonconstant")
    for order in range(1, d):
        if not has_common_root_over_algebraic_closure(
            f, hasse_derivative(f, order, p), p
        ):
            return False
    return True


def binomial_row_mod(n: int, p: int) -> Poly:
    """Coefficients of (1+X)^n in F_p[X], in increasing order."""
    _require_prime(p)
    if n < 0:
        raise ValueError("n must be nonnegative")
    return tuple(comb(n, k) % p for k in range(n + 1))


def evaluate(poly: Iterable[int], x: int, p: int) -> int:
    """Evaluate a polynomial at x in F_p using Horner's rule."""
    _require_prime(p)
    result = 0
    for coefficient in reversed(_trim(poly, p)):
        result = (result * x + coefficient) % p
    return result


def degree_p_plus_one_counterexample(p: int) -> Poly:
    """Return X^(p+1)-X^p, the standard CA counterexample in characteristic p."""
    _require_prime(p)
    coefficients = [0] * (p + 2)
    coefficients[p] = -1
    coefficients[p + 1] = 1
    return _trim(coefficients, p)
