import itertools
import unittest

import sympy as sp

from degree20_m15_six_root_slice import (
    CONFIGURATIONS,
    VARIABLES,
    canonical_witness_orbits,
    elementary_difference_polynomial,
    root_coordinates,
    run_exact_exclusion,
)


def canonicalise(assignment):
    relabel = {}
    next_label = 2
    out = []
    for root in assignment:
        if root < 2:
            out.append(root)
        else:
            if root not in relabel:
                relabel[root] = next_label
                next_label += 1
            out.append(relabel[root])
    return tuple(out)


class DegreeTwentyM15SixRootSliceTests(unittest.TestCase):
    def test_witness_orbits_cover_all_labelled_assignments(self):
        reps = set(canonical_witness_orbits())
        self.assertEqual(len(reps), 151)
        for assignment in itertools.product(range(6), repeat=4):
            self.assertIn(canonicalise(assignment), reps)

    def test_centroid_and_hasse_difference_identity(self):
        T = sp.Symbol("T")
        coefficient_field = sp.QQ.frac_field(*VARIABLES)
        for _, multiplicities in CONFIGURATIONS:
            roots = root_coordinates(multiplicities)
            zero = sp.Poly(0, *VARIABLES, domain=sp.QQ)
            centroid = sum(
                (m * root for m, root in zip(multiplicities, roots)),
                zero,
            )
            self.assertEqual(centroid, zero)

            for j, multiplicity in enumerate(multiplicities):
                # Multiply as univariate polynomials over QQ(x,y,z); this avoids
                # expanding a large multivariate expression before extraction.
                shifted = sp.Poly(T**multiplicity, T, domain=coefficient_field)
                for ell, other_mult in enumerate(multiplicities):
                    if ell != j:
                        factor = sp.Poly(
                            T + roots[j].as_expr() - roots[ell].as_expr(),
                            T,
                            domain=coefficient_field,
                        )
                        shifted *= factor**other_mult
                for derivative_order in (15, 16, 17, 18):
                    direct = shifted.nth(derivative_order)
                    encoded = elementary_difference_polynomial(
                        roots, multiplicities, j, 20 - derivative_order
                    )
                    self.assertEqual(
                        sp.cancel(direct - encoded.as_expr()),
                        0,
                        (multiplicities, j, derivative_order),
                    )

    def test_every_exact_witness_ideal_is_unit(self):
        result = run_exact_exclusion()
        self.assertEqual(result["centroid_placements"], 2)
        self.assertEqual(result["labelled_witness_assignments"], 2592)
        self.assertEqual(result["symmetry_orbits"], 302)
        self.assertEqual(result["exact_QQ_groebner_checks"], 302)
        self.assertEqual(result["unit_ideals"], 302)
        self.assertEqual(result["unresolved"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
