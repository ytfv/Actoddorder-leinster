"""Regression tests for support-three finite-field Bezout certificates."""
from __future__ import annotations

import itertools
import unittest

from support_three_witness_bezout_certificates import (
    PERMUTATIONS,
    ZERO,
    bezout_certificate,
    scenario_generators,
    verify_identity,
)
from verify_support_three_witness_bezout_certificates import (
    build_equations as independently_build_equations,
)


class BezoutEngineTests(unittest.TestCase):
    def test_buchberger_tracks_a_nontrivial_bezout_identity(self):
        # In F_5[u,v], (u, v, 1-u-v)=(1). This requires an S-pair
        # reduction and checks that the representation is tracked correctly.
        generators = [
            {(1, 0): 1},
            {(0, 1): 1},
            {ZERO: 1, (1, 0): 4, (0, 1): 4},
        ]
        certificate = bezout_certificate(generators, 5)
        self.assertIsNotNone(certificate)
        self.assertTrue(verify_identity(generators, certificate, 5))

        damaged = [poly.copy() for poly in certificate]
        damaged[0] = dict(damaged[0])
        damaged[0][ZERO] = (damaged[0].get(ZERO, 0) + 1) % 5
        if damaged[0][ZERO] == 0:
            del damaged[0][ZERO]
        self.assertFalse(verify_identity(generators, damaged, 5))

    def test_zero_generators_are_not_a_unit_ideal(self):
        self.assertIsNone(bezout_certificate([{}, {}, {}], 5))

    def test_non_unit_ideal_does_not_produce_a_certificate(self):
        # The ideal (u,v) is proper in F_5[u,v].
        generators = [{(1, 0): 1}, {(0, 1): 1}]
        self.assertIsNone(bezout_certificate(generators, 5))

    def test_constant_unit_is_recorded_against_original_generator(self):
        generators = [{ZERO: 2}, {(1, 0): 1}, {(0, 1): 1}]
        certificate = bezout_certificate(generators, 5)
        self.assertIsNotNone(certificate)
        self.assertTrue(verify_identity(generators, certificate, 5))

    def test_generator_and_standalone_verifier_build_same_systems(self):
        supports = ((2, 3, 4), (9, 10, 16), (17, 18, 19))
        for support in supports:
            for assignment in PERMUTATIONS:
                for prime in (2, 5, 11):
                    with self.subTest(
                        support=support, assignment=assignment, prime=prime
                    ):
                        generated = scenario_generators(
                            support, assignment, prime
                        )
                        rebuilt = independently_build_equations(
                            support, assignment, prime
                        )
                        self.assertEqual(generated, rebuilt)

    def test_exact_six_assignments(self):
        self.assertEqual(
            set(PERMUTATIONS), set(itertools.permutations((1, 2, 3)))
        )
        self.assertEqual(len(PERMUTATIONS), 6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
