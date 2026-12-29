#!/usr/bin/env python3
"""Exact nonzero-c0 branch exclusion for degree-20 M=5, r=6, mask 1555.

Run from research/casas-alvero:
    python3 degree20_m5_r6_mask1555_nonzero_outer_phase_20261229.py

Uses only Python's standard library. It recomputes E through total witness-
phase degree two from the exact normalized coefficient descent; verifies the
H(z)=z-6+5z^14 factorization and irreducible field construction
F_19^3 tensor F_19^5 = F_19^15; and checks all 15^3 assignments for
(alpha_7, alpha_13, alpha_17), each chosen from zero or one of the fourteen
roots of H.
"""
from __future__ import annotations

import argparse
import json
from itertools import product
from pathlib import Path
from typing import Dict, Iterable, Sequence
from math import comb

P = 19
MASK = 1555
N = 20
M = 5
FREE = (7, 8, 10, 11, 12, 13, 16, 17, 18)
CENTROID = frozenset((5, 6, 9, 14, 15))
DEGREE_CUTOFF = 2

# Sparse multivariate polynomials over F_19, truncated at total degree two.
# A monomial is its exponent tuple in the FREE variable order.
Monomial = tuple[int, ...]
Polynomial = Dict[Monomial, int]
ZERO_MONOMIAL: Monomial = (0,) * len(FREE)


def pconst(value: int) -> Polynomial:
    value %= P
    return {ZERO_MONOMIAL: value} if value else {}


def pvar(index: int) -> Polynomial:
    exponents = [0] * len(FREE)
    exponents[FREE.index(index)] = 1
    return {tuple(exponents): 1}


def padd(left: Polynomial, right: Polynomial, scale: int = 1) -> Polynomial:
    out = dict(left)
    for monomial, coefficient in right.items():
        value = (out.get(monomial, 0) + scale * coefficient) % P
        if value:
            out[monomial] = value
        else:
            out.pop(monomial, None)
    return out


def pmul(left: Polynomial, right: Polynomial) -> Polynomial:
    out: Polynomial = {}
    for a, ca in left.items():
        da = sum(a)
        for b, cb in right.items():
            if da + sum(b) > DEGREE_CUTOFF:
                continue
            monomial = tuple(x + y for x, y in zip(a, b))
            value = (out.get(monomial, 0) + ca * cb) % P
            if value:
                out[monomial] = value
            else:
                out.pop(monomial, None)
    return out


def ppow(poly: Polynomial, exponent: int) -> Polynomial:
    result = pconst(1)
    for _ in range(exponent):
        result = pmul(result, poly)
    return result


