import unittest

from degree20_five_root_modular_screen import (
    configurations,
    profiles,
    run_screen,
)
from degree20_five_root_modular_screen_sympy import run_screen_sympy


class FiveRootModularCrossCheckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.custom = run_screen()
        cls.sympy = run_screen_sympy()

    def test_exhaustive_normalized_enumeration(self):
        self.assertEqual(len(profiles()), 84)
        self.assertEqual(len(configurations()), 885)
        self.assertEqual(len(configurations()) * 5**3, 110_625)

    def test_every_system_is_excluded_in_one_of_three_characteristics(self):
        counts, certificates, survivors = self.custom
        self.assertEqual(counts, {19: 88_690, 23: 20_959, 17: 808, 29: 162, 31: 6})
        self.assertEqual(len(certificates), 110_625)
        self.assertEqual(survivors, [])

    def test_sympy_and_bareiss_certificates_agree_case_by_case(self):
        custom_counts, custom_certificates, custom_survivors = self.custom
        sympy_counts, sympy_certificates, sympy_survivors = self.sympy
        self.assertEqual(sympy_counts, custom_counts)
        self.assertEqual(sympy_survivors, custom_survivors)
        self.assertEqual(sympy_survivors, [])
        self.assertEqual(sympy_certificates, custom_certificates)


if __name__ == "__main__":
    unittest.main(verbosity=2)
