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
                unit, _ = modular_unit_certificate(equations, assignment, 101)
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
