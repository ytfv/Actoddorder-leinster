#!/usr/bin/env python3
"""Exact audit for the exactly-two-interior-label reduction.

Requires SymPy 1.14.0.  All polynomial gcd computations are over QQ.
The finite audit is evidence for a candidate universal coprimality lemma;
it is not a proof of that lemma.
"""

from __future__ import annotations

import argparse
import random
from math import comb
from typing import Iterable

try:
    import sympy as sp
except ImportError as exc:  # pragma: no cover - dependency message
    raise SystemExit(
        "This exact audit requires SymPy; install sympy==1.14.0."
    ) from exc


def trim(coefficients: Iterable[int]) -> list[int]:
    """Trim trailing zeros from an ascending-coefficient list."""
    result = list(coefficients)
    if not result:
        return [0]
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def u_values(delta: int, mask: int) -> list[int]:
    """Return u_0,...,u_delta; bit m-2 records whether m belongs to T."""
    if delta < 2:
        raise ValueError("delta must be at least 2")
    if mask < 0 or mask >= (1 << (delta - 1)):
        raise ValueError("mask does not encode a subset of {2,...,delta}")

    values = [1, 0]
    for m in range(2, delta + 1):
        if (mask >> (m - 2)) & 1:
            values.append(-sum(comb(m, j) * values[j] for j in range(m)))
        else:
            values.append(0)
    return values


def pair_polynomial_coefficients(
    n: int, delta: int, mask: int
) -> tuple[list[int], list[int], list[int]]:
    """Build ascending coefficients of A and B from (7) and (8)."""
    if n < 3 or not 2 <= delta < n:
        raise ValueError("require n >= 3 and 2 <= delta < n")

    u = u_values(delta, mask)

    # A_j = binom(n,j) binom(n-j-1,delta-j) u_j.
    a = [
        comb(n, j) * comb(n - j - 1, delta - j) * u[j]
        for j in range(delta + 1)
    ]

    # Expand B exactly:
    # sum_j binom(n,j)u_j Z^j
    #   * sum_l binom(n-j,l)(Z-1)^(delta-j-l).
    b = [0] * (delta + 1)
    for j, u_j in enumerate(u):
        if u_j == 0:
            continue
        base = comb(n, j) * u_j
        for ell in range(delta - j + 1):
            factor = base * comb(n - j, ell)
            power = delta - j - ell
            for q in range(power + 1):
                b[j + q] += (
                    factor
                    * comb(power, q)
                    * (-1) ** (power - q)
                )

    return trim(a), trim(b), u


def as_rational_polynomial(coefficients: list[int], variable):
    """Convert ascending integer coefficients to an exact QQ polynomial."""
    return sp.Poly.from_list(
        list(reversed(trim(coefficients))),
        gens=variable,
        domain=sp.QQ,
    )


def common_gcd_degree(a: list[int], b: list[int]) -> int:
    """Degree of gcd(A,B) in QQ[Z]."""
    z = sp.Symbol("Z")
    pa = as_rational_polynomial(a, z)
    pb = as_rational_polynomial(b, z)
    return sp.gcd(pa, pb).degree()


def add_scaled(destination: list[int], source: list[int], scale: int) -> list[int]:
    """In-place destination += scale*source for ascending coefficients."""
    if len(destination) < len(source):
        destination.extend([0] * (len(source) - len(destination)))
    for index, coefficient in enumerate(source):
        destination[index] += scale * coefficient
    return destination


def multiply_polynomials(a: list[int], b: list[int]) -> list[int]:
    """Multiply two ascending-coefficient integer polynomials."""
    result = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            result[i + j] += ai * bj
    return trim(result)


def shift_by_power_z(a: list[int], power: int) -> list[int]:
    """Return Z^power times an ascending-coefficient polynomial."""
    return [0] * power + list(a)


