import unittest

import sympy as sp

from degree20_six_root_setup import (
    DERIVATIVE_ORDERS,
    canonical_configurations,
    canonical_witness_assignments,
    canonical_three_witness_assignments,
    max_multiplicity_configurations,
    enumeration_counts,
    hasse_witness_equation,
    hasse_witness_equation_moments,
    multiplicity_profiles,
    root_positions,
    witness_assignments,
    witness_normalized_case_counts,
    union_witness_equations,
)


class SixRootSetupTests(unittest.TestCase):
    def test_exhaustive_multiplicity_and_witness_counts(self):
        profiles = multiplicity_profiles()
        valuation_charts = canonical_configurations()
        max_charts = max_multiplicity_configurations()
        self.assertEqual(len(profiles), 90)
        self.assertEqual(len(valuation_charts), 1038)
        self.assertEqual(len(max_charts), 324)
        self.assertEqual(
            enumeration_counts(),
            (90, 1038, 1_345_248, 745_578, 324, 419_904, 186_759),
        )
        self.assertEqual(sum(1 for _ in witness_assignments()), 6**4)
        self.assertTrue(all(max(p) <= 15 for p in profiles))
        self.assertTrue(set(max_charts).issubset(set(valuation_charts)))
        self.assertTrue(all(m[1] == max(m[1:]) for m in max_charts))
        self.assertTrue(
            all(tuple(sorted(m, reverse=True)) in profiles for m in valuation_charts)
        )
        expected_max_charts = set()
        for profile in profiles:
            for centroid_mult in set(profile):
                remaining = list(profile)
                remaining.remove(centroid_mult)
                unit_mult = max(remaining)
                remaining.remove(unit_mult)
                expected_max_charts.add(
                    (centroid_mult, unit_mult, *sorted(remaining, reverse=True))
                )
        self.assertEqual(set(max_charts), expected_max_charts)

    def test_equal_multiplicity_symmetry_quotient_covers_raw_assignments(self):
        multiplicities = (1, 6, 4, 4, 4, 1)
        representatives = set(canonical_witness_assignments(multiplicities))
        self.assertEqual(len(representatives), 371)

        from itertools import permutations
        actions = [
            (0, 1, *perm)
            for perm in permutations(range(2, 6))
            if all(multiplicities[i] == multiplicities[perm[i - 2]]
                   for i in range(2, 6))
        ]
        self.assertEqual(len(actions), 6)
        for assignment in witness_assignments():
            representative = min(
                tuple(action[j] for j in assignment)
                for action in actions
            )
            self.assertIn(representative, representatives)
        for representative in representatives:
            self.assertEqual(
                min(tuple(action[j] for j in representative) for action in actions),
                representative,
            )

    def test_order18_witness_normalization_splits_exhaustively(self):
        self.assertEqual(
            witness_normalized_case_counts(),
            (1038, 224_208, 134_814, 324, 69_984, 34_937, 294_192, 169_751),
        )
        multiplicities = (1, 6, 4, 4, 4, 1)
        self.assertEqual(len(canonical_three_witness_assignments(multiplicities)), 77)

    def test_order18_witness_equation_is_a_second_moment_constraint(self):
        x, y, z = sp.symbols("x y z")
        p = 17
        multiplicities = (1, 6, 4, 4, 4, 1)
        roots = root_positions(multiplicities, p, (x, y, z))
        zero = sp.Poly(0, x, y, z, modulus=p)
        moment2 = sum(
            (m * root**2 for m, root in zip(multiplicities, roots)),
            zero,
        )
        at_normalized_root = hasse_witness_equation(
            multiplicities, 1, 18, p, (x, y, z)
        )
        at_centroid = hasse_witness_equation(
            multiplicities, 0, 18, p, (x, y, z)
        )
        self.assertEqual(
            at_normalized_root.mul_ground(2),
            sp.Poly(380, x, y, z, modulus=p) - moment2,
        )
        self.assertEqual(at_centroid.mul_ground(2), -moment2)

    def test_union_resultant_equations_encode_existential_witnesses(self):
        x, y, z = sp.symbols("x y z")
        p = 17
        multiplicities = (1, 1, 6, 4, 4, 4)
        products = union_witness_equations(multiplicities, p, (x, y, z))
        self.assertEqual(len(products), 4)
        for order, product_poly in zip(DERIVATIVE_ORDERS, products):
            q = 20 - order
            expected = sp.Poly(1, x, y, z, modulus=p)
            for witness_root in range(6):
                expected *= hasse_witness_equation(
                    multiplicities, witness_root, order, p, (x, y, z)
                )
            self.assertEqual(product_poly, expected)
            self.assertEqual(product_poly.total_degree(), 6 * q)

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
