#!/usr/bin/env python3
"""Verify all three six-root profile Bezout tables using direct Taylor products.

This verifier uses only the Python standard library. It does not import the
Buchberger generator or trust its equation builder: it reconstructs each
assigned Hasse equation as a coefficient of f(alpha+T), then checks
q_18*F_18 + q_17*F_17 + q_16*F_16 + q_15*F_15 = 1 coefficient-by-coefficient
over F_19. It also checks exact chart/orbit coverage and rejects duplicate,
missing, or unexpected records.
"""
from __future__ import annotations

import argparse
import json
import math
from itertools import permutations, product
from pathlib import Path

PRIME = 19
ZERO = (0, 0, 0)
ONE = {ZERO: 1}
X = {(1, 0, 0): 1}
Y = {(0, 1, 0): 1}
Z = {(0, 0, 1): 1}
ORDERS = (18, 17, 16, 15)

PROFILE_CHARTS = (
    ("662222", (6, 6, 2, 2, 2, 2), 151),
    ("662222", (6, 2, 6, 2, 2, 2), 371),
    ("662222", (2, 6, 6, 2, 2, 2), 371),
    ("662222", (2, 2, 6, 6, 2, 2), 456),
    ("444422", (4, 4, 4, 4, 2, 2), 456),
    ("444422", (4, 2, 4, 4, 4, 2), 371),
    ("444422", (2, 4, 4, 4, 4, 2), 371),
    ("444422", (2, 2, 4, 4, 4, 4), 151),
    ("443333", (4, 4, 3, 3, 3, 3), 151),
    ("443333", (4, 3, 4, 3, 3, 3), 371),
    ("443333", (3, 4, 4, 3, 3, 3), 371),
    ("443333", (3, 3, 4, 4, 3, 3), 456),
)


def clean(poly):
    return {monomial: coefficient % PRIME
            for monomial, coefficient in poly.items()
            if coefficient % PRIME}


def plus(a, b):
    out = dict(a)
    for monomial, coefficient in b.items():
        out[monomial] = (out.get(monomial, 0) + coefficient) % PRIME
    return clean(out)


def minus(a, b):
    return plus(a, {monomial: -coefficient
                    for monomial, coefficient in b.items()})


