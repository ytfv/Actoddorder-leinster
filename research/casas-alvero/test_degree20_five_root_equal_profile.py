import unittest

from degree20_five_root_equal_profile import (
    exact_resultant_certificate,
    groebner_unit_certificate,
)


class EqualFiveRootProfileTests(unittest.TestCase):
    def test_exact_resultant_gcd(self):
        result = exact_resultant_certificate()
        self.assertEqual(result["degrees_P"], (10, 15, 20))
        self.assertEqual(result["degrees_resultants"], (150, 192))
        self.assertEqual(result["gcd_degree"], 0)
        self.assertEqual(result["gcd"], 1)

    def test_independent_groebner_unit_ideal(self):
        self.assertTrue(groebner_unit_certificate())


if __name__ == "__main__":
    unittest.main(verbosity=2)
