#!/usr/bin/env python3
"""Independent exact audit of the generic D-branch quotient-ring calculation.

All arithmetic is in F_19.  The degree-305 quotient is split only when a
leading coefficient in the X-Euclidean algorithm is not a unit.  This checks
the finite-field algebra recorded in degree20_six_support_checkpoint.md;
it does not by itself prove the preceding p-adic reductions are applicable.
"""
import sympy as sp

P = 19
d = sp.Symbol("d")


def poly(expr):
    return sp.Poly(expr, d, modulus=P)


def red(a, modulus):
    if not isinstance(a, sp.Poly):
        a = poly(a)
    return a.rem(modulus)


def radd(a, b, modulus):
    return red(a + b, modulus)


def rsub(a, b, modulus):
    return red(a - b, modulus)


def rmul(a, b, modulus):
    return red(a * b, modulus)


def rinv(a, modulus):
    return sp.invert(a, modulus)


def px_trim(values):
    values = values[:]
    while values and values[-1].is_zero:
        values.pop()
    return values


def px_reduce(values, modulus):
    return px_trim([red(value, modulus) for value in values])


def px_add(a, b, modulus, scale=1):
    out = [poly(0) for _ in range(max(len(a), len(b)))]
    for i, value in enumerate(a):
        out[i] = radd(out[i], value, modulus)
    for i, value in enumerate(b):
        out[i] = radd(out[i], red(scale * value, modulus), modulus)
    return px_trim(out)


def px_mul(a, b, modulus):
    if not a or not b:
        return []
    out = [poly(0) for _ in range(len(a) + len(b) - 1)]
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = radd(out[i + j], rmul(x, y, modulus), modulus)
    return px_trim(out)


def px_divrem_unit(a, b, modulus):
    a, b = px_reduce(a, modulus), px_reduce(b, modulus)
    if not b:
        raise ZeroDivisionError
    inverse = rinv(b[-1], modulus)
    remainder = a[:]
    quotient = [poly(0) for _ in range(max(0, len(a) - len(b) + 1))]
    while len(remainder) >= len(b):
        shift = len(remainder) - len(b)
        coefficient = rmul(remainder[-1], inverse, modulus)
        quotient[shift] = coefficient
        for j, value in enumerate(b):
            remainder[shift + j] = rsub(
                remainder[shift + j], rmul(coefficient, value, modulus), modulus
            )
        remainder = px_trim(remainder)
    return px_trim(quotient), remainder


def px_gcd_split(a, b, modulus):
    """Euclid over F_19[d]/(modulus), requesting a split at nonunit lcs."""
    a, b = px_reduce(a, modulus), px_reduce(b, modulus)
    iterations = 0
    while b:
        leading = b[-1]
        common = sp.gcd(leading, modulus).monic()
        if 0 < common.degree() < modulus.degree():
            other = modulus.quo(common).monic()
            return {"split": (common, other), "iterations": iterations}
        if common.degree() == modulus.degree():
            b = px_trim(b[:-1])
            continue
        _, remainder = px_divrem_unit(a, b, modulus)
        a, b = b, remainder
        iterations += 1

    if not a:
        return {"zero_gcd": True, "iterations": iterations}
    common = sp.gcd(a[-1], modulus).monic()
    if 0 < common.degree() < modulus.degree():
        other = modulus.quo(common).monic()
        return {"split": (common, other), "iterations": iterations}
    if common.degree() == modulus.degree():
        return {"zero_gcd": True, "iterations": iterations}
    inverse = rinv(a[-1], modulus)
    a = [rmul(value, inverse, modulus) for value in a]
    return {"gcd": a, "iterations": iterations}


def recursive_gcd(a, b, modulus):
    result = px_gcd_split(a, b, modulus)
    if "split" not in result:
        return result
    left_modulus, right_modulus = result["split"]
    return {
        "split_degrees": (left_modulus.degree(), right_modulus.degree()),
        "split_factor": left_modulus,
        "split_iterations": result["iterations"],
        "left": recursive_gcd(a, b, left_modulus),
        "right": recursive_gcd(a, b, right_modulus),
    }


def eval_x(coefficients, value, modulus):
    result = poly(0)
    for coefficient in reversed(coefficients):
        result = radd(rmul(result, value, modulus), coefficient, modulus)
    return result


def synthetic_divide(coefficients, root, modulus):
    coefficients = px_reduce(coefficients, modulus)
    degree = len(coefficients) - 1
    if degree < 1:
        raise ValueError("cannot divide a constant")
    quotient = [poly(0) for _ in range(degree)]
    quotient[degree - 1] = coefficients[degree]
    for i in range(degree - 1, 0, -1):
        quotient[i - 1] = radd(
            coefficients[i], rmul(root, quotient[i], modulus), modulus
        )
    remainder = radd(
        coefficients[0], rmul(root, quotient[0], modulus), modulus
    )
    return px_trim(quotient), remainder


