#!/usr/bin/env python3
"""Exact fourth-order obstruction for the last S1 C=0 mixed-lift chart.

Arithmetic is in F_19[B]/(B^16+1), with pi-adic series through pi^4.
The remaining chart has a=0, c=d=e=Delta=pi^2*eta, and f either 0
or Delta. The unit witness b has b/pi=B+pi*B1+pi^2*B2+..., B^16=-1.
"""
from __future__ import annotations

from functools import lru_cache
from math import comb

from degree20_seven_S1_C0_mixed_lift_chart import exact_chart_census

P = 19
SUPPORT = (3, 4, 10, 12, 14, 15)
DIM = len(SUPPORT)
ZERO_EXP = (0,) * DIM
MAX_DEGREE = 5
SERIES_DEGREE = 4


def mp_add(left, right, multiplier=1):
    out = left.copy()
    for exponent, value in right.items():
        coefficient = (out.get(exponent, 0) + multiplier * value) % P
        if coefficient:
            out[exponent] = coefficient
        else:
            out.pop(exponent, None)
    return out


def mp_scale(poly, scalar):
    return {
        exponent: (value * scalar) % P
        for exponent, value in poly.items()
        if (value * scalar) % P
    }


def mp_mul(left, right):
    out = {}
    for exp_left, coeff_left in left.items():
        for exp_right, coeff_right in right.items():
            exponent = tuple(x + y for x, y in zip(exp_left, exp_right))
            if sum(exponent) > MAX_DEGREE:
                continue
            value = (out.get(exponent, 0) + coeff_left * coeff_right) % P
            if value:
                out[exponent] = value
            else:
                out.pop(exponent, None)
    return out


def mp_pow(poly, exponent):
    result = {ZERO_EXP: 1}
    for _ in range(exponent):
        result = mp_mul(result, poly)
    return result


def homogeneous(poly, degree):
    return {
        exponent: coefficient
        for exponent, coefficient in poly.items()
        if sum(exponent) == degree
    }


def reconstruct_b_coefficients():
    """Rebuild the six free support coefficients from the Hasse recurrence."""
    coefficients = {0: {ZERO_EXP: 1}}
    for index, m in enumerate(SUPPORT):
        theta = {ZERO_EXP: 1}
        unit = tuple(int(i == index) for i in range(DIM))
        theta[unit] = 1
        current = {}
        for j, previous in coefficients.items():
            current = mp_add(
                current,
                mp_mul(previous, mp_pow(theta, m - j)),
                -comb(m, j),
            )
        coefficients[m] = current
    return coefficients