def recompute_E_two_jet() -> tuple[Polynomial, Polynomial, Polynomial]:
    """Return E, its linear part, and its homogeneous quadratic part."""
    b: dict[int, Polynomial] = {
        20: pconst(1),
        19: pconst(-1),
    }
    for i in range(18, M - 1, -1):
        yi = pconst(1) if i in CENTROID else pvar(i)
        accumulated: Polynomial = {}
        for j in range(i + 1, N + 1):
            accumulated = padd(
                accumulated,
                pmul(b[j], ppow(yi, j - i)),
                -comb(N - i, j - i),
            )
        b[i] = accumulated

    E = pconst(-1)
    for i in range(M, N - 1):
        numerator = comb(N, i)
        if numerator % P:
            raise ArithmeticError(f"binom(20,{i}) is not divisible by 19")
        E = padd(E, b[i], numerator // P)

    linear: Polynomial = {}
    quadratic: Polynomial = {}
    for monomial, coefficient in E.items():
        degree = sum(monomial)
        if degree == 1:
            linear[monomial] = coefficient
        elif degree == 2:
            quadratic[monomial] = coefficient
        elif degree == 0 and coefficient:
            raise ArithmeticError("The constant term of E is not zero mod 19")
        elif degree > 2:
            raise ArithmeticError("Unexpected term beyond the requested 2-jet")
    return E, linear, quadratic


def monomial(**powers: int) -> Monomial:
    exponents = [0] * len(FREE)
    for name, exponent in powers.items():
        index = int(name[1:])
        exponents[FREE.index(index)] = exponent
    return tuple(exponents)


def check_E_jet() -> tuple[Polynomial, Polynomial]:
    _, linear, quadratic = recompute_E_two_jet()
    expected_linear = {
        monomial(a8=1): 8,
        monomial(a18=1): 11,
    }
    expected_quadratic = {
        monomial(a7=2): 9,
        monomial(a7=1, a8=1): 1,
        monomial(a8=1, a18=1): 7,
        monomial(a13=2): 3,
        monomial(a13=1, a18=1): 13,
        monomial(a17=2): 3,
        monomial(a17=1, a18=1): 13,
        monomial(a18=2): 4,
    }
    if linear != expected_linear:
        raise AssertionError(f"Incorrect E1: {linear!r}")
    if quadratic != expected_quadratic:
        raise AssertionError(f"Incorrect E2: {quadratic!r}")
    return linear, quadratic


# Polynomial arithmetic over F_19, used to check irreducibility and H's factorization.
def trim_poly(poly: Iterable[int]) -> list[int]:
    out = [x % P for x in poly]
    while out and out[-1] == 0:
        out.pop()
    return out


def poly_add(a: Sequence[int], b: Sequence[int]) -> list[int]:
    return trim_poly(
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    )


def poly_sub(a: Sequence[int], b: Sequence[int]) -> list[int]:
    return trim_poly(
        (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    )


def poly_mul(a: Sequence[int], b: Sequence[int]) -> list[int]:
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] = (out[i + j] + x * y) % P
    return trim_poly(out)


def poly_scale(a: Sequence[int], scalar: int) -> list[int]:
    return trim_poly(x * scalar for x in a)


def poly_divrem(a: Sequence[int], b: Sequence[int]) -> tuple[list[int], list[int]]:
    remainder = trim_poly(a)
    divisor = trim_poly(b)
    if not divisor:
        raise ZeroDivisionError("polynomial division by zero")
    quotient = [0] * max(0, len(remainder) - len(divisor) + 1)
    inverse_lc = pow(divisor[-1], -1, P)
    while remainder and len(remainder) >= len(divisor):
        shift = len(remainder) - len(divisor)
        coefficient = remainder[-1] * inverse_lc % P
        quotient[shift] = coefficient
        for i, value in enumerate(divisor):
            remainder[shift + i] = (
                remainder[shift + i] - coefficient * value
            ) % P
        remainder = trim_poly(remainder)
    return trim_poly(quotient), remainder


def poly_mod(a: Sequence[int], modulus: Sequence[int]) -> list[int]:
    return poly_divrem(a, modulus)[1]


def poly_powmod(a: Sequence[int], exponent: int, modulus: Sequence[int]) -> list[int]:
    result = [1]
    base = poly_mod(a, modulus)
    n = exponent
    while n:
        if n & 1:
            result = poly_mod(poly_mul(result, base), modulus)
        n >>= 1
        if n:
            base = poly_mod(poly_mul(base, base), modulus)
    return result


def poly_gcd(a: Sequence[int], b: Sequence[int]) -> list[int]:
    left, right = trim_poly(a), trim_poly(b)
    while right:
        _, remainder = poly_divrem(left, right)
        left, right = right, remainder
    if not left:
        return []
    inverse_lc = pow(left[-1], -1, P)
    return poly_scale(left, inverse_lc)


def irreducible_prime_degree(modulus: Sequence[int]) -> bool:
    """Irreducibility test for a monic polynomial of prime degree 3 or 5."""
    f = trim_poly(modulus)
    degree = len(f) - 1
    if degree not in (3, 5) or f[-1] != 1:
        return False
    x = [0, 1]
    frobenius_full = poly_sub(poly_powmod(x, P**degree, f), x)
    frobenius_linear = poly_sub(poly_powmod(x, P, f), x)
    return (
        not poly_mod(frobenius_full, f)
        and len(poly_gcd(f, frobenius_linear)) == 1
    )


# Exact field F_19[s,t]/(h_3(s),h_5(t)), dimension 15 over F_19.
# The two irreducible degrees are coprime, so the tensor product is a field.
# Coordinates are flattened from a 3-by-5 coefficient matrix.
H3 = [7, 8, 18, 1]
H5 = [17, 18, 7, 2, 0, 1]
H5_OTHER = [1, 1, 0, 12, 2, 1]
FIELD_DIM = 15
FieldElement = tuple[int, ...]
FIELD_ZERO: FieldElement = (0,) * FIELD_DIM
FIELD_ONE: FieldElement = (1,) + (0,) * (FIELD_DIM - 1)


def fadd(a: FieldElement, b: FieldElement) -> FieldElement:
    return tuple((x + y) % P for x, y in zip(a, b))


def fscale(a: FieldElement, scalar: int) -> FieldElement:
    return tuple(x * scalar % P for x in a)


def fmul(a: FieldElement, b: FieldElement) -> FieldElement:
    if all(x == 0 for x in a[1:]):
        return fscale(b, a[0])
    if all(x == 0 for x in b[1:]):
        return fscale(a, b[0])

    coefficients = [[0] * 9 for _ in range(5)]
    for i in range(3):
        for j in range(5):
            if a[5 * i + j] == 0:
                continue
            for k in range(3):
                for ell in range(5):
                    if b[5 * k + ell]:
                        coefficients[i + k][j + ell] = (
                            coefficients[i + k][j + ell]
                            + a[5 * i + j] * b[5 * k + ell]
                        ) % P

    # Reduce powers s^3 and s^4 using h3(s)=0.
    for i in range(4, 2, -1):
        for j in range(9):
            coefficient = coefficients[i][j]
            if coefficient:
                for k in range(3):
                    coefficients[i - 3 + k][j] = (
                        coefficients[i - 3 + k][j]
                        - coefficient * H3[k]
                    ) % P

    # Reduce powers t^5,...,t^8 using h5(t)=0.
    for i in range(3):
        for j in range(8, 4, -1):
            coefficient = coefficients[i][j]
            if coefficient:
                for k in range(5):
                    coefficients[i][j - 5 + k] = (
                        coefficients[i][j - 5 + k]
                        - coefficient * H5[k]
                    ) % P

    return tuple(
        coefficients[i][j]
        for i in range(3)
        for j in range(5)
    )


def fpow(a: FieldElement, exponent: int) -> FieldElement:
    result = FIELD_ONE
    base = a
    n = exponent
    while n:
        if n & 1:
            result = fmul(result, base)
        n >>= 1
        if n:
            base = fmul(base, base)
    return result


def checkpoint_vector_to_field(vector: Sequence[int]) -> FieldElement:
    """Decode the seven-coordinate root representation in the existing census."""
    if len(vector) != 7:
        raise ValueError(f"Expected a 7-coordinate root vector, got {vector!r}")
    out = [0] * FIELD_DIM
    out[0] = vector[0]
    out[5] = vector[1]
    out[10] = vector[2]
    for i in range(1, 5):
        out[i] = vector[i + 2]
    return tuple(x % P for x in out)


def check_factorization_and_roots(directory: Path) -> list[FieldElement]:
    if not irreducible_prime_degree(H3):
        raise AssertionError("The cubic modulus is not irreducible over F_19")
    if not irreducible_prime_degree(H5):
        raise AssertionError("The quintic modulus is not irreducible over F_19")
    if not irreducible_prime_degree(H5_OTHER):
        raise AssertionError("The second quintic factor is not irreducible")

    z_minus_one = [P - 1, 1]
    factor_product = poly_scale(
        poly_mul(
            poly_mul(poly_mul(z_minus_one, H3), H5),
            H5_OTHER,
        ),
        5,
    )
    target_H = [P - 6, 1] + [0] * 12 + [5]
    if factor_product != trim_poly(target_H):
        raise AssertionError("The factorization of H(z)=z-6+5z^14 failed")

    checkpoint_path = directory / "degree20_m5_r6_p19_e2_phase_checkpoint.json"
    checkpoint = json.loads(checkpoint_path.read_text(encoding="utf-8"))
    vectors = checkpoint["vectors"]
    if len(vectors) != 15 or any(vectors[0]):
        raise AssertionError("Unexpected root-vector table in the r6 checkpoint")

    roots = [checkpoint_vector_to_field(v) for v in vectors[1:]]
    if len(roots) != 14 or len(set(roots)) != 14:
        raise AssertionError("The checkpoint does not supply fourteen distinct roots")
    if any(root == FIELD_ZERO for root in roots):
        raise AssertionError("A purported nonzero root is zero")

    for root in roots:
        H_value = fadd(
            fadd(root, fscale(FIELD_ONE, -6)),
            fscale(fpow(root, 14), 5),
        )
        if H_value != FIELD_ZERO:
            raise AssertionError("A supplied vector is not a root of H")

    # Degree(H)=14, so fourteen distinct roots exhaust its full root set.
    return roots


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--directory",
        type=Path,
        default=Path("."),
        help="directory containing degree20_m5_r6_p19_e2_phase_checkpoint.json",
    )
    args = parser.parse_args()

    if MASK != sum(1 << (i - M) for i in CENTROID):
        raise AssertionError("Mask convention and centroid index set disagree")
    check_E_jet()

    # E1=8*a8+11*a18=0. Since -8/11=1 in F_19, its nonzero branch has
    # a8=a18=u!=0 and c0=(6+7)u=13u. Rescaling q by u normalizes u=1.
    if (-8 * pow(11, -1, P)) % P != 1:
        raise AssertionError("The active-phase ratio is not one")
    if (6 + 7) % P != 13:
        raise AssertionError("Incorrect c0 coefficient")

    roots = check_factorization_and_roots(args.directory)
    candidates = [FIELD_ZERO, *roots]

    # Substitute a8=a18=1 into the exact quadratic jet of E.
    # The q^2 root-lift corrections for these two variables cancel:
    # 8*w+11*w=19*w=0, because both have the same simple Hensel root.
    # The other variables have zero linear coefficient in E.
    checked = 0
    solutions: list[tuple[int, int, int]] = []
    for ia, ib, ic in product(range(15), repeat=3):
        a7, a13, a17 = candidates[ia], candidates[ib], candidates[ic]
        value = fadd(
            fadd(
                fadd(fscale(fmul(a7, a7), 9), a7),
                fadd(fscale(fmul(a13, a13), 3), fscale(a13, 13)),
            ),
            fadd(
                fadd(fscale(fmul(a17, a17), 3), fscale(a17, 13)),
                fscale(FIELD_ONE, 11),
            ),
        )
        checked += 1
        if value == FIELD_ZERO:
            solutions.append((ia, ib, ic))

    if checked != 15**3:
        raise AssertionError("The phase assignment enumeration was incomplete")
    if solutions:
        raise AssertionError(f"Unexpected phase solutions: {solutions!r}")

    print(
        json.dumps(
            {
                "mask": MASK,
                "centroid_indices": sorted(CENTROID),
                "free_indices": list(FREE),
                "E1": {"alpha8": 8, "alpha18": 11},
                "E2_raw_terms": {
                    "alpha7^2": 9,
                    "alpha7*alpha8": 1,
                    "alpha8*alpha18": 7,
                    "alpha13^2": 3,
                    "alpha13*alpha18": 13,
                    "alpha17^2": 3,
                    "alpha17*alpha18": 13,
                    "alpha18^2": 4,
                },
                "normalized_nonzero_c0": 13,
                "outer_polynomial": "z - 6 + 5*z^14",
                "field": "F_19[s,t]/(h3(s),h5(t)) = F_(19^15)",
                "number_of_nonzero_roots_checked": len(roots),
                "phase_values_including_zero": len(candidates),
                "assignments_checked": checked,
                "solutions": solutions,
                "conclusion": (
                    "The nonzero-c0 outer-phase branch of mask 1555 is excluded."
                ),
                "remaining_branch": (
                    "c0=0: H(z)=z*(1-z^13); the zero-phase/deeper-root "
                    "possibilities are not excluded by this certificate."
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
