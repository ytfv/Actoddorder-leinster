import unittest

from degree20_support_four_high_exponent_families import (
    audit_support,
    centred_support,
)


class Degree20HighExponentSupportFourTests(unittest.TestCase):
    def test_centred_support_conversion(self):
        self.assertEqual(centred_support((1, 2, 3, 4)), (16, 17, 18, 19))
        self.assertEqual(centred_support((1, 2, 4, 5)), (15, 16, 18, 19))

    def test_first_family_representative(self):
        result = audit_support((1, 2, 3, 4))
        self.assertEqual(result["centred_support"], [16, 17, 18, 19])
        self.assertEqual(result["resultant_degrees"], [471, 451])
        self.assertEqual(result["generic_resultant_gcd"], "z**37*(z - 1)**74")
        self.assertEqual(result["coincident_branch_gcd_degree"], 0)

    def test_second_family_representative(self):
        result = audit_support((1, 2, 4, 5))
        self.assertEqual(result["centred_support"], [15, 16, 18, 19])
        self.assertEqual(result["resultant_degrees"], [504, 464])
        self.assertEqual(
            result["generic_resultant_gcd"],
            "z**36*(z - 1)**72*(z + 2)**16",
        )
        self.assertEqual(result["coincident_branch_gcd_degree"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