def direct_triangular_coefficients(
    n: int, delta: int, mask: int
) -> list[list[int]]:
    """Reconstruct b_m(Z) directly from the original witness recurrence."""
    u = u_values(delta, mask)
    b: list[list[int]] = [[1], [0]]

    # Low indices: b_m(Z) = u_m Z^m.
    for m in range(2, delta + 1):
        if (mask >> (m - 2)) & 1:
            coefficient = [0] * (m + 1)
            coefficient[m] = u[m]
        else:
            coefficient = [0]
        b.append(coefficient)

    # High indices: F_m(1)=0, so b_m=-sum_{j<m} binom(m,j)b_j.
    for m in range(delta + 1, n + 1):
        coefficient = [0]
        for j in range(m):
            coefficient = add_scaled(
                coefficient, b[j], -comb(m, j)
            )
        b.append(trim(coefficient))

    return b


def verify_reduction_identities(n: int, delta: int, mask: int) -> bool:
    """Independently verify the exact f(0) and f(Z) identities."""
    a, bpoly, _ = pair_polynomial_coefficients(n, delta, mask)
    b_coefficients = direct_triangular_coefficients(n, delta, mask)

    sign = (-1) ** (n + delta)
    expected_at_zero = trim([sign * value for value in a])
    actual_at_zero = trim(b_coefficients[n])
    if actual_at_zero != expected_at_zero:
        return False

    # f(Z) = sum_j binom(n,j)b_j(Z) Z^(n-j).
    actual_at_z = [0]
    for j, bj in enumerate(b_coefficients):
        actual_at_z = add_scaled(
            actual_at_z,
            shift_by_power_z(bj, n - j),
            comb(n, j),
        )
    actual_at_z = trim(actual_at_z)

    # f(Z) = (Z-1)^(n-delta) B(Z).
    exponent = n - delta
    factor = [
        (-1) ** (exponent - k) * comb(exponent, k)
        for k in range(exponent + 1)
    ]
    expected_at_z = multiply_polynomials(factor, bpoly)
    return actual_at_z == expected_at_z


def audit_direct_identities(max_degree: int = 9) -> int:
    """Check the coefficient identities exhaustively through max_degree."""
    checked = 0
    for n in range(3, max_degree + 1):
        for delta in range(2, n):
            for mask in range(1 << (delta - 1)):
                if not verify_reduction_identities(n, delta, mask):
                    raise AssertionError(
                        "direct recurrence mismatch: "
                        f"n={n}, delta={delta}, mask={mask}"
                    )
                checked += 1
    return checked


def audit_exhaustive_gcds(max_degree: int = 15) -> tuple[int, dict[int, int]]:
    """Exhaust every T for 3 <= n <= max_degree."""
    checked = 0
    by_degree: dict[int, int] = {}
    for n in range(3, max_degree + 1):
        degree_count = 0
        for delta in range(2, n):
            for mask in range(1 << (delta - 1)):
                a, bpoly, _ = pair_polynomial_coefficients(n, delta, mask)
                gcd_degree = common_gcd_degree(a, bpoly)
                if gcd_degree != 0:
                    raise AssertionError(
                        "candidate coprimality lemma has a finite counterexample: "
                        f"n={n}, delta={delta}, T-mask={mask}, "
                        f"gcd degree={gcd_degree}, A={a}, B={bpoly}"
                    )
                checked += 1
                degree_count += 1
        by_degree[n] = degree_count
    return checked, by_degree


