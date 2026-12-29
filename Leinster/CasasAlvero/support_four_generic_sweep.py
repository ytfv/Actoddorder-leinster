#!/usr/bin/env python3
"""Degree-preserving modular exclusion of the degree-20 support-four generic branch.

For each support {1,s,t,u}, write
    P(X) = X^20 + A X + B X^s + C X^t + D X^u,
with 2 <= s < t < u <= 18. Normalize the order-1 witness to 1 and the
order-u witness to z != 0. The order-u equation gives
    D = -binom(20,u) z^(20-u).
The equations P(1)=D^[1]P(1)=P(z)=0 determine A,B,C by Cramer's rule.
After clearing the determinant Delta, the remaining order-s and order-t
witness conditions force two univariate resultants Rs(z), Rt(z) to vanish.

Computing these large resultants symbolically over ZZ is expensive. This
script reconstructs them over F_p by evaluation/interpolation:

* A maximum-weight matching in the Sylvester matrix gives a rigorous upper
  bound for the degree in z of each resultant.
* We evaluate the ordinary univariate resultants at D+1 consecutive z
  values where Delta(z) != 0, using exact arithmetic in F_p.
* Newton interpolation therefore recovers the entire resultant polynomial.
* If its degree reaches the matching bound, its degree is preserved from
  characteristic zero to F_p.
* For each irreducible factor phi of Delta, a second minimum-weight matching
  on the Sylvester matrix gives a rigorous lower bound for the phi-adic
  valuation of the resultant. The product W of the common guaranteed powers
  therefore divides both resultants over Q.
* After dividing both modular resultants by W, their gcd must be 1. The
  degree checks ensure that a nonconstant characteristic-zero common factor
  would survive modulo p, so this proves that the characteristic-zero gcd
  has no factor beyond the singular locus Delta=0.
* The existing singular analysis handles Delta=0; its only possible
  surviving endpoint is z=1, the coincident-witness branch.

The CSV is a reproducible certificate index. This is not a proof of the
unrestricted Casas-Alvero conjecture.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import math
import sys
from pathlib import Path

import sympy as sp

X, Z = sp.symbols("X Z")
DEFAULT_PRIME = 65521


def trim(poly: list[int], prime: int) -> list[int]:
    result = [coefficient % prime for coefficient in poly]
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result or [0]


def poly_eval(poly: list[int], value: int, prime: int) -> int:
    result = 0
    for coefficient in reversed(poly):
        result = (result * value + coefficient) % prime
    return result


def poly_add(left: list[int], right: list[int], prime: int) -> list[int]:
    result = [0] * max(len(left), len(right))
    for i, coefficient in enumerate(left):
        result[i] = (result[i] + coefficient) % prime
    for i, coefficient in enumerate(right):
        result[i] = (result[i] + coefficient) % prime
    return trim(result, prime)


def poly_sub(left: list[int], right: list[int], prime: int) -> list[int]:
    return poly_add(left, [(-coefficient) % prime for coefficient in right], prime)


def poly_mul(left: list[int], right: list[int], prime: int) -> list[int]:
    if left == [0] or right == [0]:
        return [0]
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if not a:
            continue
        for j, b in enumerate(right):
            if b:
                result[i + j] = (result[i + j] + a * b) % prime
    return trim(result, prime)


def poly_divrem(
    dividend: list[int], divisor: list[int], prime: int
) -> tuple[list[int], list[int]]:
    dividend = trim(dividend[:], prime)
    divisor = trim(divisor[:], prime)
    if divisor == [0]:
        raise ZeroDivisionError("polynomial division by zero")
    if len(dividend) < len(divisor):
        return [0], dividend
    quotient = [0] * (len(dividend) - len(divisor) + 1)
    inverse = pow(divisor[-1], -1, prime)
    while dividend != [0] and len(dividend) >= len(divisor):
        shift = len(dividend) - len(divisor)
        coefficient = dividend[-1] * inverse % prime
        quotient[shift] = coefficient
        for i, value in enumerate(divisor):
            dividend[i + shift] = (
                dividend[i + shift] - coefficient * value
            ) % prime
        dividend = trim(dividend, prime)
    return trim(quotient, prime), dividend


def poly_gcd(left: list[int], right: list[int], prime: int) -> list[int]:
    a = trim(left[:], prime)
    b = trim(right[:], prime)
    while b != [0]:
        _, remainder = poly_divrem(a, b, prime)
        a, b = b, remainder
    if a == [0]:
        return [0]
    inverse = pow(a[-1], -1, prime)
    return trim([(coefficient * inverse) % prime for coefficient in a], prime)


def poly_derivative(poly: list[int], prime: int) -> list[int]:
    if len(poly) <= 1:
        return [0]
    return trim(
        [(i * poly[i]) % prime for i in range(1, len(poly))],
        prime,
    )


def poly_div_exact(
    dividend: list[int], divisor: list[int], prime: int
) -> list[int]:
    quotient, remainder = poly_divrem(dividend, divisor, prime)
    if remainder != [0]:
        raise ArithmeticError("expected exact polynomial division")
    return quotient


def poly_resultant(left: list[int], right: list[int], prime: int) -> int:
    """Euclidean resultant over F_p, with the standard orientation sign."""
    a = trim(left[:], prime)
    b = trim(right[:], prime)
    if a == [0] or b == [0]:
        return 0
    m = len(a) - 1
    n = len(b) - 1
    if n == 0:
        return pow(b[0], m, prime)
    if m == 0:
        return pow(a[0], n, prime)
    if m < n:
        # Res(a,b) = (-1)^(m*n) Res(b,a) when the arguments are swapped.
        sign = -1 if (m * n) % 2 else 1
        return (sign * poly_resultant(b, a, prime)) % prime
    _, remainder = poly_divrem(a, b, prime)
    if remainder == [0]:
        return 0
    r = len(remainder) - 1
    sign = -1 if (m * n) % 2 else 1
    factor = pow(b[-1], m - r, prime)
    return (
        sign * factor * poly_resultant(b, remainder, prime)
    ) % prime


def maximum_weight_assignment(weights: list[list[int | None]]) -> int:
    """Maximum-weight perfect matching (Hungarian algorithm, O(n^3))."""
    n = len(weights)
    if n == 0 or any(len(row) != n for row in weights):
        raise ValueError("assignment matrix must be nonempty and square")
    finite = [weight for row in weights for weight in row if weight is not None]
    if not finite:
        raise ValueError("assignment matrix has no nonzero entries")
    maximum = max(finite)
    infinity = 10**15
    costs = [
        [infinity if weight is None else maximum - weight for weight in row]
        for row in weights
    ]

    u = [0] * (n + 1)
    v = [0] * (n + 1)
    matched_row = [0] * (n + 1)
    way = [0] * (n + 1)

    for row in range(1, n + 1):
        matched_row[0] = row
        minimum = [infinity] * (n + 1)
        used = [False] * (n + 1)
        column0 = 0
        while True:
            used[column0] = True
            row0 = matched_row[column0]
            delta = infinity
            column1 = 0
            for column in range(1, n + 1):
                if used[column]:
                    continue
                current = (
                    costs[row0 - 1][column - 1] - u[row0] - v[column]
                )
                if current < minimum[column]:
                    minimum[column] = current
                    way[column] = column0
                if minimum[column] < delta:
                    delta = minimum[column]
                    column1 = column
            if delta >= infinity // 2:
                raise ValueError("Sylvester matrix has no nonzero perfect matching")
            for column in range(n + 1):
                if used[column]:
                    u[matched_row[column]] += delta
                    v[column] -= delta
                else:
                    minimum[column] -= delta
            column0 = column1
            if matched_row[column0] == 0:
                break
        while True:
            column1 = way[column0]
            matched_row[column0] = matched_row[column1]
            column0 = column1
            if column0 == 0:
                break

    assignment = [-1] * n
    for column in range(1, n + 1):
        if matched_row[column]:
            assignment[matched_row[column] - 1] = column - 1
    if any(
        column < 0 or weights[row][column] is None
        for row, column in enumerate(assignment)
    ):
        raise ValueError("Sylvester matrix has no nonzero perfect matching")
    return sum(weights[row][column] for row, column in enumerate(assignment))


def sylvester_degree_bound(
    f_coeff_degrees: list[int],
    g_coeff_degrees: list[int],
) -> int:
    """Upper-bound z-degree of a Sylvester determinant by weighted matching.

    Coefficient degree lists are low-to-high in X. A zero coefficient is
    marked -1. The standard Sylvester matrix has deg(g) shifted rows of f
    and deg(f) shifted rows of g.
    """
    degree_f = len(f_coeff_degrees) - 1
    degree_g = len(g_coeff_degrees) - 1
    size = degree_f + degree_g
    weights: list[list[int | None]] = [
        [None] * size for _ in range(size)
    ]

    f_descending = list(reversed(f_coeff_degrees))
    g_descending = list(reversed(g_coeff_degrees))

    for shift in range(degree_g):
        for index, degree in enumerate(f_descending):
            if degree >= 0:
                weights[shift][shift + index] = degree

    for shift in range(degree_f):
        row = degree_g + shift
        for index, degree in enumerate(g_descending):
            if degree >= 0:
                weights[row][shift + index] = degree

    return maximum_weight_assignment(weights)


def phi_valuation(expression: sp.Expr, factor: sp.Poly) -> int | None:
    """Exact exponent of an irreducible factor in a Z-polynomial; None for 0."""
    polynomial = sp.Poly(expression, Z, domain=sp.ZZ)
    if polynomial.is_zero:
        return None
    exponent = 0
    while polynomial.rem(factor).is_zero:
        polynomial = polynomial.exquo(factor)
        exponent += 1
    return exponent


def sylvester_min_valuation(
    f_expression: sp.Expr,
    g_expression: sp.Expr,
    factor: sp.Poly,
) -> int:
    """Lower-bound factor valuation of a Sylvester determinant.

    Each determinant term is a product selected by a permutation. The
    minimum total valuation over perfect matchings is therefore a rigorous
    lower bound for the valuation of the determinant itself.
    """
    f = sp.Poly(f_expression, X, domain=sp.ZZ.poly_ring(Z))
    g = sp.Poly(g_expression, X, domain=sp.ZZ.poly_ring(Z))
    degree_f = f.degree()
    degree_g = g.degree()
    size = degree_f + degree_g
    weights: list[list[int | None]] = [[None] * size for _ in range(size)]

    f_values = [
        phi_valuation(f.nth(i).as_expr(), factor)
        for i in range(degree_f, -1, -1)
    ]
    g_values = [
        phi_valuation(g.nth(i).as_expr(), factor)
        for i in range(degree_g, -1, -1)
    ]

    for shift in range(degree_g):
        for index, value in enumerate(f_values):
            if value is not None:
                weights[shift][shift + index] = -value
    for shift in range(degree_f):
        row = degree_g + shift
        for index, value in enumerate(g_values):
            if value is not None:
                weights[row][shift + index] = -value

    return -maximum_weight_assignment(weights)


def forced_common_singular_factor(
    delta_expression: sp.Expr,
    f_expression: sp.Expr,
    g_expression: sp.Expr,
    h_expression: sp.Expr,
    k_expression: sp.Expr,
) -> tuple[sp.Expr, list[tuple[str, int, int, int]]]:
    """Build a factor known to divide both resultants over Q.

    For every irreducible factor phi of Delta, the Sylvester determinant
    valuation bounds give exponents e_s,e_t. Their minimum is a certified
    common exponent, so the product phi^min(e_s,e_t) divides both resultants.
    """
    _, factors = sp.factor_list(delta_expression, Z)
    forced = sp.Integer(1)
    details: list[tuple[str, int, int, int]] = []
    for factor_expression, _multiplicity in factors:
        factor = sp.Poly(factor_expression, Z, domain=sp.ZZ)
        if factor.degree() <= 0:
            continue
        e_s = sylvester_min_valuation(f_expression, g_expression, factor)
        e_t = sylvester_min_valuation(h_expression, k_expression, factor)
        common_exponent = min(e_s, e_t)
        if common_exponent <= 0:
            raise ArithmeticError(
                f"no positive common Sylvester valuation for {factor.as_expr()}"
            )
        forced *= factor_expression**common_exponent
        details.append((str(factor.as_expr()), e_s, e_t, common_exponent))
    return sp.expand(forced), details


def integer_polynomial_in_z(expression: sp.Expr) -> list[int]:
    polynomial = sp.Poly(expression, Z, domain=sp.ZZ)
    if polynomial.is_zero:
        return [0]
    return [int(polynomial.nth(i)) for i in range(polynomial.degree() + 1)]


def coefficient_arrays_in_z(
    expression: sp.Expr, prime: int
) -> tuple[list[list[int]], list[int]]:
    """Return low-to-high X coefficients, each as low-to-high z coefficients."""
    polynomial = sp.Poly(expression, X, domain=sp.ZZ.poly_ring(Z))
    arrays: list[list[int]] = []
    degrees: list[int] = []
    for power in range(polynomial.degree() + 1):
        coefficient = sp.Poly(polynomial.nth(power), Z, domain=sp.ZZ)
        if coefficient.is_zero:
            arrays.append([0])
            degrees.append(-1)
        else:
            coefficients = [
                int(coefficient.nth(i)) % prime
                for i in range(coefficient.degree() + 1)
            ]
            arrays.append(coefficients)
            degrees.append(coefficient.degree())
    return arrays, degrees


def find_nonzero_delta_block(
    delta: list[int], length: int, prime: int
) -> int:
    """Find consecutive interpolation points on which Delta never vanishes."""
    start = 0
    while start + length < prime:
        bad_point = None
        for point in range(start, start + length):
            if poly_eval(delta, point, prime) == 0:
                bad_point = point
                break
        if bad_point is None:
            return start
        start = bad_point + 1
    raise ArithmeticError("could not find a Delta-nonzero interpolation block")


def interpolate_consecutive(
    values: list[int], start: int, prime: int
) -> list[int]:
    """Recover a polynomial from consecutive values via Newton differences."""
    if len(values) < 1 or len(values) >= prime:
        raise ValueError("interpolation length must lie in [1,p-1]")
    differences = [value % prime for value in values]
    newton_coefficients: list[int] = []
    while differences:
        newton_coefficients.append(differences[0])
        differences = [
            (differences[i + 1] - differences[i]) % prime
            for i in range(len(differences) - 1)
        ]

    degree = len(values) - 1
    result = [0] * (degree + 1)
    basis = [1]  # binom(Z-start, 0)
    for k, coefficient in enumerate(newton_coefficients):
        for power, basis_coefficient in enumerate(basis):
            result[power] = (
                result[power] + coefficient * basis_coefficient
            ) % prime
        if k == degree:
            continue
        inverse = pow(k + 1, -1, prime)
        next_basis = [0] * (len(basis) + 1)
        shift = (-start - k) % prime
        for power, basis_coefficient in enumerate(basis):
            next_basis[power] = (
                next_basis[power] + basis_coefficient * shift * inverse
            ) % prime
            next_basis[power + 1] = (
                next_basis[power + 1] + basis_coefficient * inverse
            ) % prime
        basis = next_basis

    return trim(result, prime)


def interpolate_resultant(
    f_expression: sp.Expr,
    g_expression: sp.Expr,
    delta: list[int],
    prime: int,
) -> tuple[list[int], int, int]:
    """Compute the full resultant polynomial by degree-certified evaluation."""
    f_arrays, f_degrees = coefficient_arrays_in_z(f_expression, prime)
    g_arrays, g_degrees = coefficient_arrays_in_z(g_expression, prime)

    degree_f = len(f_arrays) - 1
    degree_g = len(g_arrays) - 1
    if f_degrees[-1] < 0 or g_degrees[-1] < 0:
        raise ArithmeticError("an input polynomial lost its leading X coefficient")

    bound = sylvester_degree_bound(f_degrees, g_degrees)
    if bound + 1 >= prime:
        raise ArithmeticError(
            f"resultant degree bound {bound} is too large for F_{prime}"
        )

    start = find_nonzero_delta_block(delta, bound + 1, prime)
    values: list[int] = []

    for point in range(start, start + bound + 1):
        if poly_eval(delta, point, prime) == 0:
            raise AssertionError("interpolation block unexpectedly meets Delta=0")

        f_numeric = [
            poly_eval(coefficient, point, prime) for coefficient in f_arrays
        ]
        g_numeric = [
            poly_eval(coefficient, point, prime) for coefficient in g_arrays
        ]

        if len(f_numeric) != degree_f + 1 or len(g_numeric) != degree_g + 1:
            raise AssertionError("unexpected Sylvester input degree")
        if f_numeric[-1] == 0 or g_numeric[-1] == 0:
            raise AssertionError("leading X coefficient vanished at sample point")

        values.append(poly_resultant(f_numeric, g_numeric, prime))

    resultant = interpolate_consecutive(values, start, prime)
    resultant_degree = len(resultant) - 1
    if resultant_degree != bound:
        raise ArithmeticError(
            f"resultant degree not preserved: degree={resultant_degree}, "
            f"Sylvester matching bound={bound}"
        )

    # One additional sample guards against an implementation error in
    # Newton interpolation; it is not used to determine the coefficients.
    check_point = start + bound + 1
    while poly_eval(delta, check_point, prime) == 0:
        check_point += 1
        if check_point >= prime:
            raise ArithmeticError("no extra Delta-nonzero check point")
    f_check = [
        poly_eval(coefficient, check_point, prime) for coefficient in f_arrays
    ]
    g_check = [
        poly_eval(coefficient, check_point, prime) for coefficient in g_arrays
    ]
    expected_check = poly_resultant(f_check, g_check, prime)
    if poly_eval(resultant, check_point, prime) != expected_check:
        raise ArithmeticError("Newton interpolation failed its extra-point check")

    return resultant, bound, start


def support_polynomials(
    s: int, t: int, u: int
) -> tuple[sp.Expr, sp.Expr, sp.Expr, sp.Expr]:
    """Return Delta, P0, Hs0, Ht0 for support {1,s,t,u}."""
    if not (2 <= s < t < u <= 18):
        raise ValueError(f"invalid support {(s, t, u)}")

    D = -math.comb(20, u) * Z ** (20 - u)
    matrix = sp.Matrix(
        [
            [1, 1, 1],
            [1, s, t],
            [Z, Z**s, Z**t],
        ]
    )
    right = sp.Matrix(
        [
            -1 - D,
            -20 - u * D,
            -Z**20 - D * Z**u,
        ]
    )
    delta = sp.expand(matrix.det())

    numerators: list[sp.Expr] = []
    for column in range(3):
        replaced = matrix.copy()
        replaced[:, column] = right
        numerators.append(sp.expand(replaced.det()))
    A0, B0, C0 = numerators

    P0 = sp.expand(
        delta * X**20 + A0 * X + B0 * X**s + C0 * X**t
        + D * delta * X**u
    )
    Hs0 = sp.expand(
        delta * math.comb(20, s) * X ** (20 - s)
        + B0
        + math.comb(t, s) * C0 * X ** (t - s)
        + math.comb(u, s) * D * delta * X ** (u - s)
    )
    Ht0 = sp.expand(
        delta * math.comb(20, t) * X ** (20 - t)
        + C0
        + math.comb(u, t) * D * delta * X ** (u - t)
    )
    return delta, P0, Hs0, Ht0


def certify_support(
    s: int, t: int, u: int, prime: int
) -> dict[str, object]:
    delta_expr, P0, Hs0, Ht0 = support_polynomials(s, t, u)
    delta_integer = integer_polynomial_in_z(delta_expr)
    delta_mod = trim(delta_integer, prime)
    delta_degree_integer = len(delta_integer) - 1
    if len(delta_mod) - 1 != delta_degree_integer:
        raise ArithmeticError("Delta lost degree modulo the chosen prime")

    rs, bound_s, start_s = interpolate_resultant(
        P0, Hs0, delta_mod, prime
    )
    rt, bound_t, start_t = interpolate_resultant(
        P0, Ht0, delta_mod, prime
    )

    # The common factor W is proved to divide both characteristic-zero
    # resultants: each irreducible phi|Delta contributes at least the
    # minimum Sylvester-determinant valuation computed above.
    forced_expression, valuation_details = forced_common_singular_factor(
        delta_expr, P0, Hs0, P0, Ht0
    )
    forced_integer = integer_polynomial_in_z(forced_expression)
    forced_mod = trim(forced_integer, prime)
    forced_degree = len(forced_integer) - 1
    if len(forced_mod) - 1 != forced_degree:
        raise ArithmeticError("forced common factor lost degree modulo p")

    quotient_s, remainder_s = poly_divrem(rs, forced_mod, prime)
    quotient_t, remainder_t = poly_divrem(rt, forced_mod, prime)
    if remainder_s != [0] or remainder_t != [0]:
        raise ArithmeticError(
            "Sylvester valuation factor does not divide both modular resultants"
        )
    expected_s_degree = bound_s - forced_degree
    expected_t_degree = bound_t - forced_degree
    if len(quotient_s) - 1 != expected_s_degree:
        raise ArithmeticError("first quotient lost degree modulo p")
    if len(quotient_t) - 1 != expected_t_degree:
        raise ArithmeticError("second quotient lost degree modulo p")

    residual_gcd = poly_gcd(quotient_s, quotient_t, prime)
    if residual_gcd != [1]:
        raise ArithmeticError(
            "resultants have a common factor beyond the singular locus: "
            f"quotient-gcd coefficients={residual_gcd}"
        )

    raw_gcd = poly_gcd(rs, rt, prime)
    valuation_text = ";".join(
        f"{factor}:{e_s}/{e_t}->{e_common}"
        for factor, e_s, e_t, e_common in valuation_details
    )
    return {
        "s": s,
        "t": t,
        "u": u,
        "prime": prime,
        "delta_degree": delta_degree_integer,
        "rs_bound": bound_s,
        "rs_degree": len(rs) - 1,
        "rt_bound": bound_t,
        "rt_degree": len(rt) - 1,
        "forced_factor_degree": forced_degree,
        "forced_factor_coefficients": ",".join(map(str, forced_mod)),
        "factor_valuation_data": valuation_text,
        "raw_gcd_degree": len(raw_gcd) - 1,
        "quotient_gcd_degree": len(residual_gcd) - 1,
        "sample_start_rs": start_s,
        "sample_start_rt": start_t,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime", type=int, default=DEFAULT_PRIME)
    parser.add_argument("--min-s", type=int, default=2)
    parser.add_argument("--max-s", type=int, default=17)
    parser.add_argument(
        "--support",
        action="append",
        default=[],
        help="optional exact support triple s,t,u; may be repeated",
    )
    args = parser.parse_args()

    if not sp.isprime(args.prime) or args.prime <= 20:
        raise ValueError("--prime must be prime and exceed 20")
    if not (2 <= args.min_s <= args.max_s <= 17):
        raise ValueError("--min-s and --max-s must satisfy 2 <= min <= max <= 17")

    if args.support:
        supports = []
        for item in args.support:
            parts = tuple(int(value) for value in item.split(","))
            if len(parts) != 3:
                raise ValueError(f"invalid --support {item!r}; expected s,t,u")
            supports.append(parts)
        if len(set(supports)) != len(supports):
            raise ValueError("duplicate --support argument")
    else:
        supports = [
            (s, t, u)
            for s in range(args.min_s, args.max_s + 1)
            for t in range(s + 1, 19)
            for u in range(t + 1, 19)
        ]

    writer = csv.DictWriter(
        sys.stdout,
        fieldnames=[
            "s", "t", "u", "prime", "delta_degree",
            "rs_bound", "rs_degree", "rt_bound", "rt_degree",
            "forced_factor_degree", "forced_factor_coefficients",
            "factor_valuation_data", "raw_gcd_degree", "quotient_gcd_degree",
            "sample_start_rs", "sample_start_rt", "status", "error",
        ],
        lineterminator="\n",
    )
    writer.writeheader()

    failures = 0
    for index, (s, t, u) in enumerate(supports, start=1):
        try:
            row = certify_support(s, t, u, args.prime)
            row["status"] = "PASS"
            row["error"] = ""
        except Exception as error:
            failures += 1
            row = {
                "s": s,
                "t": t,
                "u": u,
                "prime": args.prime,
                "status": "FAIL",
                "error": str(error).replace("\n", " "),
            }
            print(
                f"FAIL support {(s, t, u)}: {error}",
                file=sys.stderr,
                flush=True,
            )
        writer.writerow(row)
        if index % 20 == 0 or index == len(supports):
            print(
                f"processed {index}/{len(supports)} supports; failures={failures}",
                file=sys.stderr,
                flush=True,
            )

    if failures:
        print(
            f"FAIL: {failures} of {len(supports)} supports did not receive "
            "a generic-branch certificate",
            file=sys.stderr,
        )
        return 1

    expected = sum(math.comb(18 - s, 2) for s in range(args.min_s, args.max_s + 1))
    if not args.support and len(supports) != expected:
        raise AssertionError(f"enumerated {len(supports)} supports, expected {expected}")
    print(
        f"PASS: generic branch certified for {len(supports)} support(s) "
        f"over F_{args.prime}",
        file=sys.stderr,
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
