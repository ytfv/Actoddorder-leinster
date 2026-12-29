import unittest

import sympy as sp


U, V = sp.symbols("u v")
RESIDUAL_TRIPLES = (
    (3, 4, 19),
    (3, 16, 19),
    (4, 17, 19),
    (16, 17, 19),
)


def triple_equations(support, chart):
    exponents = (0, *support)
    witnesses = []
    variables = iter((U, V))
    for index in range(3):
        witnesses.append(sp.Integer(1) if index == chart else next(variables))

    coefficients = [sp.Integer(1)]
    for k, mk in enumerate(support, start=1):
        theta = witnesses[k - 1]
        coefficient = -sum(
            sp.binomial(20 - mi, mk - mi)
            * coefficients[i]
            * theta ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )
        coefficients.append(sp.expand(coefficient))

    largest = support[-1]
    return [
        sp.expand(
            theta ** largest
            + sum(
                coefficients[i] * theta ** (largest - exponents[i])
                for i in range(1, 4)
            )
        )
        for theta in witnesses
    ]


def pair_chart_has_solution(a, b, p, chart):
    """Exact GF(p) check for a two-index support in either witness chart."""
    ca = int(sp.binomial(20, a)) % p
    cb = int(sp.binomial(20, b)) % p
    cross = int(sp.binomial(20 - a, b - a)) % p
    x = sp.Symbol("x")

    def has_common_root(A, B, variable):
        first = sp.Poly(ca * variable**a + A, variable, modulus=p)
        second = sp.Poly(
            variable**b + A * variable ** (b - a) + B,
            variable,
            modulus=p,
        )
        common = sp.gcd(first, second)
        return common.is_zero or common.degree() > 0

    if chart == "a":
        A = (-ca) % p
        B = sp.Poly(
            -cb * x**b - cross * A * x ** (b - a),
            x,
            modulus=p,
        ).as_expr()
        first = sp.Poly(1 + A + B, x, modulus=p)
        second = sp.Poly(x**b + A * x ** (b - a) + B, x, modulus=p)
        common = sp.gcd(first, second)
        return common.is_zero or common.degree() > 0

    denominator = (1 - cross) % p
    numerator = (cb - 1) % p
    if denominator:
        A = numerator * pow(denominator, -1, p) % p
        B = (-cb - cross * A) % p
        return has_common_root(A, B, x)
    if numerator:
        return False
    # Here A is free over the algebraic closure. Eliminate it using
    # H_{20-a}f(x)=0, rather than enumerating only A in the prime field.
    residual = sp.Poly(
        (1 - ca) * x**b + cross * ca * x**a - cb,
        x,
        modulus=p,
    )
    return residual.is_zero or residual.degree() > 0



def single_support_possible(m, p):
    return int(sp.binomial(20, m)) % p == 1


class FourSupportFiniteFieldChartTests(unittest.TestCase):
    def test_all_three_normalizations_for_residual_triples_mod_13(self):
        for support in RESIDUAL_TRIPLES:
            for chart in range(3):
                basis = sp.groebner(
                    triple_equations(support, chart),
                    U,
                    V,
                    order="grevlex",
                    modulus=13,
                )
                self.assertTrue(
                    any(poly.as_expr() == 1 for poly in basis.polys),
                    msg=f"non-unit ideal for support={support}, chart={chart}",
                )

    def test_two_index_residue_cases_mod_17_in_both_charts(self):
        expected = {
            (2, 19): (False, False),
            (3, 19): (True, False),
            (17, 19): (True, True),
            (18, 19): (False, False),
        }
        for support, chart_results in expected.items():
            actual = tuple(
                pair_chart_has_solution(*support, 17, chart)
                for chart in ("a", "b")
            )
            self.assertEqual(actual, chart_results, msg=f"support={support}")

    def test_all_proper_subsets_of_residual_triples_mod_13(self):
        for support in RESIDUAL_TRIPLES:
            for m in support:
                self.assertFalse(single_support_possible(m, 13), msg=f"singleton={m}")
            for a, b in __import__('itertools').combinations(support, 2):
                for chart in ("a", "b"):
                    self.assertFalse(
                        pair_chart_has_solution(a, b, 13, chart),
                        msg=f"pair={(a, b)}, chart={chart}",
                    )

    def test_single_index_residue_cases_mod_17(self):
        expected = {2: False, 3: True, 17: True, 18: False, 19: False}
        for m, possible in expected.items():
            self.assertEqual(single_support_possible(m, 17), possible)


if __name__ == "__main__":
    unittest.main(verbosity=2)
