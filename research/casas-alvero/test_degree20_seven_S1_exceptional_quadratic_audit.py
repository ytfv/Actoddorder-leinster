import unittest

from degree20_seven_S1_exceptional_quadratic_audit import (
    exceptional_branch_quadratic_obstruction,
    reconstruct_f1_over_19_jet,
    unique_joint_first_order_tuple,
    verify_exceptional_branch,
)
from degree20_seven_S1_exceptional_witness_relation import construct_roots
from degree20_seven_S1_exceptional_quadratic_audit import const10, ZERO10


class S1ExceptionalQuadraticAuditTests(unittest.TestCase):
    def test_exact_linear_and_quadratic_jets_of_f1_over_19(self):
        linear, quadratic = reconstruct_f1_over_19_jet()
        self.assertEqual(len(linear), 3)
        self.assertEqual(len(quadratic), 9)

    def test_first_order_equations_force_the_four_simple_root_labels(self):
        roots = construct_roots()
        indices = unique_joint_first_order_tuple(roots)
        self.assertEqual(len(indices), 4)
        choices = [ZERO10] + list(roots)
        self.assertEqual(indices, (1, 1, 1, 1))
        self.assertTrue(all(choices[i] == const10(10) for i in indices))

    def test_corrected_quadratic_equation_has_no_remaining_pair(self):
        result = exceptional_branch_quadratic_obstruction(construct_roots())
        self.assertEqual(result["pairs_checked"], 289)
        self.assertEqual(result["zero_pairs"], 0)

    def test_complete_exceptional_branch_audit(self):
        self.assertEqual(
            verify_exceptional_branch(),
            {
                "root_values": 16,
                "H2_relation_survivors": 49,
                "joint_first_order_survivors": 1,
                "simple_root_label": 10,
                "pairs_checked": 289,
                "zero_pairs": 0,
                "linear_jet_terms": 3,
                "quadratic_jet_terms": 9,
            },
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
