"""Independent cross-check of the five-prime six-root witness-label sieve."""
import unittest

from degree20_six_root_crossprime_witness_sieve_independent import (
    ALLOWED_MODELS, P3_A, P3_B, P3_REJECTED, P17_A, P17_B, P17_REJECTED, P5,
    check_sieve, intersections as independent_intersections,
    missing_orders as independent_missing_orders, MULT, reduced_coefficients,
    taylor_coefficients_at, witness_labels as independent_witness_labels,
)
from degree20_six_root_crossprime_witness_sieve import (
    intersections as reference_intersections,
    missing_orders as reference_missing_orders,
    witness_labels as reference_witness_labels,
    P17_REJECTED as REFERENCE_P17_REJECTED,
)


class IndependentResidueSieveTests(unittest.TestCase):
    def test_horner_shift_matches_direct_hasse_sum_for_every_residue_model(self):
        models = ALLOWED_MODELS + ((3, P3_REJECTED), (17, P17_REJECTED))
        for prime, blocks in models:
            with self.subTest(prime=prime, blocks=blocks):
                self.assertEqual(
                    independent_witness_labels(prime, blocks),
                    reference_witness_labels(prime, blocks),
                )
                self.assertEqual(
                    independent_missing_orders(prime, blocks),
                    reference_missing_orders(prime, blocks),
                )

    def test_rejected_two_block_patterns_have_the_expected_first_failure(self):
        self.assertEqual(independent_missing_orders(3, P3_REJECTED), [11])
        self.assertEqual(independent_missing_orders(17, P17_REJECTED), [18])

    def test_p17_rejected_profile_is_centroid_compatible_and_fails_order_18(self):
        # Its block masses are 1, 1, 18 at residues 0, 1, 16, so the
        # weighted centroid is 1 + 18*16 = 0 modulo 17.
        self.assertEqual(
            sum(root * sum(MULT[label] for label in block)
                for root, block in P17_REJECTED) % 17,
            0,
        )
        # The order-19 Hasse derivative has the unique root C; the rejection
        # is genuinely at order 18, not a spurious centroid failure.
        self.assertEqual(P17_REJECTED, REFERENCE_P17_REJECTED)
        labels = independent_witness_labels(17, P17_REJECTED)
        self.assertEqual(labels[19], {"C"})
        self.assertEqual(labels[18], set())
        self.assertEqual(independent_missing_orders(17, P17_REJECTED), [18])

    def test_order_eleven_values_are_the_shifted_taylor_coefficients(self):
        # The p=3 rejected pattern is X^11 (X-1)^9.
        coefficients = reduced_coefficients(P3_REJECTED, 3)
        self.assertEqual(taylor_coefficients_at(coefficients, 0, 3)[11], 2)
        self.assertEqual(taylor_coefficients_at(coefficients, 1, 3)[11], 1)

    def test_surviving_p3_two_block_pattern_is_hasse_ca(self):
        self.assertEqual(independent_missing_orders(3, P3_A), [])
        labels = independent_witness_labels(3, P3_A)
        self.assertTrue(all(labels[k] for k in range(1, 20)))

    def test_all_cross_prime_intersections_match_the_reference_implementation(self):
        p5_swapped = [(0, ["C", "A", "B", "F"]), (1, ["E"]), (4, ["D"])]
        for p3 in (P3_A, P3_B):
            for p17 in (P17_A, P17_B):
                for p5 in (P5, p5_swapped):
                    with self.subTest(p3=p3, p17=p17, p5=p5):
                        self.assertEqual(
                            independent_intersections(p3, p17, p5),
                            reference_intersections(p3, p17, p5),
                        )

    def test_global_cross_prime_survivor_table(self):
        table = check_sieve()
        surviving = table[("p3=(2,18)", "p17=(3,17)")][0]
        self.assertEqual(surviving[18], {"C"})
        self.assertEqual(surviving[17], {"B", "C"})
        self.assertEqual(surviving[16], {"A", "B", "C"})
        self.assertEqual(surviving[15], {"A", "B", "C", "F"})
        self.assertEqual(
            {key: value[1] for key, value in table.items()},
            {
                ("p3=(2,18)", "p17=(3,17)"): [],
                ("p3=(2,18)", "p17=(17,2,1)"): [18],
                ("p3=(9,1,10)", "p17=(3,17)"): [10, 18],
                ("p3=(9,1,10)", "p17=(17,2,1)"): [10, 18],
            },
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
