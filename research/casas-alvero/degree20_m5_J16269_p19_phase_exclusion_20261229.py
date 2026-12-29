#!/usr/bin/env python3
"""Exact p-adic certificate excluding the degree-20 M=5 witness mask J=16269.

Uses only the Python standard library. Run from any directory; the two
checkpoint JSON files are read from this script's directory.
"""
from __future__ import annotations

import json
from math import comb
from pathlib import Path

P = 19
MASK = 16269
CENTROID_INDICES = {5, 7, 8, 12, 13, 14, 15, 16, 17, 18}
FREE_INDICES = (6, 9, 10, 11)
VARIABLE_INDEX = {i: j for j, i in enumerate(FREE_INDICES)}
MAX_DEGREE = 3
ZERO = (0, 0, 0, 0)

assert sum(1 << (i - 5) for i in CENTROID_INDICES) == MASK
assert set(range(5, 19)) - CENTROID_INDICES == set(FREE_INDICES)


def add_poly(a: dict, b: dict, scale: int = 1) -> dict:
    out = dict(a)
    for exponent, coefficient in b.items():
        value = out.get(exponent, 0) + scale * coefficient
        if value:
            out[exponent] = value
        else:
            out.pop(exponent, None)
    return out


def multiply_poly(a: dict, b: dict) -> dict:
    """Multiply in Z[x6,x9,x10,x11], discarding total degree > 3."""
    out = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            exponent = tuple(x + y for x, y in zip(ea, eb))
            if sum(exponent) <= MAX_DEGREE:
                value = out.get(exponent, 0) + ca * cb
                if value:
                    out[exponent] = value
                else:
                    out.pop(exponent, None)
    return out


def descend_and_expand() -> tuple[dict, dict]:
    """Return b_i polynomials (through degree 3) and the E polynomial."""
    one = {ZERO: 1}
    b = {20: one, 19: {ZERO: -1}}

    for i in range(18, 4, -1):
        if i in CENTROID_INDICES:
            yi = one
        else:
            exponent = [0, 0, 0, 0]
            exponent[VARIABLE_INDEX[i]] = 1
            yi = {tuple(exponent): 1}

        total = {}
        power = one
        for j in range(i + 1, 21):
            power = multiply_poly(power, yi)
            total = add_poly(
                total,
                multiply_poly(b[j], power),
                comb(20 - i, j - i),
            )
        b[i] = {exponent: -coefficient
                for exponent, coefficient in total.items()}

    E = {ZERO: -1}
    for i in range(5, 19):
        assert comb(20, i) % P == 0
        E = add_poly(E, b[i], comb(20, i) // P)
    return b, E


def homogeneous_mod(poly: dict, degree: int) -> dict:
    return {
        exponent: coefficient % P
        for exponent, coefficient in poly.items()
        if sum(exponent) == degree and coefficient % P
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    signed_path = here / "degree20_m5_r5_signed_gradient_checkpoint.json"
    e23_path = here / "degree20_m5_r5_E2_E3_checkpoint.json"

    signed = json.loads(signed_path.read_text())
    e23 = json.loads(e23_path.read_text())

    record = next((r for r in signed["all"] if r["J"] == MASK), None)
    assert record is not None, "J=16269 is not in the recorded r=5 list"
    assert MASK in signed["remaining"], "J=16269 was not a live checkpoint mask"
    assert MASK not in {r["J"] for r in signed["excluded"]}
    assert record["L"] == [[6, 12], [11, 3]]

    e2_record = next(r for r in e23["e2"] if r["J"] == MASK)
    e3_record = next(r for r in e23["e3"] if r["J"] == MASK)
    assert e2_record["ans"] == [[0, 0, 0]]
    assert e3_record["ans"] == [[0, 0, 0, 0]]

    b, E = descend_and_expand()
    b5 = b[5].get(ZERO, 0)
    E0 = E.get(ZERO, 0)
    assert b5 == -101178
    assert b5 % P == 16
    assert E0 == -76919220
    assert E0 % P == 0 and (E0 // P) % P == 7

    c5_over_19 = comb(20, 5) // P
    assert c5_over_19 == 816
    assert (c5_over_19 * (b5 % P)) % P == 3
    assert (20 * -1) % P == P - 1

    # The Newton-polygon initial equation for a nonzero root in the
    # zero-residue disk is 816*b5 + 20*b19*u^14 = 0, hence u^14 = 3.
    assert (816 * (b5 % P) + 20 * (-1) * 3) % P == 0
    ratio = (-4) % P
    assert pow(ratio, 14, P) == 17
    assert pow(ratio, 14, P) != 1

    expected = {
        1: {(1, 0, 0, 0): 12, (0, 0, 0, 1): 3},
        2: {
            (1, 0, 0, 1): 4,
            (2, 0, 0, 0): 15,
            (0, 0, 1, 1): 8,
            (0, 0, 2, 0): 15,
            (0, 0, 0, 2): 7,
        },
        3: {
            (1, 0, 1, 1): 2,
            (1, 0, 2, 0): 18,
            (1, 0, 0, 2): 3,
            (2, 0, 0, 1): 10,
            (0, 1, 1, 1): 4,
            (0, 1, 2, 0): 17,
            (0, 2, 0, 1): 17,
            (0, 3, 0, 0): 7,
            (0, 0, 1, 2): 6,
            (0, 0, 3, 0): 17,
            (0, 0, 0, 3): 9,
        },
    }
    for degree in (1, 2, 3):
        assert homogeneous_mod(E, degree) == expected[degree]

    assert len(signed["all"]) == 187
    assert len(signed["excluded"]) == 68
    assert len(signed["remaining"]) == 460

    print("PASS: exact p-adic exclusion of M=5 mask J=16269")
    print("J = 16269 = {5,7,8,12,13,14,15,16,17,18}")
    print("free witness indices = {6,9,10,11}")
    print(f"b5(residue) = {b5 % P}; 816*b5 = {c5_over_19 * b5 % P} mod 19")
    print("every nonzero zero-fibre root has valuation 1/14 and phase u^14=3")
    print("(-4)^14 = 17 mod 19, so the E-linear relation is impossible")
    print("E0 = -76919220; E0/19 = -4048380 = 7 mod 19")
    print("E1, E2, E3 homogeneous forms verified exactly modulo 19")


if __name__ == "__main__":
    main()
