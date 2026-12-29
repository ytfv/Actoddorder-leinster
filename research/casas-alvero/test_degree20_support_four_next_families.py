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
    def test_all_nineteen_supports_are_enumerated(self):
        supports = support_cases()
        self.assertEqual(len(supports), 19)
        self.assertEqual(len(set(supports)), 19)
        self.assertEqual(len(set(map(tuple, map(centred_support, supports)))), 19)
        self.assertEqual(support_cases("128"), [(1, 2, 8, u) for u in range(9, 19)])
        self.assertEqual(support_cases("129"), [(1, 2, 9, u) for u in range(10, 19)])

    def test_centred_support_conversion(self):
        self.assertEqual(centred_support((1, 2, 8, 9)), (11, 12, 18, 19))
        self.assertEqual(centred_support((1, 2, 8, 18)), (2, 12, 18, 19))
        self.assertEqual(centred_support((1, 2, 9, 10)), (10, 11, 18, 19))
        self.assertEqual(centred_support((1, 2, 9, 18)), (2, 11, 18, 19))

    def test_projective_resultant_pattern_constants(self):
        q8 = Z**5 + 2*Z**4 + 3*Z**3 + 4*Z**2 + 5*Z + 6
        q9 = Z**6 + 2*Z**5 + 3*Z**4 + 4*Z**3 + 5*Z**2 + 6*Z + 7
        self.assertEqual(sp.factor(FAMILIES["128"]["q"]), q8)
        self.assertEqual(sp.factor(FAMILIES["129"]["q"]), q9)
        self.assertEqual(FAMILIES["128"]["resultant_degrees"], (616, 496))
        self.assertEqual(FAMILIES["129"]["resultant_degrees"], (639, 499))
        self.assertTrue(all(family_name(support) in {"128", "129"}
                            for support in support_cases()))

    def test_coincident_branch_formula_for_each_family(self):
        sample8 = expected_z1_solution((1, 2, 8, 9))
        sample9 = expected_z1_solution((1, 2, 9, 10))
        self.assertEqual(
            sp.expand(sample8[A] - (6*C + 18 - 7*sp.binomial(20, 9))),
            0,
        )
        self.assertEqual(
            sp.expand(sample9[A] - (7*C + 18 - 8*sp.binomial(20, 10))),
            0,
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
