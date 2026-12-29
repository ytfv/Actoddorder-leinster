"""Chart-complete GF(23) certificates for degree-20 support (2,3,4,5).

All 18 three-witness charts and all four all-distinct charts have unit
F5B Groebner bases. The valuation specialization lemma is documented in
attack-07-specialization-audit.md.
"""
import unittest
import sympy as sp

from support_scenario_degree20_four_term import (
    X, Y, Z, partitions_of_four_into_three, support4_all_distinct_chart,
)

P = 23
SUPPORT = (2, 3, 4, 5)


def three_witness_chart_equations(support, blocks, chart):
    roots = []
    variables = iter((X, Y))
    for i in range(3):
        roots.append(sp.Integer(1) if i == chart else next(variables))
    theta = [roots[block] for block in blocks]
    exponents = (0, *support)
    coefficients = [sp.Integer(1)]
    for k, mk in enumerate(support, start=1):
        witness = theta[k - 1]
        coefficients.append(sp.expand(-sum(
            sp.binomial(20 - mi, mk - mi)
            * coefficients[i] * witness ** (mk - mi)
            for i, mi in enumerate(exponents[:k])
        )))
    top = support[-1]
    return [
        sp.expand(root ** top + sum(
            coefficients[i + 1] * root ** (top - support[i])
            for i in range(4)
        ))
        for root in roots
    ]


class FourSupportProjectiveChartTests(unittest.TestCase):
    def test_23_does_not_divide_any_degree_20_binomial(self):
        self.assertTrue(sp.isprime(P))
        self.assertTrue(all(
            int(sp.binomial(20, m)) % P != 0 for m in range(1, 20)
        ))

    def test_all_three_witness_patterns_in_all_three_charts(self):
        for blocks in partitions_of_four_into_three():
            for chart in range(3):
                basis = sp.groebner(
                    three_witness_chart_equations(SUPPORT, blocks, chart),
                    X, Y, order="grevlex", modulus=P, method="f5b",
                )
                self.assertTrue(
                    any(poly.as_expr() == 1 for poly in basis.polys),
                    msg=f"non-unit support={SUPPORT}, blocks={blocks}, chart={chart}",
                )

    def test_all_distinct_pattern_in_all_four_charts(self):
        for chart in range(4):
            basis = sp.groebner(
                support4_all_distinct_chart(SUPPORT, chart),
                X, Y, Z, order="grevlex", modulus=P, method="f5b",
            )
            self.assertTrue(
                any(poly.as_expr() == 1 for poly in basis.polys),
                msg=f"non-unit all-distinct support={SUPPORT}, chart={chart}",
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
