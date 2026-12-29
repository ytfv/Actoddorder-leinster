"""Fast indexing regressions for the next degree-20 support-four families."""
import unittest

import sympy as sp

from degree20_support_four_high_exponent_families import centred_support
from degree20_support_four_t9_t10_families import (
    A,
    B,
    C,
    FAMILIES,
    Z,
    expected_z1_solution,
    family_name,
    support_cases,
)


class Degree20T9T10SupportFourTests(unittest.TestCase):
    def test_all_seventeen_new_supports_are_enumerated(self):
        supports = support_cases()
        self.assertEqual(len(supports), 17)
        self.assertEqual(len(set(supports)), 17)
        self.assertEqual(len(set(map(tuple, map(centred_support, supports)))), 17)
        self.assertEqual(support_cases("129"), [(1, 2, 9, u) for u in range(10, 19)])
        self.assertEqual(support_cases("1210"), [(1, 2, 10, u) for u in range(11, 19)])

    def test_centred_support_conversion(self):
        self.assertEqual(centred_support((1, 2, 9, 10)), (10, 11, 18, 19))
        self.assertEqual(centred_support((1, 2, 9, 18)), (2, 11, 18, 19))
        self.assertEqual(centred_support((1, 2, 10, 11)), (9, 10, 18, 19))
        self.assertEqual(centred_support((1, 2, 10, 18)), (2, 10, 18, 19))

    def test_resultant_pattern_constants(self):
        q9 = Z**6 + 2*Z**5 + 3*Z**4 + 4*Z**3 + 5*Z**2 + 6*Z + 7
        q10 = Z**7 + 2*Z**6 + 3*Z**5 + 4*Z**4 + 5*Z**3 + 6*Z**2 + 7*Z + 8
        self.assertEqual(sp.factor(FAMILIES["129"]["q"]), q9)
        self.assertEqual(sp.factor(FAMILIES["1210"]["q"]), q10)
        self.assertEqual(FAMILIES["129"]["resultant_degrees"], (639, 499))
        self.assertEqual(FAMILIES["1210"]["resultant_degrees"], (660, 500))
        self.assertTrue(all(family_name(support) in {"129", "1210"}
                            for support in support_cases()))

    def test_coincident_branch_coefficient_formula(self):
        samples = (
            ((1, 2, 9, 10), 7, 8),
            ((1, 2, 10, 11), 8, 9),
        )
        for support, a_coeff, b_coeff in samples:
            with self.subTest(support=support):
                solution = expected_z1_solution(support)
                top = sp.binomial(20, support[3])
                self.assertEqual(
                    sp.expand(solution[A] - (a_coeff*C + 18
                                             - (support[3] - 2)*top)),
                    0,
                )
                self.assertEqual(
                    sp.expand(solution[B] - (-b_coeff*C - 19
                                             + (support[3] - 1)*top)),
                    0,
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
