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

    def test_family_enumeration_is_disjoint_and_complete(self):
        families = {
            "123": [(1, 2, 3, u) for u in range(4, 19)],
            "124": [(1, 2, 4, u) for u in range(5, 19)],
            "125": [(1, 2, 5, u) for u in range(6, 19)],
        }
        for family, expected in families.items():
            with self.subTest(family=family):
                self.assertEqual(support_cases(family), expected)

        all_cases = sum(
            (support_cases(family) for family in ("123", "124", "125")),
            [],
        )
        self.assertEqual(len(all_cases), 42)
        self.assertEqual(len(set(all_cases)), 42)

    def test_all_forty_two_supports_exactly_excluded(self):
        result = run_audit()
        self.assertEqual(result["supports_checked"], 42)
        self.assertEqual(result["excluded"], 42)
        self.assertEqual(len(set(map(tuple, result["centred_supports"]))), 42)
        self.assertTrue(all(row["status"] == "excluded" for row in result["cases"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
