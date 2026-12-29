"""Exclude four-root degree-20 CA profiles using only orders 19, 18 and 17.

The argument is conditional on the published/preprint input that every root
of a hypothetical degree-20 counterexample has multiplicity at most 6.
All coefficient calculations are exact; the final coprimality certificate
is reduced modulo 19 and independently recomputed in F_19[x].
"""

from __future__ import annotations

from itertools import permutations

import sympy as sp

from degree20_multiplicity_profiles import four_root_profiles

X = sp.symbols("x")
CERTIFICATE_PRIME = 19


def canonical_ordered_profiles() -> list[tuple[int, int, int, int]]:
    """All ordered (centroid, normalized, free, free) multiplicities.

    Swapping the final two free roots only changes the affine parameter x,
    so impose m_3 <= m_4 to retain one representative.
    """
    cases = set()
    for profile in four_root_profiles():
        for ordered in permutations(profile):
            if ordered[2] <= ordered[3]:
                cases.add(tuple(ordered))
    return sorted(cases)


def elementary_symmetric(values: list[sp.Expr], order: int) -> sp.Expr:
    """Compute e_order by the descending elementary-symmetric recurrence."""
    e = [sp.Integer(1)] + [sp.Integer(0)] * order
    for value in values:
        for k in range(order, 0, -1):
            e[k] = sp.expand(e[k] + value * e[k - 1])
    return sp.expand(e[order])


def exact_obstruction_polynomials(
    multiplicities: tuple[int, int, int, int],
) -> tuple[sp.Poly, sp.Poly]:
    """Return P_2 and P_3 after centroid and affine normalization.

    The four distinct roots are 0, 1, x, y, where
        m_2 + m_3*x + m_4*y = 0.
    For root j, Delta_j contains m_l copies of alpha_j-alpha_l
    for each l != j. The CA conditions of orders 18 and 17 imply
    P_2(x)=P_3(x)=0, where P_s=product_j e_s(Delta_j).
    """
    _, m2, m3, m4 = multiplicities
    y = sp.Rational(-m2, m4) - sp.Rational(m3, m4) * X
    roots = [sp.Integer(0), sp.Integer(1), X, y]

    elementary: dict[tuple[int, int], sp.Expr] = {}
    for j in range(4):
        differences: list[sp.Expr] = []
        for ell in range(4):
            if ell != j:
                differences.extend(
                    [sp.expand(roots[j] - roots[ell])] * multiplicities[ell]
                )
        for order in (2, 3):
            elementary[j, order] = elementary_symmetric(differences, order)

    products = {}
    for order in (2, 3):
        products[order] = sp.Poly(
            sp.expand(sp.prod(elementary[j, order] for j in range(4))),
            X,
            domain=sp.QQ,
        )
    return products[2], products[3]


def primitive_integer_polynomial(poly: sp.Poly) -> sp.Poly:
    """Clear rational denominators and remove integer content."""
    _, integer_poly = poly.clear_denoms(convert=True)
    _, primitive = integer_poly.primitive()
    if primitive.LC() < 0:
        primitive = -primitive
    return primitive


def _trim_mod(poly: tuple[int, ...] | list[int], prime: int) -> tuple[int, ...]:
    values = [int(c) % prime for c in poly]
    while values and values[-1] == 0:
        values.pop()
    return tuple(values)