def hasse_divided_by_19(coefficients, order):
    result = {}
    for m, polynomial in coefficients.items():
        if m > 20 - order:
            continue
        numerator = comb(20, m) * comb(20 - m, order)
        assert numerator % P == 0
        result = mp_add(result, mp_scale(polynomial, numerator // P))
    return result


def centroid_divided_by_19(coefficients):
    """Use the order-one witness equation to eliminate b_19 from f(1)/19."""
    result = {ZERO_EXP: -1}
    for m in SUPPORT:
        numerator = comb(20, m) - 20 * comb(19, m)
        assert numerator % P == 0
        result = mp_add(
            result,
            mp_scale(coefficients[m], numerator // P),
        )
    return result


@lru_cache(maxsize=1)
def recurrence_jets():
    """Return C_j=c_j/19 for g(1+T), and G=f(1)/19, modulo 19."""
    coefficients = reconstruct_b_coefficients()
    hasse = {
        order: hasse_divided_by_19(coefficients, order)
        for order in range(2, 7)
    }
    c_polynomials = {}
    for j in range(5):
        value = {}
        for order in range(2, j + 3):
            value = mp_add(
                value,
                hasse[order],
                (-1) ** (j + 2 - order),
            )
        c_polynomials[j] = value
    centroid = centroid_divided_by_19(coefficients)

    unit = lambda i: tuple(int(k == i) for k in range(DIM))
    h2 = hasse[2]
    assert [homogeneous(h2, 1).get(unit(i), 0) for i in range(DIM)] == [
        10, 0, 17, 9, 18, 0
    ]
    assert [homogeneous(centroid, 1).get(unit(i), 0) for i in range(DIM)] == [
        14, 0, 12, 12, 0, 0
    ]
    assert homogeneous(h2, 2).get((0, 2, 0, 0, 0, 0), 0) == 15
    assert homogeneous(h2, 2).get((0, 0, 0, 0, 0, 2), 0) == 7
    assert homogeneous(h2, 2).get((0, 1, 0, 0, 0, 1), 0) == 0
    assert homogeneous(h2, 2).get((1, 1, 0, 0, 0, 0), 0) == 8
    assert homogeneous(h2, 2).get((0, 0, 0, 0, 1, 1), 0) == 5
    assert homogeneous(h2, 3).get((0, 3, 0, 0, 0, 0), 0) == 10
    assert homogeneous(centroid, 2).get((0, 2, 0, 0, 0, 0), 0) == 8
    assert homogeneous(centroid, 2).get((0, 0, 0, 0, 0, 2), 0) == 1
    assert homogeneous(centroid, 2).get((1, 1, 0, 0, 0, 0), 0) == 3
    assert homogeneous(centroid, 2).get((0, 0, 0, 0, 1, 1), 0) == 17
    assert homogeneous(centroid, 3).get((0, 3, 0, 0, 0, 0), 0) == 18

    # c_1/19 has constant 1 and no linear b or f term; c_2/19 has
    # constant 10. These are exactly the residual-factor coefficients used.
    assert c_polynomials[1].get(ZERO_EXP, 0) == 1
    assert c_polynomials[1].get(unit(1), 0) == 0
    assert c_polynomials[1].get(unit(5), 0) == 0
    assert c_polynomials[2].get(ZERO_EXP, 0) == 10
    return c_polynomials, centroid


# R = F_19[B]/(B^16+1), represented by coefficients of degree < 16.
R_ZERO = (0,) * 16
R_ONE = (1,) + (0,) * 15
B = (0, 1) + (0,) * 14


def radd(left, right):
    return tuple((x + y) % P for x, y in zip(left, right))


def rneg(value):
    return tuple((-x) % P for x in value)


def rscale(value, scalar):
    return tuple((x * scalar) % P for x in value)


def rmul(left, right):
    raw = [0] * 31
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            raw[i + j] = (raw[i + j] + x * y) % P
    for degree in range(30, 15, -1):
        raw[degree - 16] = (raw[degree - 16] - raw[degree]) % P
    return tuple(raw[:16])


def rpow(value, exponent):
    result = R_ONE
    while exponent:
        if exponent & 1:
            result = rmul(result, value)
        value = rmul(value, value)
        exponent >>= 1
    return result


def s_add(left, right):
    return [radd(x, y) for x, y in zip(left, right)]


def s_scale(series, scalar):
    return [rscale(value, scalar) for value in series]


def s_mul(left, right):
    out = [R_ZERO] * (SERIES_DEGREE + 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            if i + j <= SERIES_DEGREE:
                out[i + j] = radd(out[i + j], rmul(x, y))
    return out


def s_shift(series, amount):
    out = [R_ZERO] * (SERIES_DEGREE + 1)
    for i, value in enumerate(series):
        new_degree = i + amount
        if 0 <= new_degree <= SERIES_DEGREE:
            out[new_degree] = radd(out[new_degree], value)
    return out


def s_pow(series, exponent):
    result = [R_ONE] + [R_ZERO] * SERIES_DEGREE
    for _ in range(exponent):
        result = s_mul(result, series)
    return result


def evaluate_multivariate(poly, variables):
    out = [R_ZERO] * (SERIES_DEGREE + 1)
    for exponent, coefficient in poly.items():
        term = [R_ONE] + [R_ZERO] * SERIES_DEGREE
        for variable, power in zip(variables, exponent):
            if power:
                term = s_mul(term, s_pow(variable, power))
        out = s_add(out, s_scale(term, coefficient))
    return out


def chart_variables(B1=R_ZERO, B2=R_ZERO, eta1=R_ZERO, eta2=R_ZERO, eps_f=0):
    """Return (a,b,c,d,e,f) for Delta=pi^2 eta and f=eps_f*Delta."""
    eta0 = rscale(rpow(B, 2), 6)
    delta = [R_ZERO, R_ZERO, eta0, eta1, eta2]
    b = [R_ZERO, B, B1, B2, R_ZERO]
    a = [R_ZERO] * (SERIES_DEGREE + 1)
    f = s_scale(delta, eps_f)
    return [a, b, delta, delta, delta, f]


def evaluate_residual(c_polynomials, variables, z_series):
    """Phi(Z)=Z^17+sum_{j=0}^4 pi^(j-1) C_j(u) Z^j mod pi^5."""
    result = s_pow(z_series, 17)
    for j in range(5):
        coefficient = evaluate_multivariate(c_polynomials[j], variables)
        term = s_mul(coefficient, s_pow(z_series, j))
        result = s_add(result, s_shift(term, j - 1))
    return result


def solve_last_chart(eps_f):
    """Solve the successive root lifts and evaluate the pi^4 centroid term."""
    c_polynomials, centroid_poly = recurrence_jets()
    eta0 = rscale(rpow(B, 2), 6)
    inverse_3 = pow(3, -1, P)
    inverse_7 = pow(7, -1, P)

    # Unit-root lift B1 from the coefficient of pi in Phi(B+pi B1+...).
    variables0 = chart_variables(eps_f=eps_f)
    z_unit0 = [B, R_ZERO, R_ZERO, R_ZERO, R_ZERO]
    phi0 = evaluate_residual(c_polynomials, variables0, z_unit0)
    B1 = rscale(phi0[1], -inverse_3)  # Phi_0'(B)=17 B^16+1=3.

    # Small-root lift eta1 from the coefficient of pi^2 in Phi(pi eta).
    variables_B1 = chart_variables(B1=B1, eps_f=eps_f)
    z_small0 = [R_ZERO, eta0, R_ZERO, R_ZERO, R_ZERO]
    small0 = evaluate_residual(c_polynomials, variables_B1, z_small0)
    eta1 = rscale(small0[2], -inverse_7)  # 1+alpha=7 on mask 14.

    # Unit-root lift B2: include the already-known B1 in Z=b/pi.
    variables_B1_eta1 = chart_variables(B1=B1, eta1=eta1, eps_f=eps_f)
    z_unit1 = [B, B1, R_ZERO, R_ZERO, R_ZERO]
    unit1 = evaluate_residual(c_polynomials, variables_B1_eta1, z_unit1)
    B2 = rscale(unit1[2], -inverse_3)

    # Small-root lift eta2: include eta1 in Z=pi*eta. The value depends
    # on eps_f, because f^2 first contributes at this pi-adic order.
    variables_known = chart_variables(
        B1=B1, B2=B2, eta1=eta1, eps_f=eps_f
    )
    z_small1 = [R_ZERO, eta0, eta1, R_ZERO, R_ZERO]
    small1 = evaluate_residual(c_polynomials, variables_known, z_small1)
    eta2 = rscale(small1[3], -inverse_7)

    # Verify the unit and small roots to the orders used in the calculation.
    variables_final = chart_variables(
        B1=B1, B2=B2, eta1=eta1, eta2=eta2, eps_f=eps_f
    )
    z_unit_final = [B, B1, B2, R_ZERO, R_ZERO]
    z_small_final = [R_ZERO, eta0, eta1, eta2, R_ZERO]
    unit_final = evaluate_residual(
        c_polynomials, variables_final, z_unit_final
    )
    small_final = evaluate_residual(
        c_polynomials, variables_final, z_small_final
    )
    assert unit_final[1] == R_ZERO and unit_final[2] == R_ZERO
    assert (
        small_final[1] == R_ZERO
        and small_final[2] == R_ZERO
        and small_final[3] == R_ZERO
    )

    centroid = evaluate_multivariate(centroid_poly, variables_final)
    assert all(centroid[i] == R_ZERO for i in range(4))
    expected = rscale(rpow(B, 4), 1 if eps_f == 0 else 12)
    assert centroid[4] == expected
    assert rmul(B, rpow(B, 15)) == rneg(R_ONE)  # B^16=-1, so B is a unit.

    return {
        "eps_f": eps_f,
        "B1": B1,
        "eta1": eta1,
        "B2": B2,
        "eta2": eta2,
        "centroid_pi4": centroid[4],
        "unit_root_residual": unit_final[1:3],
        "small_root_residual": small_final[1:4],
    }


def verify_fourth_order_obstruction():
    # Tie this final lift to the exact preceding first mixed-lift chart census.
    _, charts = exact_chart_census()
    assert charts == [
        (1, (1, 0, 0, 0), 1, 17, "a"),
        (6, (0, 1, 1, 0), 1, 2, "c,d"),
        (11, (1, 1, 0, 1), 18, 18, "a,c,e"),
        (14, (0, 1, 1, 1), 0, 6, "c,d,e; F=0"),
    ], charts
    zero_case = solve_last_chart(0)
    shared_high_root_case = solve_last_chart(1)
    assert zero_case["B1"] == rscale(rpow(B, 2), 5)
    assert zero_case["eta1"] == rscale(rpow(B, 3), 7)
    assert zero_case["B2"] == rscale(rpow(B, 3), 18)
    assert zero_case["eta2"] == rscale(rpow(B, 4), 7)
    assert shared_high_root_case["B1"] == zero_case["B1"]
    assert shared_high_root_case["eta1"] == zero_case["eta1"]
    assert shared_high_root_case["B2"] == zero_case["B2"]
    assert shared_high_root_case["eta2"] == rscale(rpow(B, 4), 5)
    assert zero_case["centroid_pi4"] == rpow(B, 4)
    assert shared_high_root_case["centroid_pi4"] == rscale(rpow(B, 4), 12)
    return zero_case, shared_high_root_case


def main():
    zero_case, shared_case = verify_fourth_order_obstruction()
    print("S1 C=0 mask-14 fourth-order audit: PASS")
    print("u_15=0:    B1=5B^2, eta1=7B^3, B2=-B^3, eta2=7B^4.")
    print("u_15=Delta: B1=5B^2, eta1=7B^3, B2=-B^3, eta2=5B^4.")
    print("centroid pi^4 coefficients: B^4 and 12B^4.")
    print("Both are nonzero since B^16=-1; mask 14 is impossible.")


if __name__ == "__main__":
    main()
