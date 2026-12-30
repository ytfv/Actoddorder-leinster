"""Regression tests for the independent resultant cross-check."""
from __future__ import annotations

import unittest

import sympy as sp

from support_three_witness_resultant_crosscheck import (
    U,
    V,
    resultant_obstruction,
    witness_equations,
)


class ResultantCrosscheckTests(unittest.TestCase):
    def test_known_supports_all_six_assignments(self):
        cases = (
            ((2, 3, 4), 5),
            ((2, 3, 10), 2),
            ((4, 5, 6), 5),
            ((17, 18, 19), 5),
        )
        import itertools
        for support, prime in cases:
            for assignment in itertools.permutations((1, 2, 3)):
                with self.subTest(support=support, prime=prime,
                                  assignment=assignment):
                    equations = witness_equations(support, assignment, prime)
                    success, _, _ = resultant_obstruction(equations)
                    self.assertTrue(success)

    def test_common_zero_is_not_certified_as_empty(self):
        p = 5
        equations = (
            sp.Poly(U, U, V, modulus=p),
            sp.Poly(U * V, U, V, modulus=p),
            sp.Poly(V, U, V, modulus=p),
        )
        success, _, _ = resultant_obstruction(equations)
        self.assertFalse(success)

    def test_degenerate_projection_does_not_hide_a_common_zero(self):
        # All three polynomials vanish at (u,v)=(1,1).  In the u-projection,
        # the first two are both independent of u, so the ordinary
        # degree-zero resultant convention would return 1 and falsely certify
        # emptiness unless their gcd in v is used instead.
        p = 5
        equations = (
            sp.Poly(V - 1, U, V, modulus=p),
            sp.Poly(2 * (V - 1), U, V, modulus=p),
            sp.Poly(U - 1, U, V, modulus=p),
        )
        success, _, _ = resultant_obstruction(equations)
        self.assertFalse(success)

    def test_empty_system_has_constant_pairwise_resultant(self):
        p = 5
        equations = (
            sp.Poly(1, U, V, modulus=p),
            sp.Poly(U, U, V, modulus=p),
            sp.Poly(V, U, V, modulus=p),
        )
        success, _, certificate = resultant_obstruction(equations)
        self.assertTrue(success)
        self.assertIsNotNone(certificate)
        self.assertEqual(certificate.degree(), 0)


if __name__ == "__main__":
    unittest.main()
