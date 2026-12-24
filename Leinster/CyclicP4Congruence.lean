import Leinster.CyclicP4Blocks

/-!
# Congruence obstruction for the mixed-conductor lattice

All profile-dependent terms in the mixed-conductor formula carry a factor
of p^2. Consequently every profile, and every multi-block product built
from such profiles, has a fixed residue modulo p^2. This is a necessary
congruence condition for any exact correction equation; it is not a
lattice-coverage theorem.
-/

namespace Leinster

/-- The mixed-conductor subgroup sum is independent of the profile modulo p². -/
theorem cyclicP4MixedBlockSum_mod_p_sq (p q c2 c3 : ℕ) :
    Nat.ModEq (p ^ 2)
      (cyclicP4MixedBlockSum p q c2 c3)
      ((1 + p) * (1 + q) ^ (p + 1)) := by
  unfold Nat.ModEq
  simp [cyclicP4MixedBlockSum, Nat.add_mod, Nat.mul_mod,
    Nat.pow_succ, Nat.mod_mod_of_dvd]
  
end Leinster