def _add_mod(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    return _trim_mod(
        [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
         for i in range(max(len(a), len(b)))],
        p,
    )


def _neg_mod(a: tuple[int, ...], p: int) -> tuple[int, ...]:
    return _trim_mod([-c for c in a], p)


def _sub_mod(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    return _add_mod(a, _neg_mod(b, p), p)


def _mul_mod(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] = (out[i + j] + ai * bj) % p
    return _trim_mod(out, p)


def _divmod_mod(
    dividend: tuple[int, ...], divisor: tuple[int, ...], p: int
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    a = list(_trim_mod(dividend, p))
    b = _trim_mod(divisor, p)
    if not b:
        raise ZeroDivisionError
    quotient = [0] * max(0, len(a) - len(b) + 1)
    inverse_lc = pow(b[-1], -1, p)
    while len(a) >= len(b) and a:
        shift = len(a) - len(b)
        coefficient = a[-1] * inverse_lc % p
        quotient[shift] = coefficient
        for i, value in enumerate(b):
            a[shift + i] = (a[shift + i] - coefficient * value) % p
        while a and a[-1] == 0:
            a.pop()
    return _trim_mod(quotient, p), _trim_mod(a, p)


def _gcd_mod(a: tuple[int, ...], b: tuple[int, ...], p: int) -> tuple[int, ...]:
    a = _trim_mod(a, p)
    b = _trim_mod(b, p)
    while b:
        _, remainder = _divmod_mod(a, b, p)
        a, b = b, remainder
    if not a:
        return ()
    inverse_lc = pow(a[-1], -1, p)
    return _trim_mod([c * inverse_lc for c in a], p)


def _elementary_symmetric_mod(
    values: list[tuple[int, ...]], order: int, p: int
) -> tuple[int, ...]:
    e = [(1,)] + [()] * order
    for value in values:
        for k in range(order, 0, -1):
            e[k] = _add_mod(e[k], _mul_mod(value, e[k - 1], p), p)
    return e[order]


def direct_modular_obstruction_polynomials(
    multiplicities: tuple[int, int, int, int], prime: int = CERTIFICATE_PRIME
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Independently construct P_2,P_3 directly over F_prime."""
    _, m2, m3, m4 = multiplicities
    inverse_m4 = pow(m4, -1, prime)
    roots = [
        (),
        (1,),
        (0, 1),
        ((-m2 * inverse_m4) % prime, (-m3 * inverse_m4) % prime),
    ]

    elementary: dict[tuple[int, int], tuple[int, ...]] = {}
    for j in range(4):
        differences: list[tuple[int, ...]] = []
        for ell in range(4):
            if ell != j:
                difference = _sub_mod(roots[j], roots[ell], prime)
                differences.extend([difference] * multiplicities[ell])
        for order in (2, 3):
            elementary[j, order] = _elementary_symmetric_mod(
                differences, order, prime
            )

    products = {}
    for order in (2, 3):
        product = (1,)
        for j in range(4):
            product = _mul_mod(product, elementary[j, order], prime)
        products[order] = product
    return products[2], products[3]


def _primitive_mod(poly: sp.Poly, prime: int) -> tuple[int, ...]:
    integer_poly = primitive_integer_polynomial(poly)
    return _trim_mod(tuple(reversed([int(c) for c in integer_poly.all_coeffs()])), prime)


def _proportional_mod(
    a: tuple[int, ...], b: tuple[int, ...], prime: int
) -> bool:
    if len(a) != len(b) or not a or not b:
        return False
    pivot = next((i for i, value in enumerate(b) if value % prime), None)
    if pivot is None:
        return False
    scale = a[pivot] * pow(b[pivot], -1, prime) % prime
    return all((a[i] - scale * b[i]) % prime == 0 for i in range(len(a)))



def _resultant_mod(
    a: tuple[int, ...], b: tuple[int, ...], prime: int
) -> int:
    """Compute the Sylvester determinant directly in F_prime."""
    a = _trim_mod(a, prime)
    b = _trim_mod(b, prime)
    if not a or not b:
        return 0
    degree_a = len(a) - 1
    degree_b = len(b) - 1
    a_desc = list(reversed(a))
    b_desc = list(reversed(b))
    matrix = []
    for shift in range(degree_b):
        matrix.append(
            [0] * shift + a_desc + [0] * (degree_b - 1 - shift)
        )
    for shift in range(degree_a):
        matrix.append(
            [0] * shift + b_desc + [0] * (degree_a - 1 - shift)
        )

    determinant = 1
    size = degree_a + degree_b
    for column in range(size):
        pivot = next(
            (row for row in range(column, size)
             if matrix[row][column] % prime),
            None,
        )
        if pivot is None:
            return 0
        if pivot != column:
            matrix[column], matrix[pivot] = matrix[pivot], matrix[column]
            determinant = -determinant % prime
        pivot_value = matrix[column][column] % prime
        determinant = determinant * pivot_value % prime
        inverse_pivot = pow(pivot_value, -1, prime)
        for row in range(column + 1, size):
            factor = matrix[row][column] * inverse_pivot % prime
            if factor:
                for j in range(column, size):
                    matrix[row][j] = (
                        matrix[row][j] - factor * matrix[column][j]
                    ) % prime
    return determinant % prime


def certificate_rows() -> list[dict[str, int | tuple[int, ...]]]:
    """Return the 22 exact/modular certificates."""
    p = CERTIFICATE_PRIME
    rows = []
    for multiplicities in canonical_ordered_profiles():
        p2, p3 = exact_obstruction_polynomials(multiplicities)
        p2_mod = _primitive_mod(p2, p)
        p3_mod = _primitive_mod(p3, p)

        direct_p2, direct_p3 = direct_modular_obstruction_polynomials(
            multiplicities, p
        )
        assert _proportional_mod(p2_mod, direct_p2, p)
        assert _proportional_mod(p3_mod, direct_p3, p)

        gcd = _gcd_mod(p2_mod, p3_mod, p)
        assert len(gcd) == 1, (multiplicities, p2_mod, p3_mod, gcd)
        resultant = _resultant_mod(p2_mod, p3_mod, p)
        assert resultant != 0, (multiplicities, p2_mod, p3_mod)
        assert len(p2_mod) - 1 == p2.degree()
        assert len(p3_mod) - 1 == p3.degree()

        rows.append(
            {
                "multiplicities": multiplicities,
                "degree_P2": p2.degree(),
                "degree_P3": p3.degree(),
                "leading_P2_mod_19": p2_mod[-1],
                "leading_P3_mod_19": p3_mod[-1],
                "gcd_degree_mod_19": len(gcd) - 1,
                "resultant_mod_19": resultant,
            }
        )
    return rows


def main() -> None:
    rows = certificate_rows()
    assert len(rows) == 22
    degree_pairs = {
        (row["degree_P2"], row["degree_P3"]) for row in rows
    }
    assert degree_pairs == {(8, 10), (8, 12)}
    print("four-root multiplicity assignments:", len(rows))
    print("degree pairs:", sorted(degree_pairs))
    for row in rows:
        print(
            row["multiplicities"],
            "deg=", (row["degree_P2"], row["degree_P3"]),
            "lc mod 19=", (
                row["leading_P2_mod_19"],
                row["leading_P3_mod_19"],
            ),
            "gcd degree=", row["gcd_degree_mod_19"],
            "resultant mod 19=", row["resultant_mod_19"],
        )
    print("PASS")


if __name__ == "__main__":
    main()
