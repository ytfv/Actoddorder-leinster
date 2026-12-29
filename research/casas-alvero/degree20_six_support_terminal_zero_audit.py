#!/usr/bin/env python3
"""Independent exact audit of the terminal-zero H3-unit branches in degree 20.

Cases:
  A: support (2,4,10,12,18,19)
  B: support (3,4,10,13,18,19)

The script reconstructs G=f(1)/19 and A_k=H_k(f)(1)/19 from the
triangular coefficient recurrence, builds F_19^4 with a Rabin check,
enumerates the normalized mu_16 residue tuples, and checks the
second-order centroid obstruction after the simple-root correction.

This certifies the finite-field/Taylor calculation conditional on the
separate Newton-polygon lemma forcing X_5=0 in the terminal-zero branch.
It does not by itself prove that valuation lemma or the full degree-20 case.
Only the Python standard library is used.
"""

from __future__ import annotations

from itertools import product
from math import comb

P = 19
DEG = 4
FIELD_ORDER = P**DEG
MOD_ASC = (18, 0, 13, 0)  # X^4 + 13 X^2 + 18, ascending coefficients
ZERO = (0,) * DEG
ONE = (1,) + (0,) * (DEG - 1)


# ---------------------------------------------------------------------------
# Small polynomials over F_19, for the Rabin irreducibility certificate.
# ---------------------------------------------------------------------------

