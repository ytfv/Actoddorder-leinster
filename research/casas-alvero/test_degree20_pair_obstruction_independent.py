"""Independent gcd audit of the degree-20 singleton/pair residual tests.

The production pair_possible routine reduces the witness equations to two
power variables.  This test does not reuse that reduction: it constructs the
two univariate polynomials in the second witness directly and checks their
gcd over GF(p).  A common root over the algebraic closure exists exactly
when this gcd is nonconstant.
"""
from math import comb
import unittest

import sympy as sp

from degree20_four_support_descent import pair_possible

Y = sp.Symbol("y")
DEGREE = 20
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def direct_pair_possible(a: int, b: int, p: int) -> bool:
    """Check the second witness by direct Hasse evaluation and polynomial gcd.

    Normalize the witness for H_{20-a} to 1.  The two coefficient equations
    force c_a=-A and c_b=A-1, where A=binom(20,a) mod p.  If c_b=0, the
    polynomial does not have support {a,b}, so this pair stratum is impossible.

    For y witnessing H_{20-b}, the remaining conditions are exactly
      f(y)=0,
      H_{20-b}f(y)=0,
    with
      f(Y)=Y^20-A Y^(20-a)+(A-1)Y^(20-b),
      H(Y)=B Y^b-A*binom(20-a,b-a)Y^(b-a)+(A-1).
    Both are computed directly, not via the production t,u formula.
    """
    A = comb(DEGREE, a) % p
    B = comb(DEGREE, b) % p
    C = comb(DEGREE - a, b - a) % p
    if A == 0 or B == 0:
        raise ValueError("the residual support indices must be binomial-eligible")
    if A == 1:
        return False  # c_b=A-1=0, so the support is not genuinely a pair

    f = sp.Poly(
        Y**DEGREE - A * Y ** (DEGREE - a) + (A - 1) * Y ** (DEGREE - b),
        Y,
        domain=sp.GF(p),
    )
    h = sp.Poly(
        B * Y**b - A * C * Y ** (b - a) + (A - 1),
        Y,
        domain=sp.GF(p),
    )
    return sp.gcd(f, h).degree() > 0


class IndependentPairObstructionTests(unittest.TestCase):
    def test_all_binomial_eligible_pairs_at_all_sieve_primes(self):
        checked = 0
        for p in PRIMES:
            for a in range(2, DEGREE):
                for b in range(a + 1, DEGREE):
                    if comb(DEGREE, a) % p and comb(DEGREE, b) % p:
                        self.assertEqual(
                            pair_possible(a, b, p),
                            direct_pair_possible(a, b, p),
                            msg=f"pair {(a, b)} modulo {p}",
                        )
                        checked += 1
        self.assertEqual(checked, 396)

    def test_characteristic_three_coincident_pair_witness(self):
        # This is a genuine positive-characteristic pair CA configuration.
        # Both active Hasse orders are witnessed by y=1.  It exercises the
        # degenerate K-A=0 branch in pair_possible, where consistency rather
        # than division determines whether the pair remains possible.
        a, b, p, y = 9, 18, 3, 1
        A = comb(20, a) % p
        B = comb(20, b) % p
        C = comb(20 - a, b - a) % p
        f = sp.Poly(
            Y**20 - A * Y ** (20 - a) + (A - 1) * Y ** (20 - b),
            Y,
            domain=sp.GF(p),
        )
        h = sp.Poly(
            B * Y**b - A * C * Y ** (b - a) + (A - 1),
            Y,
            domain=sp.GF(p),
        )
        self.assertEqual(f.eval(y) % p, 0)
        self.assertEqual(h.eval(y) % p, 0)
        self.assertTrue(pair_possible(a, b, p))
        self.assertTrue(direct_pair_possible(a, b, p))

        # Check the full CA property, not just the two active orders:
        # every other derivative order is witnessed automatically at zero.
        full_polynomial = sp.Poly(Y**20 + Y**11 + Y**2, Y, domain=sp.GF(p))
        self.assertEqual(f, full_polynomial)
        for order in range(1, 20):
            derivative = sp.Poly(
                sum(
                    (comb(j, order) % p) * full_polynomial.nth(j) * Y ** (j - order)
                    for j in range(order, 21)
                ),
                Y,
                domain=sp.GF(p),
            )
            self.assertGreater(
                sp.gcd(full_polynomial, derivative).degree(),
                0,
                msg=f"order {order} has no common root",
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
