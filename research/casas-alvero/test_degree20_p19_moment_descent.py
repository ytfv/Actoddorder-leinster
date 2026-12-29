"""Regression tests for the prime-plus-one p-adic moment descent."""
import unittest

from degree20_p19_moment_descent import (
    PRIMES,
    check_prime,
    check_newton_step,
)


class PrimePlusOneMomentDescentTests(unittest.TestCase):
    def test_all_newton_steps_for_degree_twenty(self):
        self.assertEqual(check_prime(19), 425)

    def test_general_prime_plus_one_arithmetic(self):
        for prime in PRIMES:
            with self.subTest(prime=prime):
                check_prime(prime)

    def test_q_binomial_coefficients_vanish_for_degree_twenty(self):
        from math import comb

        for q in range(2, 19):
            with self.subTest(q=q):
                self.assertEqual((q * comb(20, q)) % 19, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