def audit_deterministic_samples() -> int:
    """Check a reproducible supplementary sample beyond the exhaustive range."""
    rng = random.Random(20261229)
    checked = 0
    degrees = list(range(16, 31)) + [40, 50]
    for n in degrees:
        deltas = sorted(
            set([2, 3, 4, 5, 6, 8, 10, 12, 14, min(n - 1, 15), n - 1])
        )
        for delta in deltas:
            if not 2 <= delta < n:
                continue
            for _ in range(8):
                mask = rng.randrange(1 << (delta - 1))
                a, bpoly, _ = pair_polynomial_coefficients(n, delta, mask)
                gcd_degree = common_gcd_degree(a, bpoly)
                if gcd_degree != 0:
                    raise AssertionError(
                        "deterministic sample found a nonconstant gcd: "
                        f"n={n}, delta={delta}, T-mask={mask}, "
                        f"gcd degree={gcd_degree}, A={a}, B={bpoly}"
                    )
                checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--max-degree",
        type=int,
        default=15,
        help="largest n in the exhaustive exact-gcd census (default: 15)",
    )
    parser.add_argument(
        "--skip-samples",
        action="store_true",
        help="skip the fixed-seed supplementary sample for n up to 50",
    )
    args = parser.parse_args()
    if args.max_degree < 3:
        parser.error("--max-degree must be at least 3")

    direct_count = audit_direct_identities(max_degree=min(9, args.max_degree))
    exhaustive_count, by_degree = audit_exhaustive_gcds(args.max_degree)

    print(
        "Direct triangular-recurrence identity checks: "
        f"{direct_count} cases; all exact identities agree."
    )
    print("Exhaustive exact gcd census by degree:")
    for n, count in by_degree.items():
        print(f"  n={n}: {count} subsets T")
    print(
        f"Exhaustive QQ-gcd checks: {exhaustive_count}; "
        "every gcd has degree zero."
    )

    if not args.skip_samples:
        sample_count = audit_deterministic_samples()
        print(
            f"Deterministic supplementary QQ-gcd checks: {sample_count}; "
            "every gcd has degree zero."
        )

    print(
        "No proof of the universal coprimality lemma is supplied: "
        "these are finite exact computations only."
    )


def symbolic_binomial(x, k: int):
    """Polynomial extension of binomial(x,k), valid over QQ(M)."""
    return sp.prod(x - j for j in range(k)) / sp.factorial(k)


def sturm_variations_at(chain, variable, point) -> int:
    """Count sign changes in a Sturm chain at a rational point or +infinity."""
    signs = []
    for polynomial in chain:
        value = (
            sp.Poly(polynomial, variable).LC()
            if point is sp.oo
            else sp.expand(polynomial).subs(variable, point)
        )
        signs.append(1 if value > 0 else -1 if value < 0 else 0)
    nonzero = [sign for sign in signs if sign]
    return sum(
        left * right < 0
        for left, right in zip(nonzero, nonzero[1:])
    )


def audit_symbolic_delta_four() -> None:
    """Prove the candidate A,B coprimality for delta=4 and every M>=2."""
    mvar, zvar, tvar = sp.symbols("M Z t")
    delta = 4

    for mask in range(1 << (delta - 1)):
        n = mvar + delta
        u = u_values(delta, mask)

        a_expr = sum(
            symbolic_binomial(n, j)
            * symbolic_binomial(n - j - 1, delta - j)
            * u[j]
            * zvar**j
            for j in range(delta + 1)
        )
        b_expr = sum(
            symbolic_binomial(n, j)
            * u[j]
            * zvar**j
            * symbolic_binomial(n - j, ell)
            * (zvar - 1)**(delta - j - ell)
            for j in range(delta + 1)
            for ell in range(delta - j + 1)
        )

        a_poly = sp.Poly(
            sp.expand(a_expr), zvar, domain=sp.QQ.frac_field(mvar)
        )
        b_poly = sp.Poly(
            sp.expand(b_expr), zvar, domain=sp.QQ.frac_field(mvar)
        )

        if mask == 0:
            # The empty T gives A(Z)=binom(M+3,4), independent of Z.
            expected = mvar * (mvar + 1) * (mvar + 2) * (mvar + 3) / 24
            assert a_poly.degree() == 0
            assert sp.factor(a_poly.as_expr() - expected) == 0
            # This is nonzero for every integer M>=2.
            continue

        resultant = sp.factor(a_poly.resultant(b_poly))
        numerator, _denominator = sp.fraction(sp.together(resultant))
        shifted = sp.Poly(
            sp.expand(numerator.subs(mvar, tvar + 2)), tvar
        )

        if mask == 5:
            # The unique sign-indefinite resultant. Its real roots are
            # controlled by an exact Sturm chain, not numerical estimates.
            chain = sp.sturm(shifted.as_expr(), tvar)
            variations = [
                sturm_variations_at(chain, tvar, point)
                for point in (0, 1, 2, sp.oo)
            ]
            assert variations == [3, 3, 2, 2], variations
            assert shifted.count_roots(0, 1) == 0
            assert shifted.count_roots(1, 2) == 1
            assert shifted.count_roots(2, sp.oo) == 0
            assert shifted.eval(1) != 0 and shifted.eval(2) != 0
        else:
            coefficient_signs = {
                1 if coefficient > 0
                else -1 if coefficient < 0
                else 0
                for coefficient in shifted.all_coeffs()
            }
            assert coefficient_signs in ({1}, {-1}), (
                mask, coefficient_signs, shifted.as_expr()
            )

    print(
        "Symbolic delta=4 resultant audit: all 8 witness masks excluded "
        "for every integer M>=2; the sole mixed-sign case is settled "
        "by exact Sturm variations [3, 3, 2, 2]."
    )


