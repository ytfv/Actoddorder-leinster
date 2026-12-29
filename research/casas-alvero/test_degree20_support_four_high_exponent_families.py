import unittest

from degree20_support_four_high_exponent_families import (
    centred_support,
    run_audit,
)


class Degree20HighExponentSupportFourTests(unittest.TestCase):
    def test_centred_support_conversion(self):
        self.assertEqual(centred_support((1, 2, 3, 4)), (16, 17, 18, 19))
        self.assertEqual(centred_support((1, 2, 4, 5)), (15, 16, 18, 19))

    def test_all_twenty_nine_supports_exactly_excluded(self):
        result = run_audit()
        self.assertEqual(result["supports_checked"], 29)
        self.assertEqual(result["excluded"], 29)
        self.assertEqual(len(set(map(tuple, result["centred_supports"]))), 29)
        self.assertTrue(all(row["status"] == "excluded" for row in result["cases"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
