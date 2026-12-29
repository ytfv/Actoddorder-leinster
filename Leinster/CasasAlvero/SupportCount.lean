import Mathlib

/-!
# Casas–Alvero: degree-20 support count

This elementary count is used only after combining two separate inputs:
the published support-size reduction (which forces at least three supported
coefficients) and the published degree-20 multiplicity bound (which forces
the least supported index to be at most six). This file proves the counting
identity, not either external input.
-/

namespace Leinster.CasasAlvero

/-- The number of three-element supports in {1,...,18} whose least element
is at most 6. The excluded supports are exactly the triples in {7,...,18}. -/
theorem degree20_filtered_support_triples :
    Nat.choose 18 3 - Nat.choose 12 3 = 596 := by
  norm_num

end Leinster.CasasAlvero
