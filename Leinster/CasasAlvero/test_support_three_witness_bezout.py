"""Tests for explicit support-three Bezout certificates."""
from __future__ import annotations

import itertools
import unittest

from support_three_witness_bezout import (
    build_equations,
    buchberger_certificate,
    evaluate_representation,
)
from verify_support_three_witness_bezout import (
    check_identity,
    is_prime,
    witness_polynomials,
)


class SupportThreeBezoutTests(unittest.TestCase):
    CASES = (
        ((2, 3, 4), 5),
        ((2, 3, 10), 2),
        ((4, 5, 6), 5),
        ((17, 18, 19), 5),
    )

    def test_all_six_assignments_have_checkable_identities(self):
        for support, prime in self.CASES:
            for assignment in itertools.permutations((1, 2, 3)):
                with self.subTest(
                    support=support, prime=prime, assignment=assignment
                ):
                    equations = build_equations(support, assignment, prime)
                    certificate, _, _ = buchberger_certificate(equations, prime)
                    self.assertEqual(
                        evaluate_representation(certificate, equations, prime),
                        {(0, 0): 1},
                    )
                    raw = [
                        [
                            [u, v, c]
                            for (u, v), c in sorted(poly.items())
                        ]
                        for poly in certificate
                    ]
                    self.assertTrue(
                        check_identity(support, prime, assignment, raw)
                    )

    def test_verifier_rejects_a_corrupted_certificate(self):
        support, prime = self.CASES[0]
        assignment = (1, 2, 3)
        equations = build_equations(support, assignment, prime)
        certificate, _, _ = buchberger_certificate(equations, prime)
        raw = [
            [[u, v, c] for (u, v), c in poly.items()]
            for poly in certificate
        ]
        self.assertTrue(check_identity(support, prime, assignment, raw))
        raw[0][0][2] = (raw[0][0][2] + 1) % prime
        self.assertFalse(check_identity(support, prime, assignment, raw))


    def test_verifier_rejects_nonprime_moduli(self):
        for prime in (2, 3, 5, 11, 13, 97):
            with self.subTest(prime=prime):
                self.assertTrue(is_prime(prime))
        for composite in (0, 1, 4, 9, 15, 21, 25, 91):
            with self.subTest(composite=composite):
                self.assertFalse(is_prime(composite))

    def test_generator_and_verifier_reconstruct_the_same_equations(self):
        for support, prime in self.CASES:
            for assignment in itertools.permutations((1, 2, 3)):
                self.assertEqual(
                    build_equations(support, assignment, prime),
                    witness_polynomials(support, assignment, prime),
                )


if __name__ == "__main__":
    unittest.main()
