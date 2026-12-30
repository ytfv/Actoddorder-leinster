import unittest

from finite_field_ca import (
    binomial_row_mod,
    degree_p_plus_one_counterexample,
    evaluate,
    has_casas_alvero_property_over_algebraic_closure,
    hasse_derivative,
    polynomial_gcd,
)


class FiniteFieldCasasAlveroTests(unittest.TestCase):
    def test_standard_positive_characteristic_counterexamples(self):
        for p in (2, 3, 5, 7, 19):
            with self.subTest(p=p):
                f = degree_p_plus_one_counterexample(p)
                self.assertTrue(has_casas_alvero_property_over_algebraic_closure(f, p))
                self.assertEqual(evaluate(f, 0, p), 0)
                self.assertEqual(evaluate(f, 1, p), 0)
                self.assertEqual(hasse_derivative(f, 1, p), (0,) * p + (1,))
                self.assertEqual(hasse_derivative(f, p, p), (p - 1, 1))

    def test_intermediate_hasse_derivatives_vanish(self):
        for p in (3, 5, 7, 19):
            f = degree_p_plus_one_counterexample(p)
            for order in range(2, p):
                with self.subTest(p=p, order=order):
                    self.assertEqual(hasse_derivative(f, order, p), ())

    def test_degree_twenty_binomial_reduction_modulo_19(self):
        # (1+X)^20 = (1+X^19)(1+X) in F_19[X].
        row = binomial_row_mod(20, 19)
        expected = [0] * 21
        for k in (0, 1, 19, 20):
            expected[k] = 1
        self.assertEqual(row, tuple(expected))

        # The resulting X^19(X-1) is itself a CA polynomial in characteristic 19.
        f = degree_p_plus_one_counterexample(19)
        self.assertEqual(len(f) - 1, 20)
        self.assertTrue(has_casas_alvero_property_over_algebraic_closure(f, 19))
        self.assertEqual(
            polynomial_gcd(f, hasse_derivative(f, 1, 19), 19),
            (0,) * 19 + (1,),
        )
        self.assertEqual(
            polynomial_gcd(f, hasse_derivative(f, 19, 19), 19),
            (18, 1),
        )

    def test_degree_twenty_p5_residue_witness_classes(self):
        # These are the three normalized degree-four Hasse-CA polynomials
        # U(X) over F_5. Orders 1 and 3 are witnessed at the double root;
        # order 2 is witnessed at one of the simple roots.
        quartics = (
            ((0, 3, 0, 1, 1), ((4, 1), (0, 3, 1), (4, 1))),
            ((0, 1, 0, 3, 1), ((2, 1), (0, 4, 1), (2, 1))),
            ((0, 0, 4, 0, 1), ((0, 1), (4, 0, 1), (0, 1))),
        )
        for polynomial, expected_gcds in quartics:
            for order, expected in enumerate(expected_gcds, start=1):
                with self.subTest(polynomial=polynomial, order=order):
                    actual = polynomial_gcd(
                        polynomial,
                        hasse_derivative(polynomial, order, 5),
                        5,
                    )
                    self.assertEqual(actual, expected)

    def test_nonprime_moduli_are_rejected(self):
        with self.assertRaises(ValueError):
            hasse_derivative((1, 0, 1), 1, 4)


if __name__ == "__main__":
    unittest.main(verbosity=2)
