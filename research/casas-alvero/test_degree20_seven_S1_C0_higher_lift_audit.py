import io
import unittest
from contextlib import redirect_stdout

import degree20_seven_S1_C0_higher_lift_audit as audit


class S1CZeroHigherLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        audit.G, audit.H = audit.reconstruct()

    def test_first_mixed_chart_at_order_pi_cubed(self):
        result = audit.verify_nonzero_chart(
            "chart1", (1, 0, 0, 0), 1, 17, -9
        )
        self.assertEqual(result["G3/B^3"], "8*r + 3")
        self.assertEqual(result["values_for_r=±1"], (11, 14))

    def test_second_mixed_chart_at_order_pi_cubed(self):
        result = audit.verify_nonzero_chart(
            "chart2", (0, 1, 1, 0), 1, 2, 7
        )
        self.assertEqual(result["G3/B^3"], "8 - r")
        self.assertEqual(result["values_for_r=±1"], (7, 9))

    def test_third_mixed_chart_at_order_pi_cubed(self):
        result = audit.verify_nonzero_chart(
            "chart3", (1, 1, 0, 1), 18, 18, 7
        )
        self.assertEqual(result["G3/B^3"], "-3*r - 3")
        self.assertEqual(result["forced_r_if_zero"], 18)
        self.assertEqual(result["forced_r_squared"], 1)

    def test_fourth_chart_exact_centre_lift_at_order_pi_four(self):
        result = audit.verify_fourth_chart("centre")
        self.assertEqual(result["eta2/B^4"], 7)
        self.assertEqual(result["G4/B^4"], 1)

    def test_fourth_chart_exceptional_root_lift_at_order_pi_four(self):
        result = audit.verify_fourth_chart("Delta")
        self.assertEqual(result["eta2/B^4"], 5)
        self.assertEqual(result["G4/B^4"], 12)

    def test_full_exact_higher_lift_audit(self):
        with redirect_stdout(io.StringIO()):
            audit.main()


if __name__ == "__main__":
    unittest.main(verbosity=2)
