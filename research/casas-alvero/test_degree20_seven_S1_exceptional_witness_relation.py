import unittest

from degree20_seven_S1_exceptional_witness_relation import (
    construct_roots,
    enumerate_relation_solutions,
    enumerate_combined_relation_solutions,
    verify_f1_relation,
    verify_s1_recurrence_relation,
)


class S1ExceptionalWitnessRelationTests(unittest.TestCase):
    def test_recurrence_coefficients_are_exact(self):
        self.assertEqual(
            verify_s1_recurrence_relation(),
            (0, 10, 0, 17, 9, 18, 0),
        )

    def test_scaled_residual_polynomial_has_sixteen_distinct_values(self):
        self.assertEqual(len(construct_roots()), 16)

    def test_exactly_44_four_label_tuples_pass_the_linear_filter(self):
        roots = construct_roots()
        solutions = enumerate_relation_solutions(roots)
        self.assertEqual(len(solutions), 44)
        self.assertEqual(len(set(solutions)), 44)

    def test_f1_root_equation_gives_exact_linear_relation(self):
        self.assertEqual(
            verify_f1_relation(),
            (0, 14, 0, 12, 12, 0, 0),
        )

    def test_combined_relations_leave_only_the_simple_root_ten(self):
        roots = construct_roots()
        survivors = enumerate_combined_relation_solutions(roots)
        self.assertEqual(survivors, [(0, 0, 0, 0)])
        self.assertEqual(roots[survivors[0][0]][0][0], 10)


if __name__ == "__main__":
    unittest.main(verbosity=2)