def times(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(ma[i] + mb[i] for i in range(3))
            out[m] = (out.get(m, 0) + ca * cb) % PRIME
    return clean(out)


def times_scalar(poly, scalar):
    scalar %= PRIME
    return clean({m: scalar * c for m, c in poly.items()})


def power(poly, exponent):
    result = dict(ONE)
    base = dict(poly)
    while exponent:
        if exponent & 1:
            result = times(result, base)
        exponent >>= 1
        if exponent:
            base = times(base, base)
    return result


def root_coordinates(multiplicities):
    _, m1, m2, m3, m4, m5 = multiplicities
    inverse = pow(m5, -1, PRIME)
    w = plus(
        plus(times_scalar(ONE, -m1 * inverse),
             times_scalar(X, -m2 * inverse)),
        plus(times_scalar(Y, -m3 * inverse),
             times_scalar(Z, -m4 * inverse)),
    )
    return ({}, dict(ONE), dict(X), dict(Y), dict(Z), w)


def taylor_hasse_equation(multiplicities, witness, order):
    """Independently compute [T^order] f(alpha_witness+T)."""
    roots = root_coordinates(multiplicities)
    target = order - multiplicities[witness]
    if target < 0:
        raise ValueError("an order below the witness-root multiplicity cannot witness")
    coefficients = [dict(ONE)] + [{} for _ in range(target)]
    for other in range(6):
        if other == witness:
            continue
        difference = minus(roots[witness], roots[other])
        multiplicity = multiplicities[other]
        factor = [
            times_scalar(
                power(difference, multiplicity - exponent),
                math.comb(multiplicity, exponent),
            )
            for exponent in range(min(multiplicity, target) + 1)
        ]
        updated = [{} for _ in range(target + 1)]
        for left_power, left_coefficient in enumerate(coefficients):
            for right_power, right_coefficient in enumerate(factor):
                if left_power + right_power <= target:
                    updated[left_power + right_power] = plus(
                        updated[left_power + right_power],
                        times(left_coefficient, right_coefficient),
                    )
        coefficients = updated
    return coefficients[target]


def canonical_assignments(multiplicities):
    actions = []
    for permutation in permutations(range(2, 6)):
        if all(
            multiplicities[index] == multiplicities[permutation[index - 2]]
            for index in range(2, 6)
        ):
            action = {index: index for index in range(6)}
            action.update(dict(zip(range(2, 6), permutation)))
            actions.append(action)
    if not actions:
        raise AssertionError("identity stabilizer action missing")
    return tuple(sorted({
        min(tuple(action[label] for label in assignment) for action in actions)
        for assignment in product(range(6), repeat=4)
    }))


def decode_polynomial(encoded):
    poly = {}
    for row in encoded:
        if len(row) != 4:
            raise ValueError("a serialized monomial must have four integers")
        x, y, z, coefficient = map(int, row)
        monomial = (x, y, z)
        if min(monomial) < 0:
            raise ValueError("negative monomial exponent")
        if monomial in poly:
            raise ValueError("duplicate serialized monomial")
        if coefficient % PRIME:
            poly[monomial] = coefficient % PRIME
    return poly


def verify_identity(record):
    witnesses = tuple(record["witnesses_for_orders_18_17_16_15"])
    if len(witnesses) != 4 or any(not 0 <= w < 6 for w in witnesses):
        raise ValueError("invalid witness tuple")
    multiplicities = tuple(record["multiplicities"])
    if len(multiplicities) != 6 or sum(multiplicities) != 20:
        raise ValueError("invalid multiplicity chart")
    equations = tuple(
        taylor_hasse_equation(multiplicities, witness, order)
        for witness, order in zip(witnesses, ORDERS)
    )
    multipliers = tuple(decode_polynomial(poly) for poly in record["q"])
    if len(multipliers) != 4:
        raise ValueError("Bezout identity must have four multipliers")
    total = {}
    for multiplier, equation in zip(multipliers, equations):
        total = plus(total, times(multiplier, equation))
    return total == ONE


def expected_records():
    expected = set()
    for profile, multiplicities, count in PROFILE_CHARTS:
        assignments = canonical_assignments(multiplicities)
        if len(assignments) != count:
            raise AssertionError(
                f"{profile} {multiplicities}: expected {count} orbits, got {len(assignments)}"
            )
        chart = sum(
            1 for p, _m, _c in PROFILE_CHARTS[:PROFILE_CHARTS.index((profile, multiplicities, count))]
            if p == profile
        ) + 1
        for witnesses in assignments:
            expected.add((profile, chart, multiplicities, witnesses))
    return expected


def verify_file(path: Path):
    expected = expected_records()
    seen = set()
    count = 0
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                raise ValueError(f"blank JSONL line at {line_number}")
            record = json.loads(line)
            profile = str(record["profile"])
            chart = int(record["chart"])
            multiplicities = tuple(map(int, record["multiplicities"]))
            witnesses = tuple(map(
                int, record["witnesses_for_orders_18_17_16_15"]
            ))
            key = (profile, chart, multiplicities, witnesses)
            if key not in expected:
                raise ValueError(f"unexpected chart/witness record at line {line_number}: {key}")
            if key in seen:
                raise ValueError(f"duplicate chart/witness record at line {line_number}: {key}")
            if not verify_identity(record):
                raise AssertionError(
                    f"invalid Bezout identity at line {line_number}: {key}"
                )
            seen.add(key)
            count += 1
            if count % 250 == 0:
                print(f"verified {count}/{len(expected)} identities", flush=True)

    missing = expected - seen
    if missing:
        first = next(iter(missing))
        raise AssertionError(f"{len(missing)} expected identities missing; first={first}")
    if count != 4047:
        raise AssertionError(f"expected 4047 records, verified {count}")
    print(
        "PASS: independently verified all 4,047 Bezout identities over F_19 "
        "from direct Taylor/Hasse expansions"
    )
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", type=Path)
    args = parser.parse_args()
    verify_file(args.certificates)


if __name__ == "__main__":
    main()
