#!/usr/bin/env python3
"""Next pi-adic order for the four S1 C=0 boundary charts.

This audit expands h_2/19 and G=f(1)/19 through total degree three,
and expands the common degree-17 residual factor far enough to lift its
unit roots one further pi-adic digit. It excludes three of the four
valuation-two leading charts. The remaining mask-14 chart is explicitly
left open.
"""
from __future__ import annotations

from math import comb

from degree20_seven_S1_C0_mixed_lift_chart import exact_chart_census

P = 19
SUPPORT = (3, 4, 10, 12, 14, 15)
DIM = len(SUPPORT)
ZERO_EXP = (0,) * DIM
MAX_DEGREE = 3


def poly_add(left, right, multiplier=1):
    out = left.copy()
    for exponent, value in right.items():
        coefficient = (out.get(exponent, 0) + multiplier * value) % P
        if coefficient:
            out[exponent] = coefficient
        else:
            out.pop(exponent, None)
    return out


def poly_scale(poly, scalar):
    return {
        exponent: (coefficient * scalar) % P
        for exponent, coefficient in poly.items()
        if (coefficient * scalar) % P
    }


def poly_mul(left, right):
    out = {}
    for exp_left, coeff_left in left.items():
        for exp_right, coeff_right in right.items():
            exponent = tuple(
                x + y for x, y in zip(exp_left, exp_right)
            )
            if sum(exponent) <= MAX_DEGREE:
                value = (
                    out.get(exponent, 0) + coeff_left * coeff_right
                ) % P
                if value:
                    out[exponent] = value
                else:
                    out.pop(exponent, None)
    return out


def poly_pow(poly, exponent):
    result = {ZERO_EXP: 1}
    for _ in range(exponent):
        result = poly_mul(result, poly)
    return result


def homogeneous(poly, degree):
    return {
        exponent: coefficient
        for exponent, coefficient in poly.items()
        if sum(exponent) == degree
    }


def recurrence_coefficients():
    """Rebuild b_m from the six witness variables, truncated at degree 3."""
    coefficients = {0: {ZERO_EXP: 1}}
    for index, m in enumerate(SUPPORT):
        witness = {ZERO_EXP: 1}
        unit = tuple(int(i == index) for i in range(DIM))
        witness[unit] = 1
        current = {}
        for j, previous in coefficients.items():
            current = poly_add(
                current,
                poly_mul(previous, poly_pow(witness, m - j)),
                -comb(m, j),
            )
        coefficients[m] = current
    return coefficients


def hasse_over_19_taylor(coefficients, order):
    """Return H_order f(1)/19 modulo 19 through total degree three."""
    binomial = comb(20, order)
    assert binomial % P == 0
    weight = binomial // P
    result = {}
    for m, coefficient in coefficients.items():
        if m <= 20 - order:
            result = poly_add(
                result,
                poly_scale(coefficient, weight * comb(20 - order, m)),
            )
    return result


