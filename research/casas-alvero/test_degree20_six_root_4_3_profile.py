"""Regression tests for the degree-20 six-root profile (4,4,3,3,3,3)."""
import itertools
import unittest

import sympy as sp

from degree20_six_root_4_3_profile import (
    CONFIGURATIONS,
    EXPECTED_ORBIT_COUNTS,
    EXPECTED_RATIONAL_RESIDUALS,
    MODULAR_PRIMES,
    RAW_ASSIGNMENTS,
    X, Y, Z,
    canonical_assignments,
    equations,
    run_audit,
)


class Degree20SixRoot443333Tests(unittest.TestCase):
    def test_stabilizer_orbits_cover_all_raw_witness_assignments(self):
        for (_multiplicities, stabilizer), expected_count in zip(
            CONFIGURATIONS, EXPECTED_ORBIT_COUNTS
        ):
            representatives = set(canonical_assignments(stabilizer))
            self.assertEqual(len(representatives), expected_count)
            for raw in RAW_ASSIGNMENTS:
                orbit = []
                for permuted_roots in itertools.permutations(stabilizer):
                    mapping = {root: root for root in range(6)}
                    mapping.update(dict(zip(stabilizer, permuted_roots)))
                    orbit.append(tuple(mapping[witness] for witness in raw))
                self.assertIn(min(orbit), representatives)

    def test_hasse_root_difference_identity_by_direct_expansion(self):
        multiplicities = CONFIGURATIONS[0][0]
        roots, E = equations(multiplicities)
        t = sp.symbols("t")
        shifted_product = t ** multiplicities[0] * sp.prod(
            (roots[0] - roots[ell] + t) ** multiplicities[ell]
            for ell in range(1, 6)
        )
        shifted_product = sp.Poly(
            sp.expand(shifted_product), t, domain=sp.QQ.frac_field(X, Y, Z)
        )
        for symmetric_order in range(2, 6):
            coefficient = shifted_product.coeff_monomial(t ** (20 - symmetric_order))
            self.assertEqual(
                sp.Poly(
                    sp.expand(coefficient - E[0, symmetric_order]),
                    X, Y, Z, domain=sp.QQ
                ),
                sp.Poly(0, X, Y, Z, domain=sp.QQ),
            )

    def test_all_modular_and_rational_unit_ideals(self):
        results = run_audit()
        self.assertEqual(
            [result["orbit_representatives"] for result in results],
            list(EXPECTED_ORBIT_COUNTS),
        )
        self.assertEqual(
            [result["prime"] for result in results],
            list(MODULAR_PRIMES),
        )
        self.assertEqual(
            [result["modular_unit_ideals"] for result in results],
            [371, 776, 776, 770],
        )
        self.assertEqual(
            results[3]["modular_survivors"],
            list(EXPECTED_RATIONAL_RESIDUALS),
        )
        self.assertEqual(
            [result["rational_unit_ideals"] for result in results],
            [0, 0, 0, 6],
        )
        self.assertTrue(all(result["rational_survivors"] == [] for result in results))


if __name__ == "__main__":
    unittest.main(verbosity=2)
