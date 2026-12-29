#!/usr/bin/env python3
"""Exact second-order exclusion of the S1 exceptional double-root branch.

This supplements the common root-cluster factor and the first-order
exceptional-witness census. It uses the exact f(1)/19 Taylor jet and the
complete F_19^10 root set already constructed by the preceding audit.
"""
from __future__ import annotations

from math import comb

from degree20_seven_S1_exceptional_witness_relation import (
    ZERO5,
    add10,
    construct_roots,
    enumerate_relation_solutions,
    mul10,
    scale10,
)

P = 19
SUPPORT = (3, 4, 10, 12, 14, 15)
EXP_ZERO = (0, 0, 0, 0, 0, 0)
ZERO10 = (ZERO5, ZERO5)


def const10(value: int):
    return ((value % P, 0, 0, 0, 0), ZERO5)


def add_jet(a: dict, b: dict, multiplier: int = 1) -> dict:
    """Add sparse six-variable polynomials, truncating coefficients mod 19."""
    out = a.copy()
    for exponent, coefficient in b.items():
        value = (out.get(exponent, 0) + multiplier * coefficient) % P
        if value:
            out[exponent] = value
        else:
            out.pop(exponent, None)
    return out


def multiply_by_witness_power(poly: dict, coordinate: int, exponent: int) -> dict:
    """Multiply by (1+u_i)^exponent modulo total degree >= 3."""
    out = {}
    for powers, coefficient in poly.items():
        out[powers] = (out.get(powers, 0) + coefficient) % P

        once = list(powers)
        once[coordinate] += 1
        if sum(once) <= 2:
            once = tuple(once)
            out[once] = (out.get(once, 0) + exponent * coefficient) % P

        twice = list(powers)
        twice[coordinate] += 2
        if sum(twice) <= 2:
            twice = tuple(twice)
            out[twice] = (
                out.get(twice, 0) + comb(exponent, 2) * coefficient
            ) % P

    return {powers: value for powers, value in out.items() if value % P}


def reconstruct_f1_over_19_jet() -> tuple[dict, dict]:
    """Return the linear and quadratic jets of G=f(1)/19 mod 19.

    The triangular Hasse recurrence is
      b_m = -sum_{j<m} binom(m,j)b_j(1+u_m)^(m-j).
    Eliminating b_19 with the normalized order-one witness gives
      G=-1+sum_m (binom(20,m)-20*binom(19,m))/19 * b_m.
    All arithmetic below is exact in F_19 and truncated only by total
    degree >= 3, which cannot affect the first two homogeneous pieces.
    """
    coefficients = {0: {EXP_ZERO: 1}}
    for coordinate, m in enumerate(SUPPORT):
        current = {}
        for j, previous in coefficients.items():
            if j < m:
                term = multiply_by_witness_power(previous, coordinate, m - j)
                current = add_jet(current, term, -comb(m, j))
        coefficients[m] = current

    G = {EXP_ZERO: -1}
    for m in SUPPORT:
        numerator = comb(20, m) - 20 * comb(19, m)
        assert numerator % 19 == 0
        factor = numerator // 19
        G = add_jet(G, {e: factor * v for e, v in coefficients[m].items()})

    assert G.get(EXP_ZERO, 0) % P == 0
    linear = {e: v for e, v in G.items() if sum(e) == 1}
    quadratic = {e: v for e, v in G.items() if sum(e) == 2}

    expected_linear = {
        (1, 0, 0, 0, 0, 0): 14,  # u_3
        (0, 0, 1, 0, 0, 0): 12,  # u_10
        (0, 0, 0, 1, 0, 0): 12,  # u_12
    }
    expected_quadratic = {
        (0, 2, 0, 0, 0, 0): 8,   # u_4^2
        (1, 1, 0, 0, 0, 0): 3,   # u_3*u_4
        (0, 0, 2, 0, 0, 0): 1,   # u_10^2
        (1, 0, 1, 0, 0, 0): 11,  # u_3*u_10
        (2, 0, 0, 0, 0, 0): 14,  # u_3^2
        (0, 0, 0, 0, 0, 2): 1,   # u_15^2
        (1, 0, 0, 1, 0, 0): 16,  # u_3*u_12
        (0, 0, 1, 1, 0, 0): 2,   # u_10*u_12
        (0, 0, 0, 0, 1, 1): 17,  # u_14*u_15
    }
    assert linear == expected_linear, linear
    assert quadratic == expected_quadratic, quadratic
    return linear, quadratic


