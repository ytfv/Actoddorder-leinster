"""Regression tests for the degree-20 six-root profile (10,2,2,2,2,2)."""
import itertools
import unittest

import sympy as sp

from degree20_six_root_10_2_profile import (
    CONFIGURATIONS,
    EXPECTED_ORBIT_COUNTS,
    P,
    RAW_ASSIGNMENTS,
    X, Y, Z,
    canonical_assignments,
    check_all,
    equations,
)


class Degree20SixRoot102ProfileTests(unittest.TestCase):
    def test_stabilizer_orbits_cover_all_raw_witness_assignments(self):
        for (multiplicities, stabilizer), expected_count in zip(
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
        t = sp.symbols("t")
        coefficient_field = sp.QQ.frac_field(X, Y, Z)
        for multiplicities, _stabilizer in CONFIGURATIONS:
            roots, E = equations(multiplicities)
            for j, multiplicity in enumerate(multiplicities):
                # Full local expansion:
                # f(alpha_j+t) = t^m_j * product_{ell != j}
                # (t + alpha_j - alpha_ell)^m_ell.
                shifted_product = sp.Poly(
                    t**multiplicity, t, domain=coefficient_field
                )
                for ell, other_mult in enumerate(multiplicities):
                    if ell != j:
                        factor = sp.Poly(
                            t + roots[j] - roots[ell],
                            t,
                            domain=coefficient_field,
                        )
                        shifted_product *= factor**other_mult

                for symmetric_order in range(2, 6):
                    coefficient = shifted_product.coeff_monomial(
                        t ** (20 - symmetric_order)
                    )
                    direct_mod = sp.Poly(
                        coefficient, X, Y, Z, modulus=P
                    )
                    difference = direct_mod - E[j, symmetric_order]
                    self.assertEqual(
                        difference,
                        sp.Poly(0, X, Y, Z, modulus=P),
                        (multiplicities, j, symmetric_order),
                    )

    def test_all_673_finite_field_unit_ideals(self):
        results = check_all()
        self.assertEqual(
            [result["orbit_representatives"] for result in results],
            list(EXPECTED_ORBIT_COUNTS),
        )
        self.assertEqual(
            [result["unit_ideals"] for result in results],
            list(EXPECTED_ORBIT_COUNTS),
        )
        self.assertEqual(sum(result["unit_ideals"] for result in results), 673)
        self.assertTrue(all(result["survivors"] == [] for result in results))


if __name__ == "__main__":
    unittest.main(verbosity=2)
