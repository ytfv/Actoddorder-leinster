import itertools
import unittest

import sympy as sp

from five_root_exclusion import (
    X,
    Y,
    audit_case,
    canonical_witness_assignments,
    five_root_profiles,
    ordered_five_root_cases,
    root_difference_equations,
    run_audit,
)


class DegreeTwentyFiveRootExclusionTests(unittest.TestCase):
    def test_all_five_root_profiles_are_covered(self):
        self.assertEqual(len(five_root_profiles()), 84)
        cases = ordered_five_root_cases()
        self.assertEqual(len(cases), 885)
        self.assertEqual(
            {tuple(sorted(case, reverse=True)) for case in cases},
            set(five_root_profiles()),
        )

    def test_32_normalized_assignments_cover_all_125_raw_assignments(self):
        canonical = set(canonical_witness_assignments())
        self.assertEqual(len(canonical), 32)
        for assignment in itertools.product(range(5), repeat=3):
            first = next((j for j in assignment if j != 0), None)
            if first is None:
                reduced = (0, 0, 0)
            else:
                remaining = [j for j in range(1, 5) if j != first]
                relabel = {0: 0, first: 1}
                relabel.update(
                    {old: new for new, old in enumerate(remaining, start=2)}
                )
                reduced = tuple(relabel[j] for j in assignment)
            self.assertIn(reduced, canonical)

    def test_joint_multiplicity_and_witness_quotient_covers_all_raw_cases(self):
        """Normalize witnesses and multiplicities together, not independently."""
        cases = set(ordered_five_root_cases())
        canonical = set(canonical_witness_assignments())
        self.assertEqual(len(cases), 885)
        self.assertEqual(len(canonical), 32)

        checked = 0
        for multiplicities in cases:
            for assignment in itertools.product(range(5), repeat=3):
                first = next((j for j in assignment if j != 0), None)
                if first is None:
                    normalized_multiplicities = multiplicities
                    normalized_witnesses = (0, 0, 0)
                else:
                    # The first non-centroid witness becomes the root scaled
                    # to 1. The other three roots are then sorted by their
                    # multiplicities, with the old index breaking ties.
                    remaining = sorted(
                        (j for j in range(1, 5) if j != first),
                        key=lambda j: (multiplicities[j], j),
                    )
                    relabel = {0: 0, first: 1}
                    relabel.update(
                        {old: new for new, old in enumerate(remaining, start=2)}
                    )
                    normalized_multiplicities = (
                        multiplicities[0],
                        multiplicities[first],
                        *(multiplicities[j] for j in remaining),
                    )
                    normalized_witnesses = tuple(
                        relabel[j] for j in assignment
                    )

                self.assertIn(normalized_multiplicities, cases)
                self.assertIn(normalized_witnesses, canonical)
                checked += 1

        self.assertEqual(checked, 110625)

    def test_root_difference_formula_against_direct_expansion(self):
        multiplicities = (1, 2, 5, 6, 6)
        _, m2, m3, m4, m5 = multiplicities
        z = -sp.Rational(m2, m5) - sp.Rational(m3, m5) * X - sp.Rational(m4, m5) * Y
        roots = [sp.Integer(0), sp.Integer(1), X, Y, z]
        Z, T = sp.symbols("Z T")
        f = sp.prod((Z - roots[j]) ** multiplicities[j] for j in range(5))
        equations = root_difference_equations(multiplicities)
        for j in range(5):
            expansion = sp.Poly(
                sp.expand(f.subs(Z, roots[j] + T)),
                T,
                domain=sp.QQ.frac_field(X, Y),
            )
            for s in (2, 3, 4):
                self.assertEqual(
                    sp.expand(expansion.coeff_monomial(T ** (20 - s))),
                    equations[j, s].as_expr(),
                )

    def test_representative_profile(self):
        self.assertEqual(audit_case((1, 1, 6, 6, 6)), [])

    def test_full_exact_groebner_audit(self):
        result = run_audit()
        self.assertEqual(result["multiplicity_profiles"], 84)
        self.assertEqual(result["ordered_multiplicity_cases"], 885)
        self.assertEqual(result["canonical_witness_assignments_per_case"], 32)
        self.assertEqual(result["unit_ideals"], 28320)
        self.assertEqual(result["nonunit_or_degenerate_ideals"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
