import Leinster.CasasAlvero.P5Quartic

/-!
# Exact residue witnesses in the degree-20 characteristic-five reduction

The quartic classification alone says that a reduction is one of three
polynomials. This file records the stronger, order-by-order information:
for each candidate, it determines all residues that can witness each of
the three nontrivial quartic Hasse derivatives.

These are residue-level statements only. They do not identify
characteristic-zero witnesses and do not by themselves exclude any
degree-20 case.
-/

namespace Leinster.CasasAlvero.P5

open Polynomial

/-- The residue r is a common root of P and Q. -/
def IsCommonRootAt (P Q : Polynomial (ZMod 5)) (r : ZMod 5) : Prop :=
  eval r P = 0 ∧ eval r Q = 0

/-- For U1, the first Hasse derivative is witnessed at exactly residue 1. -/
theorem U1_order1_witnesses (r : ZMod 5) :
    IsCommonRootAt U1 (hasseDeriv 1 U1) r ↔ r = 1 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U1, Polynomial.hasseDeriv_apply]

/-- For U1, the second Hasse derivative is witnessed at exactly residues 0 and 2. -/
theorem U1_order2_witnesses (r : ZMod 5) :
    IsCommonRootAt U1 (hasseDeriv 2 U1) r ↔ r = 0 ∨ r = 2 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U1, Polynomial.hasseDeriv_apply]

/-- For U1, the third Hasse derivative is witnessed at exactly residue 1. -/
theorem U1_order3_witnesses (r : ZMod 5) :
    IsCommonRootAt U1 (hasseDeriv 3 U1) r ↔ r = 1 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U1, Polynomial.hasseDeriv_apply]

/-- For U2, the first Hasse derivative is witnessed at exactly residue 3. -/
theorem U2_order1_witnesses (r : ZMod 5) :
    IsCommonRootAt U2 (hasseDeriv 1 U2) r ↔ r = 3 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U2, Polynomial.hasseDeriv_apply]

/-- For U2, the second Hasse derivative is witnessed at exactly residues 0 and 1. -/
theorem U2_order2_witnesses (r : ZMod 5) :
    IsCommonRootAt U2 (hasseDeriv 2 U2) r ↔ r = 0 ∨ r = 1 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U2, Polynomial.hasseDeriv_apply]

/-- For U2, the third Hasse derivative is witnessed at exactly residue 3. -/
theorem U2_order3_witnesses (r : ZMod 5) :
    IsCommonRootAt U2 (hasseDeriv 3 U2) r ↔ r = 3 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U2, Polynomial.hasseDeriv_apply]

/-- For U3, the first Hasse derivative is witnessed at exactly residue 0. -/
theorem U3_order1_witnesses (r : ZMod 5) :
    IsCommonRootAt U3 (hasseDeriv 1 U3) r ↔ r = 0 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U3, Polynomial.hasseDeriv_apply]

/-- For U3, the second Hasse derivative is witnessed at exactly residues 1 and 4. -/
theorem U3_order2_witnesses (r : ZMod 5) :
    IsCommonRootAt U3 (hasseDeriv 2 U3) r ↔ r = 1 ∨ r = 4 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U3, Polynomial.hasseDeriv_apply]

/-- For U3, the third Hasse derivative is witnessed at exactly residue 0. -/
theorem U3_order3_witnesses (r : ZMod 5) :
    IsCommonRootAt U3 (hasseDeriv 3 U3) r ↔ r = 0 := by
  fin_cases r <;> norm_num [IsCommonRootAt, U3, Polynomial.hasseDeriv_apply]

end Leinster.CasasAlvero.P5
