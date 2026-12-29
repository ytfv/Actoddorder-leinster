import unittest

from degree20_support_four_high_exponent_families import (
    centred_support,
    run_audit,
    support_cases,
)


class Degree20HighExponentSupportFourTests(unittest.TestCase):
    def test_centred_support_conversion(self):
        self.assertEqual(centred_support((1, 2, 3, 4)), (16, 17, 18, 19))
        self.assertEqual(centred_support((1, 2, 4, 5)), (15, 16, 18, 19))
        self.assertEqual(centred_support((1, 2, 6, 7)), (13, 14, 18, 19))
        self.assertEqual(centred_support((1, 2, 7, 8)), (12, 13, 18, 19))
        self.assertEqual(centred_support((1, 2, 8, 9)), (11, 12, 18, 19))

    def test_each_declared_family_enumerates_its_own_supports(self):
        expected = {
            "123": {(1, 2, 3, u) for u in range(4, 19)},
            "124": {(1, 2, 4, u) for u in range(5, 19)},
            "125": {(1, 2, 5, u) for u in range(6, 19)},
            "126": {(1, 2, 6, u) for u in range(7, 19)},
            "127": {(1, 2, 7, u) for u in range(8, 19)},
            "128": {(1, 2, 8, u) for u in range(9, 19)},
        }
        observed = {
            family: set(support_cases(family))
            for family in expected
        }
        self.assertEqual(observed, expected)
        self.assertEqual(sum(len(supports) for supports in observed.values()), 75)

    def test_all_seventy_five_supports_exactly_excluded(self):
        result = run_audit()
        self.assertEqual(result["supports_checked"], 75)
        self.assertEqual(result["excluded"], 75)
        self.assertEqual(len(set(map(tuple, result["centred_supports"]))), 75)
        self.assertTrue(all(row["status"] == "excluded" for row in result["cases"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