def trim_poly(a: list[int]) -> list[int]:
    a = [x % P for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def add_poly(a: list[int], b: list[int]) -> list[int]:
    return trim_poly([
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ])


def neg_poly(a: list[int]) -> list[int]:
    return trim_poly([-x for x in a])


def sub_poly(a: list[int], b: list[int]) -> list[int]:
    return add_poly(a, neg_poly(b))


def mul_poly(a: list[int], b: list[int]) -> list[int]:
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return trim_poly(out)


def divmod_poly(a: list[int], b: list[int]) -> tuple[list[int], list[int]]:
    a = trim_poly(a[:])
    b = trim_poly(b[:])
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
    quotient = [0] * max(0, len(a) - len(b) + 1)
    inverse_lc = pow(b[-1], -1, P)
    while len(a) >= len(b):
        shift = len(a) - len(b)
        factor = a[-1] * inverse_lc % P
        quotient[shift] = factor
        for i, value in enumerate(b):
            a[shift + i] = (a[shift + i] - factor * value) % P
        a = trim_poly(a)
    return trim_poly(quotient), a


def gcd_poly(a: list[int], b: list[int]) -> list[int]:
    a, b = trim_poly(a), trim_poly(b)
    while b:
        _, remainder = divmod_poly(a, b)
        a, b = b, remainder
    if not a:
        return []
    inverse_lc = pow(a[-1], -1, P)
    return trim_poly([x * inverse_lc for x in a])


def powmod_poly(a: list[int], exponent: int, modulus: list[int]) -> list[int]:
    out = [1]
    a = divmod_poly(a, modulus)[1]
    while exponent:
        if exponent & 1:
            out = divmod_poly(mul_poly(out, a), modulus)[1]
        a = divmod_poly(mul_poly(a, a), modulus)[1]
        exponent >>= 1
    return trim_poly(out)


def verify_field_modulus() -> None:
    modulus = list(MOD_ASC) + [1]
    x = [0, 1]
    assert powmod_poly(x, FIELD_ORDER, modulus) == divmod_poly(x, modulus)[1]
    # Rabin: degree 4 has prime divisor 2, so gcd(q, X^(19^2)-X)=1
    # together with X^(19^4)=X certifies irreducibility.
    assert gcd_poly(
        modulus, sub_poly(powmod_poly(x, P**2, modulus), x)
    ) == [1]


# ---------------------------------------------------------------------------
# Arithmetic in K = F_19[X]/(X^4 + 13 X^2 + 18).
# ---------------------------------------------------------------------------

def fadd(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((x + y) % P for x, y in zip(a, b))


def fneg(a: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((-x) % P for x in a)


def fsub(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return fadd(a, fneg(b))


def fscale(scalar: int, a: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((scalar * x) % P for x in a)


def fmul(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    out = [0] * (2 * DEG - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    # X^4 = -13 X^2 - 18.
    for k in range(2 * DEG - 2, DEG - 1, -1):
        value = out[k]
        if value:
            for j, coefficient in enumerate(MOD_ASC):
                out[k - DEG + j] = (
                    out[k - DEG + j] - value * coefficient
                ) % P
    return tuple(out[:DEG])


def fpow(a: tuple[int, ...], exponent: int) -> tuple[int, ...]:
    out = ONE
    while exponent:
        if exponent & 1:
            out = fmul(out, a)
        a = fmul(a, a)
        exponent >>= 1
    return out


def finv(a: tuple[int, ...]) -> tuple[int, ...]:
    if a == ZERO:
        raise ZeroDivisionError("zero has no inverse")
    return fpow(a, FIELD_ORDER - 2)


def make_mu16() -> tuple[tuple[int, ...], ...]:
    alpha = (0, 1, 0, 0)
    zeta = fpow(alpha, (FIELD_ORDER - 1) // 16)
    assert fpow(zeta, 16) == ONE
    assert fpow(zeta, 8) == fscale(-1, ONE)
    roots = tuple(fpow(zeta, k) for k in range(16))
    assert len(set(roots)) == 16
    assert all(fpow(root, 16) == ONE for root in roots)
    return roots


# ---------------------------------------------------------------------------
# Reconstruct Taylor data from the exact binomial-basis recurrence.
# Polynomial dictionaries map exponent tuples to F_19 coefficients.
# ---------------------------------------------------------------------------

def padd(
    left: dict[tuple[int, ...], int],
    right: dict[tuple[int, ...], int],
    multiplier: int = 1,
) -> dict[tuple[int, ...], int]:
    out = left.copy()
    for exponent, value in right.items():
        new_value = (out.get(exponent, 0) + multiplier * value) % P
        if new_value:
            out[exponent] = new_value
        elif exponent in out:
            del out[exponent]
    return out


def pscale(
    poly: dict[tuple[int, ...], int], multiplier: int
) -> dict[tuple[int, ...], int]:
    return {
        exponent: (value * multiplier) % P
        for exponent, value in poly.items()
        if (value * multiplier) % P
    }


def pmul(
    left: dict[tuple[int, ...], int],
    right: dict[tuple[int, ...], int],
    truncation: int = 2,
) -> dict[tuple[int, ...], int]:
    out: dict[tuple[int, ...], int] = {}
    for exponent, value in left.items():
        for other, other_value in right.items():
            total = tuple(x + y for x, y in zip(exponent, other))
            if sum(total) <= truncation:
                new_value = (
                    out.get(total, 0) + value * other_value
                ) % P
                if new_value:
                    out[total] = new_value
                elif total in out:
                    del out[total]
    return out


def ppow(
    poly: dict[tuple[int, ...], int],
    exponent: int,
    zero_exponent: tuple[int, ...],
) -> dict[tuple[int, ...], int]:
    out = {zero_exponent: 1}
    for _ in range(exponent):
        out = pmul(out, poly)
    return out


def homogeneous(
    poly: dict[tuple[int, ...], int], degree: int
) -> dict[tuple[int, ...], int]:
    return {
        exponent: value
        for exponent, value in poly.items()
        if sum(exponent) == degree
    }


def build_taylor(
    support: tuple[int, ...],
) -> tuple[
    tuple[int, ...],
    dict[tuple[int, ...], int],
    dict[int, dict[tuple[int, ...], int]],
]:
    indices = tuple(m for m in support if m < 19)
    dimension = len(indices)
    zero_exponent = (0,) * dimension
    coefficients: dict[int, dict[tuple[int, ...], int]] = {
        0: {zero_exponent: 1}
    }

    for coordinate, m in enumerate(indices):
        witness = {zero_exponent: 1}
        unit = tuple(int(i == coordinate) for i in range(dimension))
        witness[unit] = 1
        current: dict[tuple[int, ...], int] = {}
        for j, previous in coefficients.items():
            current = padd(
                current,
                pmul(previous, ppow(witness, m - j, zero_exponent)),
                -comb(m, j),
            )
        coefficients[m] = current

    # Eliminate b_19 using the normalized order-one witness theta_19=1.
    centroid = {zero_exponent: -1}
    for m, coefficient in coefficients.items():
        if m:
            weight = (
                comb(20, m) - 20 * comb(19, m)
            ) // 19
            centroid = padd(centroid, pscale(coefficient, weight))

    hasse: dict[int, dict[tuple[int, ...], int]] = {}
    for order in (2, 3, 4):
        result: dict[tuple[int, ...], int] = {}
        factor = comb(20, order) // 19
        for m, coefficient in coefficients.items():
            if m > 20 - order:
                continue
            result = padd(
                result,
                pscale(coefficient, factor * comb(20 - order, m)),
            )
        hasse[order] = result

    return indices, centroid, hasse


def constant_term(poly: dict[tuple[int, ...], int], dim: int) -> int:
    return poly.get((0,) * dim, 0) % P


def linear_vector(
    poly: dict[tuple[int, ...], int], dim: int
) -> tuple[int, ...]:
    result = []
    for coordinate in range(dim):
        exponent = tuple(int(i == coordinate) for i in range(dim))
        result.append(poly.get(exponent, 0) % P)
    return tuple(result)


def evaluate_form(
    poly: dict[tuple[int, ...], int],
    values: tuple[tuple[int, ...], ...],
    degree: int,
) -> tuple[int, ...]:
    total = ZERO
    for exponent, coefficient in poly.items():
        if sum(exponent) != degree:
            continue
        term = fscale(coefficient, ONE)
        for value, power in zip(values, exponent):
            if power:
                term = fmul(term, fpow(value, power))
        total = fadd(total, term)
    return total


# ---------------------------------------------------------------------------
# Terminal-zero second-order enumeration.
# ---------------------------------------------------------------------------

CASES = (
    {
        "name": "A",
        "support": (2, 4, 10, 12, 18, 19),
        "E": (9, 11, 17, 17, 3),
        "g": 1,
        "h4": 7,
        "L": 18,
        "A3_gradient": (7, 15, 4, 1, 0),
        "expected_count": 3,
    },
    {
        "name": "B",
        "support": (3, 4, 10, 13, 18, 19),
        "E": (9, 0, 3, 9, 17),
        "g": 12,
        "h4": 3,
        "L": 7,
        "A3_gradient": (14, 0, 5, 2, 0),
        "expected_count": 51,
    },
)


def normalize_and_filter(
    choices: tuple[tuple[int, ...], ...],
    weights: tuple[int, ...],
):
    for values in product(choices, repeat=4):
        first_nonzero = next((value for value in values if value != ZERO), None)
        if first_nonzero != ONE:
            continue
        if len({value for value in values if value != ZERO}) < 2:
            continue
        weighted_sum = ZERO
        for weight, value in zip(weights, values):
            weighted_sum = fadd(weighted_sum, fscale(weight, value))
        if weighted_sum == ZERO:
            yield values


def audit_case(case, mu16, centroid, hasse):
    name = case["name"]
    indices, = (case["support"][:-1],)
    _, dimension = len(indices), len(indices)
    # The fifth deviation is the terminal witness X_18; set it to zero.
    zero5 = (ZERO,) * 5
    A2_quadratic = homogeneous(hasse[2], 2)
    A3_linear = homogeneous(hasse[3], 1)
    G_quadratic = homogeneous(centroid, 2)

    assert case["support"][-2] == 18
    assert case["support"][-1] == 19
    assert constant_term(hasse[2], dimension) == 0
    assert constant_term(hasse[3], dimension) == case["g"]
    assert constant_term(hasse[4], dimension) == case["h4"]
    assert linear_vector(centroid, dimension) == case["E"]
    assert linear_vector(hasse[3], dimension) == case["A3_gradient"]

    expected_quadratic = {
        "A": {
            "G": {
                (2, 0, 0, 0, 0): 14, (1, 1, 0, 0, 0): 14,
                (1, 0, 1, 0, 0): 14, (0, 1, 1, 0, 0): 6,
                (1, 0, 0, 1, 0): 18, (0, 1, 0, 1, 0): 11,
                (0, 0, 1, 1, 0): 6, (0, 0, 0, 0, 2): 4,
                (1, 0, 0, 0, 1): 2, (0, 1, 0, 0, 1): 7,
                (0, 0, 1, 0, 1): 12, (0, 0, 0, 1, 1): 3,
            },
            "A2": {
                (0, 0, 0, 0, 2): 15, (1, 0, 0, 0, 1): 17,
                (0, 1, 0, 0, 1): 12, (0, 0, 1, 0, 1): 7,
                (0, 0, 0, 1, 1): 16,
            },
        },
        "B": {
            "G": {
                (2, 0, 0, 0, 0): 9, (0, 2, 0, 0, 0): 14,
                (1, 1, 0, 0, 0): 10, (0, 0, 2, 0, 0): 5,
                (1, 0, 1, 0, 0): 17, (0, 0, 0, 2, 0): 14,
                (1, 0, 0, 1, 0): 8, (0, 0, 1, 1, 0): 15,
                (0, 0, 0, 0, 2): 18, (1, 0, 0, 0, 1): 4,
                (0, 0, 1, 0, 1): 15, (0, 0, 0, 1, 1): 6,
            },
            "A2": {
                (0, 0, 0, 0, 2): 1, (1, 0, 0, 0, 1): 15,
                (0, 0, 1, 0, 1): 4, (0, 0, 0, 1, 1): 13,
            },
        },
    }
    assert homogeneous(centroid, 2) == expected_quadratic[name]["G"]
    assert homogeneous(hasse[2], 2) == expected_quadratic[name]["A2"]
    assert linear_vector(hasse[2], dimension)[-1] == (
        16 if name == "A" else 2
    )
    # The exact recurrence shows A_2|_{X_18=0}=0; this truncated check
    # independently confirms all visible terms contain the terminal shift.
    assert all(exponent[-1] >= 1 for exponent in hasse[2])

    # The initial root polynomial is P0(Z)=g+L Z^16=g(1-Z^16).
    g, L, h4 = case["g"], case["L"], case["h4"]
    assert L == -g % P
    assert fscale(g, ONE) != ZERO
    assert all(
        fadd(fscale(g, ONE), fscale(L, fpow(z, 16))) == ZERO
        for z in mu16
    )
    assert fadd(fscale(g, ONE), fscale(L, ZERO)) != ZERO

    tuples = list(normalize_and_filter(mu16 + (ZERO,), case["E"][:4]))
    assert len(tuples) == case["expected_count"], (name, len(tuples))

    survivors = []
    for r in tuples:
        residues = r + (ZERO,)
        # The A_2 quadratic part vanishes on X_18=0.
        A_value = evaluate_form(A2_quadratic, residues, 2)
        assert A_value == ZERO

        B_value = evaluate_form(A3_linear, residues, 1)
        L1 = fneg(
            fadd(
                fadd(A_value, B_value),
                fscale(h4 + L, ONE),
            )
        )

        residual = evaluate_form(G_quadratic, residues, 2)
        for i, z in enumerate(r):
            if z == ZERO:
                # P0(0)=g is a unit: a zero residue is the exact zero shift.
                continue
            P1 = fadd(
                fadd(A_value, B_value),
                fadd(
                    fscale(h4, z),
                    fadd(
                        fmul(L1, fpow(z, 16)),
                        fscale(L, fpow(z, 17)),
                    ),
                ),
            )
            assert P1 == fscale(h4 + L, fsub(z, ONE))
            P0_prime = fscale(16 * L, fpow(z, 15))
            assert P0_prime != ZERO
            correction = fneg(fmul(P1, finv(P0_prime)))
            residual = fadd(residual, fscale(case["E"][i], correction))

        if residual == ZERO:
            survivors.append(r)

    assert survivors == [], (name, survivors)
    return len(tuples), len(survivors)


def main() -> None:
    verify_field_modulus()
    mu16 = make_mu16()
    assert len(mu16) == 16

    for case in CASES:
        indices, centroid, hasse = build_taylor(case["support"])
        assert indices == case["support"][:-1]
        result = audit_case(case, mu16, centroid, hasse)
        print(
            f"{case['name']} {case['support']}: "
            f"{result[0]} normalized residue tuples; "
            f"{result[1]} second-order survivors"
        )

    print("PASS: Rabin F_19^4 field check and complete mu_16 enumeration.")
    print("PASS: all 3 + 51 admissible terminal-zero tuples fail the corrected second-order G test.")
    print("Scope: finite-field terminal-zero audit only; the valuation bridge remains a separate lemma.")


if __name__ == "__main__":
    main()
