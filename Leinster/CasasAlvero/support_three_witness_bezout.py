#!/usr/bin/env python3
"""Emit explicit finite-field Bezout certificates for support-three systems.

For each of the 816 centred deficiency supports and all six bijective witness
assignments, this script computes polynomials q_1,q_2,q_3 such that
q_1*F_1 + q_2*F_2 + q_3*F_3 = 1 over the selected finite field.

The Buchberger implementation tracks representations throughout reduction.
The output is JSON Lines so a separate, standard-library-only verifier can
check every identity without trusting this implementation or SymPy's Groebner
basis code.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
from collections import deque
from pathlib import Path
from typing import TypeAlias

Monomial: TypeAlias = tuple[int, int]
Poly: TypeAlias = dict[Monomial, int]
Representation: TypeAlias = tuple[Poly, Poly, Poly]

DEGREE = 20
ASSIGNMENTS = tuple(itertools.permutations((1, 2, 3)))


def clean(poly: Poly, prime: int) -> Poly:
    return {m: c % prime for m, c in poly.items() if c % prime}


def add(a: Poly, b: Poly, prime: int) -> Poly:
    out = dict(a)
    for monomial, coefficient in b.items():
        out[monomial] = (out.get(monomial, 0) + coefficient) % prime
    return clean(out, prime)


def subtract(a: Poly, b: Poly, prime: int) -> Poly:
    return add(a, {m: -c for m, c in b.items()}, prime)


def scale(poly: Poly, scalar: int, prime: int) -> Poly:
    return clean({m: scalar * c for m, c in poly.items()}, prime)


def multiply_monomial(
    poly: Poly, monomial: Monomial, scalar: int, prime: int
) -> Poly:
    du, dv = monomial
    return clean(
        {(u + du, v + dv): scalar * c
         for (u, v), c in poly.items()},
        prime,
    )


def multiply(a: Poly, b: Poly, prime: int) -> Poly:
    out: Poly = {}
    for (u1, v1), c1 in a.items():
        for (u2, v2), c2 in b.items():
            monomial = (u1 + u2, v1 + v2)
            out[monomial] = (
                out.get(monomial, 0) + c1 * c2
            ) % prime
    return clean(out, prime)


def leading_monomial(poly: Poly) -> Monomial:
    if not poly:
        raise ValueError("zero polynomial has no leading monomial")
    # Graded reverse lexicographic order in variables (u,v).
    return max(poly, key=lambda m: (m[0] + m[1], -m[1]))


def leading_coefficient(poly: Poly) -> int:
    return poly[leading_monomial(poly)]


def monomial_divides(divisor: Monomial, dividend: Monomial) -> bool:
    return divisor[0] <= dividend[0] and divisor[1] <= dividend[1]


def monomial_lcm(a: Monomial, b: Monomial) -> Monomial:
    return max(a[0], b[0]), max(a[1], b[1])


def monomial_quotient(a: Monomial, b: Monomial) -> Monomial:
    return a[0] - b[0], a[1] - b[1]


def rep_subtract(
    a: Representation, b: Representation, prime: int
) -> Representation:
    return tuple(subtract(x, y, prime) for x, y in zip(a, b))  # type: ignore[return-value]


def rep_scale(
    rep: Representation, scalar: int, prime: int
) -> Representation:
    return tuple(scale(poly, scalar, prime) for poly in rep)  # type: ignore[return-value]


def rep_multiply_monomial(
    rep: Representation, monomial: Monomial, scalar: int, prime: int
) -> Representation:
    return tuple(
        multiply_monomial(poly, monomial, scalar, prime) for poly in rep
    )  # type: ignore[return-value]


def shift_by_witness_power(
    poly: Poly, witness_label: int, exponent: int, prime: int
) -> Poly:
    """Multiply by theta^exponent, where theta is 1, u, or v."""
    if witness_label == 1:
        return dict(poly)
    if witness_label == 2:
        return multiply_monomial(poly, (exponent, 0), 1, prime)
    if witness_label == 3:
        return multiply_monomial(poly, (0, exponent), 1, prime)
    raise ValueError(f"invalid witness label {witness_label}")


def build_equations(
    support: tuple[int, int, int],
    assignment: tuple[int, int, int],
    prime: int,
) -> tuple[Poly, Poly, Poly]:
    """Build the three root equations from the triangular Hasse recurrence."""
    coefficients: dict[int, Poly] = {0: {(0, 0): 1}}
    for deficiency, witness_label in zip(support, assignment):
        total: Poly = {}
        for previous, coefficient in coefficients.items():
            term = shift_by_witness_power(
                coefficient, witness_label, deficiency - previous, prime
            )
            total = add(
                total,
                scale(term, __import__("math").comb(
                    DEGREE - previous, deficiency - previous
                ), prime),
                prime,
            )
        coefficients[deficiency] = scale(total, -1, prime)

    equations: list[Poly] = []
    for witness_label in (1, 2, 3):
        value: Poly = {}
        for deficiency, coefficient in coefficients.items():
            term = shift_by_witness_power(
                coefficient, witness_label, DEGREE - deficiency, prime
            )
            value = add(value, term, prime)
        equations.append(value)
    return tuple(equations)  # type: ignore[return-value]


def reduce_with_basis(
    target: Poly,
    target_representation: Representation,
    basis: list[Poly],
    basis_representations: list[Representation],
    prime: int,
) -> tuple[Poly, Representation]:
    """Divide target by the ordered basis and track the remainder identity."""
    current = dict(target)
    representation = target_representation
    remainder: Poly = {}

    while current:
        monomial = leading_monomial(current)
        coefficient = current[monomial]
        reduced = False

        for divisor, divisor_representation in zip(
            basis, basis_representations
        ):
            divisor_lm = leading_monomial(divisor)
            if not monomial_divides(divisor_lm, monomial):
                continue

            factor = (
                coefficient * pow(leading_coefficient(divisor), -1, prime)
            ) % prime
            quotient_monomial = monomial_quotient(monomial, divisor_lm)
            current = subtract(
                current,
                multiply_monomial(
                    divisor, quotient_monomial, factor, prime
                ),
                prime,
            )
            representation = rep_subtract(
                representation,
                rep_multiply_monomial(
                    divisor_representation,
                    quotient_monomial,
                    factor,
                    prime,
                ),
                prime,
            )
            reduced = True
            break

        if not reduced:
            term = {monomial: coefficient}
            current = subtract(current, term, prime)
            remainder = add(remainder, term, prime)

    # The tracked representation evaluates to the final remainder.
    return remainder, representation


def buchberger_certificate(
    equations: tuple[Poly, Poly, Poly],
    prime: int,
    max_pairs: int = 200_000,
) -> tuple[Representation, int, int]:
    """Return a tracked Buchberger certificate for 1, or raise on failure."""
    basis: list[Poly] = []
    basis_representations: list[Representation] = []

    for index, equation in enumerate(equations):
        if not equation:
            continue
        inverse_lc = pow(leading_coefficient(equation), -1, prime)
        normalized = scale(equation, inverse_lc, prime)
        representation_parts: list[Poly] = [{}, {}, {}]
        representation_parts[index] = {(0, 0): inverse_lc}
        representation = tuple(representation_parts)  # type: ignore[assignment]
        basis.append(normalized)
        basis_representations.append(representation)

        if len(normalized) == 1 and (0, 0) in normalized:
            return (
                rep_scale(representation, pow(normalized[(0, 0)], -1, prime), prime),
                len(basis),
                0,
            )

    if not basis:
        raise RuntimeError("all three witness equations are zero")

    pairs = deque(itertools.combinations(range(len(basis)), 2))
    processed_pairs = 0

    while pairs:
        i, j = pairs.popleft()
        processed_pairs += 1
        if processed_pairs > max_pairs:
            raise RuntimeError(f"Buchberger pair limit {max_pairs} exceeded")

        lm_i = leading_monomial(basis[i])
        lm_j = leading_monomial(basis[j])

        # Buchberger's product criterion: skip only when gcd(LM_i, LM_j)=1.
        if min(lm_i[0], lm_j[0]) == 0 and min(lm_i[1], lm_j[1]) == 0:
            continue

        common_multiple = monomial_lcm(lm_i, lm_j)
        quotient_i = monomial_quotient(common_multiple, lm_i)
        quotient_j = monomial_quotient(common_multiple, lm_j)

        s_polynomial = subtract(
            multiply_monomial(basis[i], quotient_i, 1, prime),
            multiply_monomial(basis[j], quotient_j, 1, prime),
            prime,
        )
        s_representation = rep_subtract(
            rep_multiply_monomial(
                basis_representations[i], quotient_i, 1, prime
            ),
            rep_multiply_monomial(
                basis_representations[j], quotient_j, 1, prime
            ),
            prime,
        )

        remainder, remainder_representation = reduce_with_basis(
            s_polynomial,
            s_representation,
            basis,
            basis_representations,
            prime,
        )

        if not remainder:
            continue

        inverse_lc = pow(leading_coefficient(remainder), -1, prime)
        new_polynomial = scale(remainder, inverse_lc, prime)
        new_representation = rep_scale(
            remainder_representation, inverse_lc, prime
        )
        new_index = len(basis)
        basis.append(new_polynomial)
        basis_representations.append(new_representation)

        if len(new_polynomial) == 1 and (0, 0) in new_polynomial:
            return new_representation, len(basis), processed_pairs

        for old_index in range(new_index):
            pairs.append((old_index, new_index))

    raise RuntimeError(
        "Buchberger completed without finding 1; selected finite-field "
        "ideal may not be the unit ideal or an implementation bug is present"
    )


def evaluate_representation(
    representation: Representation,
    equations: tuple[Poly, Poly, Poly],
    prime: int,
) -> Poly:
    total: Poly = {}
    for multiplier, equation in zip(representation, equations):
        total = add(total, multiply(multiplier, equation, prime), prime)
    return total


def serialize_poly(poly: Poly) -> list[list[int]]:
    return [
        [u, v, coefficient]
        for (u, v), coefficient in sorted(
            poly.items(), key=lambda item: (item[0][0] + item[0][1], -item[0][1])
        )
    ]


def read_prime_table(path: Path) -> list[tuple[tuple[int, int, int], int]]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    supports = list(itertools.combinations(range(2, DEGREE), 3))
    actual = [
        (int(row["m1"]), int(row["m2"]), int(row["m3"])) for row in rows
    ]
    if actual != supports:
        raise ValueError("prime table does not contain all 816 supports in order")
    return [
        ((int(row["m1"]), int(row["m2"]), int(row["m3"])), int(row["prime"]))
        for row in rows
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--table", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-pairs", type=int, default=200_000)
    args = parser.parse_args()

    table = read_prime_table(args.table)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    total = 0
    pair_total = 0

    with args.output.open("w", encoding="utf-8") as output:
        for row_number, (support, prime) in enumerate(table, start=1):
            for assignment in ASSIGNMENTS:
                equations = build_equations(support, assignment, prime)
                certificate, basis_size, pair_count = buchberger_certificate(
                    equations, prime, args.max_pairs
                )
                identity = evaluate_representation(
                    certificate, equations, prime
                )
                if identity != {(0, 0): 1}:
                    raise AssertionError(
                        f"internal certificate error for {support}, "
                        f"p={prime}, assignment={assignment}: {identity}"
                    )

                record = {
                    "support": list(support),
                    "prime": prime,
                    "assignment": list(assignment),
                    "q": [serialize_poly(poly) for poly in certificate],
                }
                output.write(json.dumps(record, separators=(",", ":")) + "\n")
                total += 1
                pair_total += pair_count

            if row_number % 50 == 0:
                output.flush()
                print(
                    f"generated {total}/4896 certificates "
                    f"({row_number}/816 supports); "
                    f"processed pairs={pair_total}",
                    flush=True,
                )

    if total != 816 * len(ASSIGNMENTS):
        raise AssertionError(f"expected 4896 certificates, wrote {total}")
    print(
        f"PASS: emitted {total} explicit Bezout certificates; "
        f"total Buchberger pairs={pair_total}"
    )
    print(f"Certificate file: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
