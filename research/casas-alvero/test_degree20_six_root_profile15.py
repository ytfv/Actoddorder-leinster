import unittest

from degree20_six_root_profile15 import (
    CONFIGURATIONS,
    PRIMES,
    run_pilot,
    witness_assignments,
)


class Degree20SixRootProfile15Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.results = run_pilot()

    def test_raw_witness_slice_has_720_assignments(self):
        assignments = witness_assignments()
        self.assertEqual(len(assignments), 720)
        self.assertTrue(all(len(set(w) - {0}) >= 3 for w in assignments))

    def test_three_normalized_multiplicity_configurations_are_exhausted(self):
        self.assertEqual(set(self.results), set(CONFIGURATIONS))
        expected_counts = {
            (1, 1, 1, 1, 1, 15): {23: 708, 17: 12},
            (1, 15, 1, 1, 1, 1): {17: 132, 23: 588},
            (15, 1, 1, 1, 1, 1): {17: 60, 19: 660},
        }
        for multiplicities, expected in expected_counts.items():
            with self.subTest(multiplicities=multiplicities):
                result = self.results[multiplicities]
                self.assertEqual(result["counts"], expected)
                self.assertEqual(len(result["certificates"]), 720)
                self.assertEqual(result["survivors"], [])

    def test_prime_choices_exceed_the_multiplicities(self):
        for multiplicities in CONFIGURATIONS:
            for prime in PRIMES[multiplicities]:
                self.assertGreater(prime, max(multiplicities))

    def test_exactly_2160_selected_systems_are_certified(self):
        total = sum(
            len(result["certificates"]) for result in self.results.values()
        )
        self.assertEqual(total, 2160)


if __name__ == "__main__":
    unittest.main(verbosity=2)