def centroid_over_19_taylor(coefficients):
    """Return G=f(1)/19 modulo 19 through total degree three."""
    result = {ZERO_EXP: -1}
    for m, coefficient in coefficients.items():
        if m:
            numerator = comb(20, m) - 20 * comb(19, m)
            assert numerator % P == 0
            result = poly_add(
                result,
                poly_scale(coefficient, numerator // P),
            )
    return result


def exact_center_hasse_constants():
    """Exact all-witnesses-at-1 values needed for the residual Z^2 term."""
    b = {0: 1}
    for m in SUPPORT:
        b[m] = -sum(
            comb(m, j) * value for j, value in b.items() if j < m
        )
    # The order-one witness theta_19=1 is part of S1 too. Its coefficient
    # is not among the six free displacement variables, but it contributes
    # to f(1) and must be restored for the exact centre constant.
    b[19] = -sum(
        comb(19, j) * value for j, value in b.items() if j < 19
    )

    h = {}
    for order in (2, 3, 4):
        h[order] = sum(
            comb(20, m) * comb(20 - m, order) * value
            for m, value in b.items()
            if 20 - m >= order
        )
        assert h[order] % P == 0

    h2_over_19 = h[2] // P
    h3_over_19 = h[3] // P
    h4_over_19 = h[4] // P
    c2_over_19 = (h[4] - h[3] + h[2]) // P

    f_at_1 = sum(comb(20, m) * value for m, value in b.items())
    assert f_at_1 % P == 0
    g_constant = f_at_1 // P

    return {
        "h2_over_19_mod_19": h2_over_19 % P,
        "h3_over_19_mod_19": h3_over_19 % P,
        "h4_over_19_mod_19": h4_over_19 % P,
        "c2_over_19_mod_19": c2_over_19 % P,
        "h2_over_19_exact": h2_over_19,
        "g_constant_exact": g_constant,
    }


def verify_taylor_data():
    """Assert exactly the jet coefficients used in the next-order argument."""
    coefficients = recurrence_coefficients()
    h2 = hasse_over_19_taylor(coefficients, 2)
    h3 = hasse_over_19_taylor(coefficients, 3)
    centroid = centroid_over_19_taylor(coefficients)

    h2_linear = homogeneous(h2, 1)
    h2_quadratic = homogeneous(h2, 2)
    h2_cubic = homogeneous(h2, 3)
    h3_linear = homogeneous(h3, 1)
    centroid_linear = homogeneous(centroid, 1)
    centroid_quadratic = homogeneous(centroid, 2)
    centroid_cubic = homogeneous(centroid, 3)

    unit = lambda index: tuple(int(i == index) for i in range(DIM))
    assert {
        index: h2_linear.get(unit(index), 0)
        for index in range(DIM)
    } == {0: 10, 1: 0, 2: 17, 3: 9, 4: 18, 5: 0}

    assert h2_quadratic.get((0, 2, 0, 0, 0, 0), 0) == 15
    assert h2_quadratic.get((0, 0, 0, 0, 0, 2), 0) == 7
    assert h2_quadratic.get((0, 1, 0, 0, 0, 1), 0) == 0
    assert h2_quadratic.get((1, 1, 0, 0, 0, 0), 0) == 8
    assert h2_quadratic.get((0, 0, 0, 0, 1, 1), 0) == 5
    assert h2_cubic.get((0, 3, 0, 0, 0, 0), 0) == 10

    assert {
        index: centroid_linear.get(unit(index), 0)
        for index in range(DIM)
    } == {0: 14, 1: 0, 2: 12, 3: 12, 4: 0, 5: 0}
    assert centroid_quadratic.get((0, 2, 0, 0, 0, 0), 0) == 8
    assert centroid_quadratic.get((0, 0, 0, 0, 0, 2), 0) == 1
    assert centroid_quadratic.get((1, 1, 0, 0, 0, 0), 0) == 3
    assert centroid_quadratic.get((0, 0, 0, 0, 1, 1), 0) == 17
    assert centroid_cubic.get((0, 3, 0, 0, 0, 0), 0) == 18

    # The Z-linear residual-factor coefficient is
    # (h_3-h_2)/19 = 1 + O(pi^2): its linear terms involve only
    # u_3,u_10,u_12,u_14, which are O(pi^2) on these charts.
    difference_linear = homogeneous(
        poly_add(h3, poly_scale(h2, -1)), 1
    )
    assert difference_linear.get(unit(1), 0) == 0
    assert difference_linear.get(unit(5), 0) == 0

    constants = exact_center_hasse_constants()
    assert constants["h2_over_19_mod_19"] == 0
    assert constants["h3_over_19_mod_19"] == 1
    assert constants["h4_over_19_mod_19"] == 11
    assert constants["c2_over_19_mod_19"] == 10
    assert constants["h2_over_19_exact"] == 122226935590
    assert constants["g_constant_exact"] == -53019368368
    return constants


def next_order_residual(epsilon, eta_over_b2, ratio_squared, ratio):
    """Compute delta-beta*gamma/(1+alpha), divided by B^3."""
    eps_a, eps_c, eps_d, eps_e = epsilon
    alpha = (
        10 * eps_a + 17 * eps_c + 9 * eps_d + 18 * eps_e
    ) % P
    beta = (14 * eps_a + 12 * eps_c + 12 * eps_d) % P
    alpha_plus_one = (1 + alpha) % P
    assert alpha_plus_one != 0

    inverse_three = pow(3, -1, P)
    b1_over_b2 = (eta_over_b2 - 10) * inverse_three % P
    f1_over_b2 = (
        eta_over_b2 - 10 * ratio_squared
    ) * inverse_three % P

    # Coefficients gamma = gamma_0 + gamma_1*r and
    # delta = delta_0 + delta_1*r after factoring out B^3.
    gamma_0 = (
        30 * b1_over_b2 + 8 * eps_a * eta_over_b2 + 10
    ) % P
    gamma_1 = (14 * f1_over_b2 + 5 * eps_e * eta_over_b2) % P
    delta_0 = (
        16 * b1_over_b2 + 3 * eps_a * eta_over_b2 + 18
    ) % P
    delta_1 = (2 * f1_over_b2 + 17 * eps_e * eta_over_b2) % P

    inverse_alpha_plus_one = pow(alpha_plus_one, -1, P)
    c0 = (
        delta_0 - beta * inverse_alpha_plus_one * gamma_0
    ) % P
    c1 = (
        delta_1 - beta * inverse_alpha_plus_one * gamma_1
    ) % P
    return (c0 + c1 * ratio) % P, (c0, c1)


def verify_next_order_charts():
    """Eliminate the first three charts; identify the last survivor."""
    _h2, charts = exact_chart_census()
    expected = [
        (1, (1, 0, 0, 0), 1, 17, "a"),
        (6, (0, 1, 1, 0), 1, 2, "c,d"),
        (11, (1, 1, 0, 1), P - 1, P - 1, "a,c,e"),
        (14, (0, 1, 1, 1), 0, 6, "c,d,e; F=0"),
    ]
    assert charts == expected, charts

    results = []
    for mask, epsilon, ratio_squared, eta_coeff, _label in expected:
        if ratio_squared == 1:
            residuals = []
            for ratio in (1, P - 1):
                value, coefficients = next_order_residual(
                    epsilon, eta_coeff, ratio_squared, ratio
                )
                residuals.append(value)
            assert all(value != 0 for value in residuals)
            results.append((mask, residuals))
        elif ratio_squared == P - 1:
            _value, coefficients = next_order_residual(
                epsilon, eta_coeff, ratio_squared, 0
            )
            assert coefficients == (16, 16)
            # c0+c1*r=0 forces r=-1, whose square is 1, not -1.
            forced_ratio = (
                -coefficients[0] * pow(coefficients[1], -1, P)
            ) % P
            assert forced_ratio == P - 1
            assert pow(forced_ratio, 2, P) != ratio_squared
            results.append((mask, "impossible for r^2=-1", coefficients))
        else:
            value, coefficients = next_order_residual(
                epsilon, eta_coeff, ratio_squared, 0
            )
            # F=0; terms containing its next lift are multiplied by F,
            # so the remaining scalar obstruction vanishes at this order.
            assert value == 0
            assert coefficients[0] == 0
            results.append((mask, "survives at this order", coefficients))

    return results


def main():
    constants = verify_taylor_data()
    results = verify_next_order_charts()
    print("S1 C=0 next-order chart audit: PASS")
    print("h_2/19 and f(1)/19 Taylor jets checked through total degree three.")
    print("Residual-factor coefficient: Z^2 coefficient is 10*pi + O(pi^2).")
    print("Exact baseline values:", constants)
    for result in results:
        print("chart:", result)
    print("Three of four leading charts are excluded at the next pi-adic order.")
    print("The mask-14 chart remains open; no full S1 exclusion is claimed.")


if __name__ == "__main__":
    main()
