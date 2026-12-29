import Mathlib

/-!
# Casas–Alvero: first degree-20 support count

This file formalises the elementary counting step used by the degree-20
research note. It is deliberately separate from the substantive argument:
the multiplicity bound used to select these supports is external and
computer-assisted, and is not proved here.
-/

namespace Leinster.CasasAlvero

/-- There are 596 three-element subsets of {1, ..., 18} whose least element
is at most 6: remove the choose 12 3 subsets contained in {7, ..., 18}. -/
theorem degree20_filtered_support_triples :
    Nat.choose 18 3 - Nat.choose 12 3 = 596 := by
  norm_num

end Leinster.CasasAlvero