def audit_symbolic_delta_five_six() -> None:
    """Exclude every witness mask for delta=5,6 and every integer M>=2."""
    mvar, zvar, tvar = sp.symbols("M Z t")
    expected = {
        5: (10, [8, 7, 7, 7, 7, 7]),
        6: (20, [12, 11, 11, 10, 10, 10]),
    }
    interval_endpoints = (0, 1, 2, 3, 4, sp.oo)

    for delta, (exceptional_mask, expected_variations) in expected.items():
        exceptional_seen = 0
        checked = 0
        n = mvar + delta
        for mask in range(1 << (delta - 1)):
            u = u_values(delta, mask)
            a_expr = sum(
                symbolic_binomial(n, j)
                * symbolic_binomial(n - j - 1, delta - j)
                * u[j]
                * zvar**j
                for j in range(delta + 1)
            )
            b_expr = sum(
                symbolic_binomial(n, j)
                * u[j]
                * zvar**j
                * symbolic_binomial(n - j, ell)
                * (zvar - 1)**(delta - j - ell)
                for j in range(delta + 1)
                for ell in range(delta - j + 1)
            )
            a_poly = sp.Poly(
                sp.expand(a_expr), zvar, domain=sp.QQ.frac_field(mvar)
            )
            b_poly = sp.Poly(
                sp.expand(b_expr), zvar, domain=sp.QQ.frac_field(mvar)
            )
            resultant = sp.factor(a_poly.resultant(b_poly))
            numerator, _denominator = sp.fraction(sp.together(resultant))
            shifted = sp.Poly(
                sp.expand(numerator.subs(mvar, tvar + 2)), tvar
            )

            if mask == exceptional_mask:
                exceptional_seen += 1
                chain = sp.sturm(shifted.as_expr(), tvar)
                variations = [
                    sturm_variations_at(chain, tvar, point)
                    for point in interval_endpoints
                ]
                assert variations == expected_variations, (
                    delta, variations, expected_variations
                )
                if delta == 5:
                    expected_counts = [1, 0, 0, 0, 0]
                else:
                    expected_counts = [1, 0, 1, 0, 0]
                root_counts = [
                    shifted.count_roots(left, right)
                    for left, right in zip(
                        interval_endpoints[:-1], interval_endpoints[1:]
                    )
                ]
                assert root_counts == expected_counts, (
                    delta, root_counts, expected_counts
                )
                for integer in range(5):
                    assert shifted.eval(integer) != 0
            else:
                coefficient_signs = {
                    1 if coefficient > 0
                    else -1 if coefficient < 0
                    else 0
                    for coefficient in shifted.all_coeffs()
                }
                assert coefficient_signs in ({1}, {-1}), (
                    delta, mask, coefficient_signs
                )
            checked += 1

        assert exceptional_seen == 1
        print(
            f"Symbolic delta={delta} resultant audit: checked {checked} "
            f"masks; only exceptional mask {exceptional_mask} uses Sturm, "
            f"with variations {expected_variations}. No integer M>=2 "
            "can make a resultant vanish."
        )


