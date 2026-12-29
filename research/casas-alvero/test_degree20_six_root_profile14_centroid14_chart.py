import itertools
import unittest

from degree20_six_root_profile15 import (
    canonical_witness_assignments,
    valid_witness_assignments,
)

from degree20_six_root_profile14_centroid14_chart import (
    CHART,
    check_orbit_completeness,
    check_root_difference_identity,
)


def independent_first_occurrence(assignment):
    relabel = {}
    next_label = 2
    out = []
    for root in assignment:
        if root < 2:
            out.append(root)
        else:
            if root not in relabel:
                relabel[root] = next_label
                next_label += 1
            out.append(relabel[root])
    return tuple(out)


class Degree20Profile14Centroid14ChartTests(unittest.TestCase):
    def test_chart_and_witness_orbit_completeness(self):
        self.assertEqual(CHART, (14, 2, 1, 1, 1, 1))
        self.assertEqual(sum(CHART), 20)
        self.assertEqual(len(canonical_witness_assignments(CHART)), 151)
        self.assertEqual(len(valid_witness_assignments(CHART)), 151)

        expected = {
            independent_first_occurrence(a)
            for a in itertools.product(range(6), repeat=4)
        }
        actual = {
            independent_first_occurrence(a)
            for a in canonical_witness_assignments(CHART)
        }
        self.assertEqual(len(expected), 151)
        self.assertEqual(actual, expected)
        self.assertTrue(check_orbit_completeness())

    def test_direct_hasse_root_difference_identity(self):
        self.assertTrue(check_root_difference_identity())


if __name__ == "__main__":
    unittest.main(verbosity=2)
