import unittest

import sympy as sp

from degree20_six_root_setup import (
    DERIVATIVE_ORDERS,
    canonical_configurations,
    enumeration_counts,
    hasse_witness_equation,
    hasse_witness_equation_moments,
    multiplicity_profiles,
    root_positions,
    witness_assignments,
)


class SixRootSetupTests(unittest.TestCase):
    def test_exhaustive_multiplicity_and_witness_counts(self):
        self.assertEqual(len(multiplicity_profiles()), 90)
        self.assertEqual(len(canonical_configurations()), 1038)
        self.assertEqual(enumeration_counts(), (90, 1038, 1_345_248))
        self.assertEqual(sum(1 for _ in witness_assignments()), 6**4)
        self.assertTrue(all(max(p) <= 15 for p in multiplicity_profiles()))

    def test_centroid_relation_is_exact_after_elimination(self):
        x, y, z = sp.symbols("x y z")
        multiplicities = (1, 1, 6, 4, 4, 4)
        roots = root_positions(multiplicities, 17, (x, y, z))
        centroid = sum(
            (m * root for m, root in zip(multiplicities, roots)),
            sp.Poly(0, x, y, z, modulus=17),
        )
        self.assertEqual(centroid, sp.Poly(0, x, y, z, modulus=17))
        self.assertEqual(roots[0], sp.Poly(0, x, y, z, modulus=17))
        self.assertEqual(roots[1], sp.Poly(1, x, y, z, modulus=17))

    def test_elementary_symmetric_equation_matches_shifted_coefficient(self):
        x, y, z = sp.symbols("x y z")
        p = 17
        multiplicities = (1, 1, 6, 4, 4, 4)
        roots = root_positions(multiplicities, p, (x, y, z))
        zero = sp.Poly(0, x, y, z, modulus=p)
        one = sp.Poly(1, x, y, z, modulus=p)

        for order in DERIVATIVE_ORDERS:
            for j in range(6):
                target = order - multiplicities[j]
                coeffs = [one] + [zero for _ in range(target)]
                for ell in range(6):
                    if ell == j:
                        continue
                    difference = roots[j] - roots[ell]
                    factor = [
                        sp.Poly(
                            sp.binomial(multiplicities[ell], r)
                            * difference.as_expr() ** (multiplicities[ell] - r),
                            x, y, z, modulus=p,
                        )
                        for r in range(min(multiplicities[ell], target) + 1)
                    ]
                    updated = [zero for _ in range(target + 1)]
                    for a, ca in enumerate(coeffs):
                        for b, cb in enumerate(factor):
                            if a + b <= target:
                                updated[a + b] = updated[a + b] + ca * cb
                    coeffs = updated
                direct = coeffs[target]
                encoded = hasse_witness_equation(
                    multiplicities, j, order, p, (x, y, z)
                )
                moment_encoded = hasse_witness_equation_moments(
                    multiplicities, j, order, p, (x, y, z)
                )
                self.assertEqual(direct, encoded, (order, j, "direct"))
                self.assertEqual(encoded, moment_encoded, (order, j, "moments"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
