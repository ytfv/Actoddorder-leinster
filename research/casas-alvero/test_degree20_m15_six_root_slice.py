import itertools
import unittest

import sympy as sp

from degree20_m15_six_root_slice import (
    MULTIPLICITIES,
    VARIABLES,
    canonical_witness_orbits,
    exact_generators,
    root_coordinates,
    run_exact_exclusion,
    elementary_difference_polynomial,
)


class DegreeTwentyM15SixRootSliceTests(unittest.TestCase):
    def test_witness_orbits_cover_all_labelled_assignments(self):
        reps = set(canonical_witness_orbits())
        self.assertEqual(len(reps), 151)
        for assignment in itertools.product(range(6), repeat=4):
            # The canonical representative must be represented in the orbit set.
            from degree20_m15_six_root_slice import canonical_witness_orbits
            def canon(a):
                relabel = {}
                next_label = 2
                out = []
                for root in a:
                    if root < 2:
                        out.append(root)
                    else:
                        if root not in relabel:
                            relabel[root] = next_label
                            next_label += 1
                        out.append(relabel[root])
                return tuple(out)
            self.assertIn(canon(assignment), reps)

    def test_centroid_and_hasse_difference_identity(self):
        x, y, z = VARIABLES
        roots = root_coordinates()
        centroid = sum(
            (m * root for m, root in zip(MULTIPLICITIES, roots)),
            sp.Poly(0, *VARIABLES, domain=sp.QQ),
        )
        self.assertEqual(centroid, sp.Poly(0, *VARIABLES, domain=sp.QQ))

        T = sp.Symbol("T")
        for j, multiplicity in enumerate(MULTIPLICITIES):
            shifted = T**multiplicity
            for ell, other_mult in enumerate(MULTIPLICITIES):
                if ell != j:
                    shifted *= (roots[j].as_expr() - roots[ell].as_expr() + T) ** other_mult
            shifted = sp.Poly(sp.expand(shifted), T, domain=sp.QQ.frac_field(x, y, z))
            for derivative_order in (15, 16, 17, 18):
                direct = shifted.coeff_monomial(T**derivative_order)
                encoded = elementary_difference_polynomial(
                    roots, j, 20 - derivative_order
                )
                self.assertEqual(
                    sp.cancel(direct - encoded.as_expr()), 0,
                    (j, derivative_order),
                )

    def test_every_exact_witness_ideal_is_unit(self):
        result = run_exact_exclusion()
        self.assertEqual(result["labelled_witness_assignments"], 1296)
        self.assertEqual(result["symmetry_orbits"], 151)
        self.assertEqual(result["exact_QQ_groebner_checks"], 151)
        self.assertEqual(result["unit_ideals"], 151)
        self.assertEqual(result["unresolved"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
