"""Standard-library regressions for the independent six-root Buchberger engine."""
from __future__ import annotations

import itertools
import math
import unittest

import degree20_six_root_profiles_independent_buchberger as audit


def poly_power(poly, exponent):
    result = dict(audit.ONE)
    base = dict(poly)
    while exponent:
        if exponent & 1:
            result = audit.multiply(result, base)
        exponent //= 2
        if exponent:
            base = audit.multiply(base, base)
    return result


def direct_taylor_coefficient(multiplicities, witness, order):
    """Compute [T^order] f(alpha_witness+T) by truncated product expansion."""
    roots = audit.root_coordinates(multiplicities)
    target = order - multiplicities[witness]
    coefficients = [dict(audit.ONE)] + [{} for _ in range(target)]
    for other in range(6):
        if other == witness:
            continue
        difference = audit.subtract(roots[witness], roots[other])
        multiplicity = multiplicities[other]
        factor = [
            audit.scale(
                poly_power(difference, multiplicity - exponent),
                math.comb(multiplicity, exponent),
            )
            for exponent in range(min(multiplicity, target) + 1)
        ]
        updated = [{} for _ in range(target + 1)]
        for left_power, left_coefficient in enumerate(coefficients):
            for right_power, right_coefficient in enumerate(factor):
                if left_power + right_power <= target:
                    updated[left_power + right_power] = audit.add(
                        updated[left_power + right_power],
                        audit.multiply(left_coefficient, right_coefficient),
                    )
        coefficients = updated
    return coefficients[target]


def stabilizer_actions(multiplicities):
    actions = []
    for permutation in itertools.permutations(range(2, 6)):
        if all(
            multiplicities[index] == multiplicities[permutation[index - 2]]
            for index in range(2, 6)
        ):
            action = {index: index for index in range(6)}
            action.update(dict(zip(range(2, 6), permutation)))
            actions.append(action)
    return actions


class IndependentSixRootBuchbergerTests(unittest.TestCase):
    def test_buchberger_engine_detects_unit_and_nonunit_ideals(self):
        xy_minus_one = {
            (1, 1, 0): 1,
            (0, 0, 0): -1 % audit.PRIME,
        }
        self.assertTrue(audit.is_unit_ideal((audit.X, xy_minus_one))[0])
        self.assertFalse(audit.is_unit_ideal((audit.X, audit.Y))[0])

    def test_all_288_hasse_equations_match_direct_taylor_products(self):
        checked = 0
        for _profile, multiplicities, _expected in audit.PROFILE_CHARTS:
            for witness, order in itertools.product(range(6), (18, 17, 16, 15)):
                encoded = audit.hasse_root_difference_equation(
                    multiplicities, witness, 20 - order
                )
                direct = direct_taylor_coefficient(
                    multiplicities, witness, order
                )
                self.assertEqual(
                    encoded, direct,
                    (multiplicities, witness, order),
                )
                checked += 1
        self.assertEqual(checked, 12 * 6 * 4)

    def test_all_12_chart_orbit_counts_and_raw_assignment_coverage(self):
        raw_assignments = tuple(itertools.product(range(6), repeat=4))
        self.assertEqual(len(raw_assignments), 6**4)
        for profile, multiplicities, expected in audit.PROFILE_CHARTS:
            with self.subTest(profile=profile, chart=multiplicities):
                actions = stabilizer_actions(multiplicities)
                representatives = set(
                    audit.canonical_witness_assignments(multiplicities)
                )
                self.assertEqual(len(representatives), expected)
                for raw in raw_assignments:
                    canonical = min(
                        tuple(action[label] for label in raw)
                        for action in actions
                    )
                    self.assertIn(canonical, representatives)


if __name__ == "__main__":
    unittest.main(verbosity=2)
