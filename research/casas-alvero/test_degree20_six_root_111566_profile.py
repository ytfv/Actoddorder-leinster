"""Regression checks for the degree-20 profile (1,1,1,5,6,6)."""
import itertools
import unittest

import sympy as sp

from degree20_six_root_111566_profile import (
    EXPECTED_ORBIT_COUNTS,
    MULTIPLICITY_CHARTS,
    RAW_ASSIGNMENTS,
    SYMMETRIC_ROOTS,
    canonical_assignments,
    root_coordinates,
    root_difference_equations,
    verify_centroid_hasse_identity,
)
from verify_degree20_six_root_111566_bezout_certificates import (
    verify_certificate_file,
)


class Degree20SixRoot111566Tests(unittest.TestCase):
    def test_three_charts_cover_the_profile_and_keep_elimination_integral(self):
        for multiplicities in MULTIPLICITY_CHARTS:
            self.assertEqual(
                sorted(multiplicities),
                [1, 1, 1, 5, 6, 6],
            )
            roots = root_coordinates(multiplicities)
            self.assertEqual(multiplicities[5], 1)
            self.assertEqual(
                sp.expand(
                    sum(
                        multiplicity * root
                        for multiplicity, root in zip(multiplicities, roots)
                    )
                ),
                0,
            )
            self.assertFalse(any(
                power.q == 5
                for power in sp.preorder_traversal(roots[5])
                if isinstance(power, sp.Rational)
            ))

    def test_symmetry_orbits_cover_all_1296_labelled_assignments(self):
        for index, stabilizer in enumerate(SYMMETRIC_ROOTS):
            representatives = set(canonical_assignments(stabilizer))
            self.assertEqual(len(representatives), EXPECTED_ORBIT_COUNTS[index])
            actions = []
            for permuted in itertools.permutations(stabilizer):
                action = {i: i for i in range(6)}
                action.update(dict(zip(stabilizer, permuted)))
                actions.append(action)
            for raw in RAW_ASSIGNMENTS:
                canonical = min(
                    tuple(action[label] for label in raw)
                    for action in actions
                )
                self.assertIn(canonical, representatives)

    def test_direct_shifted_polynomial_hasse_coefficients(self):
        for multiplicities in MULTIPLICITY_CHARTS:
            roots, equations = root_difference_equations(multiplicities)
            verify_centroid_hasse_identity(multiplicities, roots, equations)

    def test_all_2848_explicit_bezout_certificates(self):
        result = verify_certificate_file(verbose=False)
        self.assertEqual(result["certificates"], 2848)
        self.assertEqual(result["sparse_terms"], 25735)
        self.assertEqual(result["max_terms_per_certificate"], 32)


if __name__ == "__main__":
    unittest.main(verbosity=2)
