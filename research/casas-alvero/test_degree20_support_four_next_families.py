"""Fast indexing regressions for the next degree-20 support-four families."""
import unittest

import sympy as sp

from degree20_support_four_next_families import (
    A,
    C,
    FAMILIES,
    Z,
    expected_z1_solution,
    family_name,
    support_cases,
)
from degree20_support_four_high_exponent_families import centred_support


class Degree20NextSupportFourTests(unittest.TestCase):
    def test_all_twenty_seven_supports_are_enumerated(self):
        supports = support_cases()
        self.assertEqual(len(supports), 27)
        self.assertEqual(len(set(supports)), 27)
        self.assertEqual(len(set(map(tuple, map(centred_support, supports)))), 27)
        self.assertEqual(support_cases("128"), [(1, 2, 8, u) for u in range(9, 19)])
        self.assertEqual(support_cases("129"), [(1, 2, 9, u) for u in range(10, 19)])
        self.assertEqual(support_cases("1210"), [(1, 2, 10, u) for u in range(11, 19)])

    def test_centred_support_conversion(self):
        self.assertEqual(centred_support((1, 2, 8, 9)), (11, 12, 18, 19))
        self.assertEqual(centred_support((1, 2, 8, 18)), (2, 12, 18, 19))
        self.assertEqual(centred_support((1, 2, 9, 10)), (10, 11, 18, 19))
        self.assertEqual(centred_support((1, 2, 9, 18)), (2, 11, 18, 19))
        self.assertEqual(centred_support((1, 2, 10, 11)), (9, 10, 18, 19))
        self.assertEqual(centred_support((1, 2, 10, 18)), (2, 10, 18, 19))

    def test_projective_resultant_pattern_constants(self):
        qs = {
            "128": Z**5 + 2*Z**4 + 3*Z**3 + 4*Z**2 + 5*Z + 6,
            "129": Z**6 + 2*Z**5 + 3*Z**4 + 4*Z**3 + 5*Z**2 + 6*Z + 7,
            "1210": Z**7 + 2*Z**6 + 3*Z**5 + 4*Z**4 + 5*Z**3 + 6*Z**2 + 7*Z + 8,
        }
        degrees = {"128": (616, 496), "129": (639, 499), "1210": (660, 500)}
        for name in qs:
            with self.subTest(family=name):
                self.assertEqual(sp.factor(FAMILIES[name]["q"]), qs[name])
                self.assertEqual(FAMILIES[name]["resultant_degrees"], degrees[name])
        self.assertTrue(all(family_name(support) in {"128", "129", "1210"}
                            for support in support_cases()))

    def test_coincident_branch_formula_for_each_family(self):
        samples = (
            ((1, 2, 8, 9), 6, 7),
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
                    sp.expand(solution[next(key for key in solution if str(key) == "B")]
                               - (-(b_coeff)*C - 19 + (support[3] - 1)*top)),
                    0,
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
