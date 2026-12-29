import unittest

from degree20_seven_S1_C0_next_order_audit import (
    verify_next_order_charts,
    verify_taylor_data,
)


class S1C0NextOrderAuditTests(unittest.TestCase):
    def test_taylor_jets_and_residual_factor_coefficient(self):
        constants = verify_taylor_data()
        self.assertEqual(constants["c2_over_19_mod_19"], 10)
        self.assertEqual(constants["h2_over_19_exact"], 122226935590)
        self.assertEqual(constants["g_constant_exact"], -53019368368)

    def test_three_leading_charts_are_excluded(self):
        results = verify_next_order_charts()
        self.assertEqual(len(results), 4)
        self.assertEqual(results[0], (1, [11, 14]))
        self.assertEqual(results[1], (6, [7, 9]))
        self.assertEqual(
            results[2],
            (11, "impossible for r^2=-1", (16, 16)),
        )

    def test_mask_fourteen_is_the_only_next_order_survivor(self):
        results = verify_next_order_charts()
        self.assertEqual(
            results[3][0:2],
            (14, "survives at this order"),
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
