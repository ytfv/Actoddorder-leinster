"""Independent Buchberger regression tests for the (5,3,3,3,3,3) profile."""
from __future__ import annotations

import itertools
import unittest

import sympy as sp

from degree20_six_root_5_3_profile import (
    P as SYMPY_PRIME,
    X as SX,
    Y as SY,
    Z as SZ,
    equations as sympy_equations,
    to_modular_polynomial,
)
from degree20_six_root_5_3_independent_buchberger import (
    CONFIGURATIONS,
    PRIME,
    X,
    canonical_witness_assignments,
    check_all,
    hasse_root_difference_equation,
    is_unit_ideal,
)


def sparse_to_sympy(poly):
    expression = sum(
        coefficient * SX**monomial[0] * SY**monomial[1] * SZ**monomial[2]
        for monomial, coefficient in poly.items()
    )
    return sp.Poly(expression, SX, SY, SZ, modulus=PRIME)


class IndependentBuchbergerTests(unittest.TestCase):
    def test_buchberger_engine_on_unit_and_nonunit_ideals(self):
        xy_minus_one = {
            (1, 1, 0): 1,
            (0, 0, 0): -1 % PRIME,
        }
        self.assertTrue(is_unit_ideal((X, xy_minus_one))[0])
        self.assertFalse(is_unit_ideal((X, Y))[0])

    def test_sparse_equations_match_rational_sympy_builder(self):
        self.assertEqual(PRIME, SYMPY_PRIME)
        for (multiplicities, _stabilizer, _expected) in CONFIGURATIONS:
            _roots, reference = sympy_equations(multiplicities)
            for witness, degree in itertools.product(range(6), range(2, 6)):
                sparse = hasse_root_difference_equation(
                    multiplicities, witness, degree
                )
                self.assertEqual(
                    sparse_to_sympy(sparse),
                    sp.Poly(
                        reference[witness, degree],
                        SX, SY, SZ, modulus=PRIME,
                    ),
                    (multiplicities, witness, degree),
                )

    def test_hasse_root_difference_identity_by_direct_taylor_expansion(self):
        multiplicities = CONFIGURATIONS[0][0]
        roots, reference = sympy_equations(multiplicities)
        t = sp.symbols("t")
        shifted = t ** multiplicities[0] * sp.prod(
            (roots[0] - roots[ell] + t) ** multiplicities[ell]
            for ell in range(1, 6)
        )
        shifted = sp.Poly(
            sp.expand(shifted),
            t,
            domain=sp.QQ.frac_field(SX, SY, SZ),
        )
        for degree in range(2, 6):
            coefficient = shifted.coeff_monomial(t ** (20 - degree))
            self.assertEqual(
                sp.Poly(
                    to_modular_polynomial(coefficient),
                    SX, SY, SZ, modulus=PRIME,
                ),
                sp.Poly(
                    reference[0, degree],
                    SX, SY, SZ, modulus=PRIME,
                ),
            )

    def test_equal_multiplicity_orbits_cover_all_raw_assignments(self):
        for (_multiplicities, stabilizer, expected) in CONFIGURATIONS:
            representatives = set(canonical_witness_assignments(stabilizer))
            self.assertEqual(len(representatives), expected)
            actions = []
            for permutation in itertools.permutations(stabilizer):
                action = {root: root for root in range(6)}
                action.update(dict(zip(stabilizer, permutation)))
                actions.append(action)
            for raw in itertools.product(range(6), repeat=4):
                self.assertIn(
                    min(tuple(action[label] for label in raw) for action in actions),
                    representatives,
                )

    def test_all_673_finite_field_ideals_are_unit_ideals(self):
        results = check_all()
        self.assertEqual(
            [result["orbit_representatives"] for result in results],
            [371, 151, 151],
        )
        self.assertEqual(
            [result["unit_ideals"] for result in results],
            [371, 151, 151],
        )
        self.assertEqual(sum(result["unit_ideals"] for result in results), 673)
        self.assertEqual(
            [result["total_processed_pairs"] for result in results],
            [8554, 0, 0],
        )
        self.assertEqual(
            [result["max_processed_pairs"] for result in results],
            [31, 0, 0],
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