def main():
    A = poly(4*d**19 + 2*d**17 + 17*d**3 + 13*d**2 + 2)
    B = poly(11*d**18 + 5*d**17 + 16*d**2 + 12*d + 13)
    N = -A
    assert sp.gcd(A, B).degree() == 1
    assert sp.gcd(A, B).monic() == poly(d - 1)

    R = poly(
        (2 + 4*d**2)*N.as_expr()**17*B.as_expr()
        + (5 + 11*d)*N.as_expr()**18
        + 16*N.as_expr()**3*B.as_expr()**15
        + 15*d*N.as_expr()**2*B.as_expr()**16
        + (13 + 12*d + 2*d**2)*N.as_expr()*B.as_expr()**17
        + (2 + 13*d**2)*B.as_expr()**18
    )
    repeated = sp.gcd(R, R.diff()).monic()
    radical = R.quo(repeated).monic()
    common_radical_B = sp.gcd(radical, B).monic()
    assert R.degree() == 327
    assert repeated.degree() == 21
    assert radical.degree() == 306
    assert common_radical_B == poly(d - 1)

    modulus = radical.quo(common_radical_B).monic()
    assert modulus.degree() == 305
    assert sp.gcd(modulus, modulus.diff()).degree() == 0
    assert sp.gcd(modulus, B).degree() == 0

    c = red(N * rinv(B, modulus), modulus)
    L = red(2 + 5*c + 4*d**2 + 11*c*d, modulus)
    C1 = red(2*d**2 + 15*c*d, modulus)
    C0 = red(2 + 13*c + 13*d**2 + 12*c*d, modulus)

    # P(X)=L X^17+15 X^3+c X^2+C1 X+C0.
    P_x = [C0, C1, c, poly(15)] + [poly(0)]*13 + [L]
    assert len(P_x) == 18
    assert eval_x(P_x, c, modulus).is_zero

    # All exceptional denominators and affine endpoint tests are units.
    P_minus_c = eval_x(P_x, red(-c, modulus), modulus)
    P_half_c = eval_x(P_x, red(pow(2, -1, P)*c, modulus), modulus)
    Pprime_c = red(17*L*c**16 + 47*c**2 + C1, modulus)
    unit_tests = {
        "d": poly(d),
        "N": N,
        "L": L,
        "P(0)": C0,
        "P(-c)": P_minus_c,
        "P(c/2)": P_half_c,
        "P'(c)": Pprime_c,
    }
    for name, value in unit_tests.items():
        assert sp.gcd(value, modulus).degree() == 0, name

    # Form P(2X-c) by Horner composition.
    Y = [red(-c, modulus), poly(2)]
    P_2x_minus_c = []
    for coefficient in reversed(P_x):
        P_2x_minus_c = px_add(
            px_mul(P_2x_minus_c, Y, modulus), [coefficient], modulus
        )
    assert eval_x(P_2x_minus_c, c, modulus).is_zero

    Pbar, rem_p = synthetic_divide(P_x, c, modulus)
    Qbar, rem_q = synthetic_divide(P_2x_minus_c, c, modulus)
    assert rem_p.is_zero and rem_q.is_zero
    assert len(Pbar) == 17 and len(Qbar) == 17

    gcd_tree = recursive_gcd(Pbar, Qbar, modulus)
    assert gcd_tree["split_degrees"] == (2, 303)
    assert gcd_tree["split_factor"] == poly(d**2 - 2*d + 3)
    assert gcd_tree["left"]["iterations"] == 7
    assert gcd_tree["right"]["iterations"] == 8
    for leaf in (gcd_tree["left"], gcd_tree["right"]):
        assert len(leaf["gcd"]) == 1
        assert leaf["gcd"][0] == poly(1)

    # The remaining quadratic condition cuts the modulus down to degree 17.
    quadratic = red(2*c**2 + 15*c*d + 2*d**2, modulus)
    F = sp.gcd(modulus, quadratic).monic()
    expected_F = [
        7, 2, 17, 8, 1, 4, 0, 18, 13,
        7, 15, 17, 8, 1, 4, 0, 18, 1
    ]
    assert F.degree() == 17
    assert [int(F.nth(i)) % P for i in range(18)] == expected_F
    assert red(c - d, F).is_zero

    Pprime_c_F = red(Pprime_c, F)
    assert sp.gcd(Pprime_c_F, F).degree() == 0
    final_cubic = poly(17 + 6*d + 13*d**2 + 2*d**3)
    assert sp.gcd(F, final_cubic).degree() == 0

    print("generic D quotient-ring audit: PASS")
    print("deg(R), deg(radical), deg(M): 327, 306, 305")
    print("Euclidean split: degrees 2 and 303; terminal X-gcds are units")
    print("terminal Euclidean iterations: 7 and 8")
    print("quadratic cut: degree-17 F; c=d modulo F")
    print("P'(c) is a unit modulo F; final cubic gcd is 1")


if __name__ == "__main__":
    main()
