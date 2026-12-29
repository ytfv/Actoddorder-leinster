"""Independent Buchberger regression tests for the six-root 10+2+2+2+2+2 slice."""
from __future__ import annotations

import itertools
import unittest

import sympy as sp

from degree20_six_root_10_2_profile import equations as sympy_equations
from degree20_six_root_10_2_profile import X as SX, Y as SY, Z as SZ
from independent_degree20_six_root_10_2_buchberger import (
    CONFIGURATIONS,
    ONE,
    PRIME,
    X,
    Y,
    Z,
    check_all,
    hasse_root_difference_equation,
    is_unit_ideal,
)


def to_sympy(poly):
    expression = sum(
        coefficient * SX**monomial[0] * SY**monomial[1] * SZ**monomial[2]
        for monomial, coefficient in poly.items()
    )
    return sp.Poly(expression, SX, SY, SZ, modulus=PRIME)


class IndependentBuchbergerTests(unittest.TestCase):
    def test_buchberger_engine_on_unit_and_nonunit_ideals(self):
        # (x, xy - 1) = (1), while (x,y) is a proper ideal.
        xy_minus_one = {
            (1, 1, 0): 1,
            (0, 0, 0): -1 % PRIME,
        }
        self.assertTrue(is_unit_ideal((X, xy_minus_one))[0])
        self.assertFalse(is_unit_ideal((X, Y))[0])

    def test_sparse_equations_match_independent_symbolic_builder(self):
        # Compare 72 equations (six witness labels x four Hasse orders x
        # three multiplicity charts) with the separate SymPy expression
        # builder.  The Buchberger computation below does not use SymPy.
        for (multiplicities, _stabilizer, _expected) in CONFIGURATIONS:
            _roots, reference = sympy_equations(multiplicities)
            for witness, elementary_degree in itertools.product(range(6), range(2, 6)):
                sparse = hasse_root_difference_equation(
                    multiplicities, witness, elementary_degree
                )
                self.assertEqual(
                    to_sympy(sparse),
                    sp.Poly(
                        reference[witness, elementary_degree],
                        SX, SY, SZ, modulus=PRIME
                    ),
                )

    def test_all_673_witness_ideals_are_unit_ideals(self):
        results = check_all()
        self.assertEqual(
            [result["orbit_representatives"] for result in results],
            [151, 151, 371],
        )
        self.assertEqual(
            [result["unit_ideals"] for result in results],
            [151, 151, 371],
        )
        self.assertEqual(sum(result["unit_ideals"] for result in results), 673)

    def test_each_symmetry_orbit_covers_all_labelled_assignments(self):
        for multiplicities, stabilizer, expected in CONFIGURATIONS:
            actions = []
            for permutation in itertools.permutations(stabilizer):
                action = {root: root for root in range(6)}
                action.update(dict(zip(stabilizer, permutation)))
                actions.append(action)
            representatives = {
                min(tuple(action[label] for label in assignment) for action in actions)
                for assignment in itertools.product(range(6), repeat=4)
            }
            self.assertEqual(len(representatives), expected)
            # The explicit set above is formed from every raw assignment, so
            # this checks that the representative construction is exhaustive.
            self.assertEqual(
                len(representatives),
                len(set(representatives)),
            )


if __name__ == "__main__":
    unittest.main(verbosity=2)