def linear_form_g1(a, c, d):
    """The degree-one part 14*u_3 + 12*u_10 + 12*u_12."""
    return add10(add10(scale10(a, 14), scale10(c, 12)), scale10(d, 12))


def unique_joint_first_order_tuple(roots):
    """Combine both first-order equations, including exact-zero witnesses.

    A support witness may equal 1, in which case its displacement is exactly
    zero. The complete label set is therefore {0} union the 16 nonzero
    residual roots, not just the residual root set itself.
    """
    choices = [ZERO10] + list(roots)
    h2_solutions = []
    joint = []
    target = const10(8)
    inverse_18 = pow(18, -1, P)

    for i, a in enumerate(choices):
        for j, c in enumerate(choices):
            for k, d in enumerate(choices):
                partial = add10(
                    add10(scale10(a, 10), scale10(c, 17)),
                    scale10(d, 9),
                )
                e = scale10(sub10(target, partial), inverse_18)
                if e not in choices:
                    continue
                h2_solutions.append((i, j, k, choices.index(e)))
                if linear_form_g1(a, c, d) == ZERO10:
                    joint.append((i, j, k, choices.index(e)))

    assert len(h2_solutions) == 49, len(h2_solutions)
    assert len(joint) == 1, joint
    indices = joint[0]
    root10 = const10(10)
    assert indices == (1, 1, 1, 1), indices
    assert all(choices[i] == root10 for i in indices)
    # The root W=10 of W^17+2W+16 is simple.
    assert (17 * pow(10, 16, P) + 2) % P == 13
    return indices


def quadratic_jet_value(values):
    """Evaluate the exact homogeneous quadratic part of G over F_(19^10)."""
    a, b, c, d, e, f = values
    terms = (
        (8, mul10(b, b)),
        (3, mul10(a, b)),
        (1, mul10(c, c)),
        (11, mul10(a, c)),
        (14, mul10(a, a)),
        (1, mul10(f, f)),
        (16, mul10(a, d)),
        (2, mul10(c, d)),
        (17, mul10(e, f)),
    )
    out = ZERO10
    for coefficient, value in terms:
        out = add10(out, scale10(value, coefficient))
    return out


def exceptional_branch_quadratic_obstruction(roots) -> dict[str, int]:
    """Check all remaining labels, including witnesses exactly equal to 1."""
    root10 = const10(10)
    choices = [ZERO10] + list(roots)
    zero_pairs = 0
    checked_pairs = 0
    for b in choices:
        for f in choices:
            # A=C=D=E=10; the three linear correction terms for A,C,D
            # cancel because 14+12+12=38=0 in F_19.
            generic = quadratic_jet_value((root10, b, root10, root10, root10, f))
            simplified = add10(
                add10(
                    add10(scale10(mul10(b, b), 8), scale10(b, 11)),
                    mul10(f, f),
                ),
                add10(scale10(f, 18), const10(11)),
            )
            assert generic == simplified
            checked_pairs += 1
            if generic == ZERO10:
                zero_pairs += 1

    assert checked_pairs == 17**2
    assert zero_pairs == 0
    return {"pairs_checked": checked_pairs, "zero_pairs": zero_pairs}


def verify_exceptional_branch() -> dict[str, int]:
    """Run all exact recurrence and finite-field checks for C^16=15."""
    linear, quadratic = reconstruct_f1_over_19_jet()
    roots = construct_roots()
    joint = unique_joint_first_order_tuple(roots)
    obstruction = exceptional_branch_quadratic_obstruction(roots)
    return {
        "root_values": len(roots),
        "H2_relation_survivors": 49,
        "joint_first_order_survivors": 1,
        "simple_root_label": 10,
        **obstruction,
        "linear_jet_terms": len(linear),
        "quadratic_jet_terms": len(quadratic),
    }


def main() -> None:
    result = verify_exceptional_branch()
    print("S1 exceptional double-root branch: EXCLUDED")
    print("including zero-displacement witnesses, the H_2 and f(1) equations force")
    print("w_3 = w_10 = w_12 = w_14 = 10")
    print("the common residual root 10 is simple, so the four actual witnesses coincide")
    print("the corrected second-order f(1)/19 equation has no solution")
    print("all 17^2 zero-or-residual pairs checked:", result["pairs_checked"])
    print("zero pairs:", result["zero_pairs"])
    print("checked data:", result)


if __name__ == "__main__":
    main()
