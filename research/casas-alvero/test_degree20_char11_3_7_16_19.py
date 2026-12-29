import unittest
import sympy as sp

from degree20_char11_3_7_16_19 import (
    P,
    SUPPORT,
    VARIABLES,
    X,
    build_polynomial,
    coefficient_recurrence,
    hasse_derivative,
    singular_input,
    verify_recurrence,
    witness_equations,
)


class RemainingChar11FourTermSupportTests(unittest.TestCase):
    def test_support_and_active_orders(self):
        self.assertEqual(SUPPORT, (3, 7, 16, 19))
        self.assertEqual(tuple(20-m for m in SUPPORT), (17, 13, 4, 1))

    def test_recurrence_is_exactly_the_hasse_condition(self):
        verify_recurrence()

    def test_four_root_equations_are_polynomial_and_nonzero(self):
        equations = witness_equations()
        self.assertEqual(len(equations), 4)
        for equation in equations:
            self.assertNotEqual(
                sp.Poly(equation, *VARIABLES, modulus=P),
                sp.Poly(0, *VARIABLES, modulus=P),
            )

    def test_origin_handles_all_inactive_orders(self):
        coefficients = coefficient_recurrence()
        f = build_polynomial(coefficients)
        for order in range(1, 20):
            if order not in (1, 4, 13, 17):
                self.assertEqual(
                    sp.Poly(
                        hasse_derivative(f, order).subs(X, 0),
                        X,
                        modulus=P,
                    ),
                    sp.Poly(0, X, modulus=P),
                )

    def test_singular_input_contains_all_four_equations_and_unit_test(self):
        source = singular_input()
        self.assertIn("ring ca = 11, (x,y,z), dp;", source)
        self.assertIn("ideal G = std(I);", source)
        self.assertIn("RESULT_UNIT", source)
        self.assertIn("RESULT_NONUNIT", source)


if __name__ == "__main__":
    unittest.main(verbosity=2)