def shift_polynomial_ascending(poly, shift: int) -> list[int]:
    """Coefficients of P(X+shift), stored from constant term upward."""
    if shift < 0:
        raise ValueError("shift must be nonnegative")
    coefficients = [int(poly.nth(j)) for j in range(poly.degree() + 1)]
    shifted = [0] * len(coefficients)
    for degree, coefficient in enumerate(coefficients):
        if coefficient == 0:
            continue
        for power in range(degree + 1):
            shifted[power] += (
                coefficient * comb(degree, power) * shift ** (degree - power)
            )
    return shifted


def sign_variations(coefficients: list[int]) -> int:
    """Descartes sign variations after deleting zero coefficients."""
    signs = [1 if c > 0 else -1 for c in coefficients if c]
    return sum(left != right for left, right in zip(signs, signs[1:]))


def audit_symbolic_delta_seven() -> None:
    """Exclude all 64 witness masks for delta=7 and every integer M>=2.

    For 60 masks, the resultant numerator in t=M-2 already has coefficients
    of one strict sign. Four exceptions are handled without high-degree Sturm
    chains: after an integer translation t=x+K their coefficients all have
    one strict sign, while the finitely many nonnegative integers t<K are
    checked individually. This is an exact Descartes/rational-integer proof.
    """
    mvar, zvar, tvar = sp.symbols("M Z t")
    delta = 7
    exceptional_shifts = {23: 5, 27: 1, 40: 1, 42: 3}
    checked = 0

    for mask in range(1 << (delta - 1)):
        n = mvar + delta
        u = u_values(delta, mask)
        a_expr = sum(
            symbolic_binomial(n, j)
            * symbolic_binomial(n - j - 1, delta - j)
            * u[j]
            * zvar**j
            for j in range(delta + 1)
        )
        b_expr = sum(
            symbolic_binomial(n, j)
            * u[j]
            * zvar**j
            * symbolic_binomial(n - j, ell)
            * (zvar - 1)**(delta - j - ell)
            for j in range(delta + 1)
            for ell in range(delta - j + 1)
        )
        a_poly = sp.Poly(
            sp.expand(a_expr), zvar, domain=sp.QQ.frac_field(mvar)
        )
        b_poly = sp.Poly(
            sp.expand(b_expr), zvar, domain=sp.QQ.frac_field(mvar)
        )
        resultant = sp.factor(a_poly.resultant(b_poly))
        numerator, _denominator = sp.fraction(sp.together(resultant))
        shifted = sp.Poly(
            sp.expand(numerator.subs(mvar, tvar + 2)), tvar
        )

        if mask in exceptional_shifts:
            shift = exceptional_shifts[mask]
            translated = shift_polynomial_ascending(shifted, shift)
            variations = sign_variations(translated)
            assert variations == 0, (mask, shift, variations)
            assert all(c > 0 for c in translated) or all(
                c < 0 for c in translated
            ), (mask, shift, translated)
            for integer in range(shift):
                assert shifted.eval(integer) != 0, (
                    mask, integer, shifted.eval(integer)
                )
            print(
                f"delta=7 mask={mask}: translate t=x+{shift}; "
                f"all translated coefficients have one sign; "
                f"checked t=0,...,{shift-1} separately."
            )
        else:
            coefficient_signs = {
                1 if coefficient > 0
                else -1 if coefficient < 0
                else 0
                for coefficient in shifted.all_coeffs()
            }
            assert coefficient_signs in ({1}, {-1}), (
                mask, coefficient_signs
            )
        checked += 1

    assert checked == 64
    print(
        "Symbolic delta=7 resultant audit: all 64 witness masks excluded "
        "for every integer M>=2 (60 one-sign numerators, 4 exact "
        "integer-shift/Descartes certificates)."
    )


if __name__ == "__main__":
    main()
    audit_symbolic_delta_four()
    audit_symbolic_delta_five_six()
    audit_symbolic_delta_seven()
