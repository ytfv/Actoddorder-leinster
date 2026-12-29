import unittest

from degree20_six_root_profile15 import (
    CHARTED_PROFILES,
    canonical_witness_assignments,
    check_root_difference_identity,
    root_difference_equations,
    modular_unit_certificate,
    run_audit,
    valid_witness_assignments,
)


class Degree20SixRootProfile15Tests(unittest.TestCase):
    def test_all_chart_profiles_cover_the_partition(self):
        self.assertEqual(CHARTED_PROFILES, (
            (1, 1, 1, 1, 1, 15),
            (1, 15, 1, 1, 1, 1),
            (15, 1, 1, 1, 1, 1),
        ))
        self.assertTrue(all(sum(profile) == 20 for profile in CHARTED_PROFILES))

    def test_canonical_assignment_counts(self):
        self.assertEqual(
            [len(canonical_witness_assignments(p)) for p in CHARTED_PROFILES],
            [371, 151, 151],
        )
        self.assertEqual(
            [len(valid_witness_assignments(p)) for p in CHARTED_PROFILES],
            [294, 114, 114],
        )

    def test_root_difference_formula_by_direct_expansion(self):
        self.assertTrue(check_root_difference_identity())


    def test_root_difference_identity_for_all_three_target_charts(self):
        import sympy as sp
        from degree20_six_root_profile15 import (
            ORDERS, SYMMETRIC_ORDERS, X, Y, Z,
        )

        # The coordinates are chosen to satisfy the weighted-centroid equation
        # with six distinct roots in each of the three normalized charts.
        cases = (
            ((1, 1, 1, 1, 1, 15), 2, 3, 9),
            ((1, 15, 1, 1, 1, 1), 2, 3, 4),
            ((15, 1, 1, 1, 1, 1), 2, 3, 4),
        )
        t = sp.symbols("t")
        for multiplicities, x_value, y_value, z_value in cases:
            with self.subTest(multiplicities=multiplicities):
                m0, m1, m2, m3, m4, m5 = multiplicities
                numerator = m1 + m2*x_value + m3*y_value + m4*z_value
                self.assertEqual(numerator % m5, 0)
                w_value = -numerator // m5
                roots = (0, 1, x_value, y_value, z_value, w_value)
                self.assertEqual(len(set(roots)), 6)

                equations = root_difference_equations(multiplicities)
                polynomial = sp.Poly(
                    sp.prod(
                        (t - root) ** multiplicity
                        for root, multiplicity in zip(roots, multiplicities)
                    ),
                    t,
                )
                substitutions = {X: x_value, Y: y_value, Z: z_value}
                self.assertEqual(
                    sum(m * root for m, root in zip(multiplicities, roots)),
                    0,
                )
                for j, root in enumerate(roots):
                    shifted = sp.Poly(
                        sp.expand(polynomial.as_expr().subs(t, root + t)), t
                    )
                    for order, symmetric_order in zip(ORDERS, SYMMETRIC_ORDERS):
                        lhs = shifted.nth(order)
                        rhs = equations[j, symmetric_order].as_expr().subs(substitutions)
                        self.assertEqual(sp.Rational(lhs), sp.Rational(rhs))

    def test_representative_modular_unit_ideals(self):
        profile = (1, 1, 1, 1, 1, 15)
        equations = root_difference_equations(profile)
        cases = (
            (0, 0, 0, 0),
            (1, 0, 0, 0),
            (1, 2, 3, 4),
            (0, 1, 2, 3),
        )
        for assignment in cases:
            with self.subTest(assignment=assignment):
                unit, _ = modular_unit_certificate(equations, assignment, 103)
                self.assertTrue(unit)

    def test_all_522_normalized_witness_systems_have_certificates(self):
        audit = run_audit()
        self.assertEqual(audit["valid_systems_certified"], 522)
        self.assertEqual(audit["unresolved_systems"], 0)
        self.assertEqual(
            audit["counts_by_chart"],
            {
                "(1, 1, 1, 1, 1, 15)": 294,
                "(1, 15, 1, 1, 1, 1)": 114,
                "(15, 1, 1, 1, 1, 1)": 114,
            },
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
