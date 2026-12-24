import Mathlib

/-!
# Arithmetic for the Zassenhaus metacyclic presentation of the core

The core H is ZM(1729, 27, 653), with presentation
a^1729 = b^27 = 1 and b⁻¹ab = a^653.
The ZM normal-subgroup theorem of De Medts--Maróti gives
  δ(H) = ∑_{d | 27} δ(gcd(653^d - 1, 1729)) / d.
The certificates below check the ZM parameters and the four divisor cases.
They do not re-prove that group-theoretic theorem.
-/

namespace Leinster

theorem candidate_zm_coprime_orders :
    Nat.Coprime 1729 27 := by
  norm_num [Nat.Coprime]

theorem candidate_zm_coprime_r_sub_one :
    Nat.Coprime 1729 (653 - 1) := by
  norm_num [Nat.Coprime]

theorem candidate_zm_action_order :
    (653 : ZMod 1729) ^ 27 = 1 := by
  norm_num

theorem candidate_zm_gcd_one :
    Nat.gcd (653 ^ 1 - 1) 1729 = 1 := by
  norm_num

theorem candidate_zm_gcd_three :
    Nat.gcd (653 ^ 3 - 1) 1729 = 1729 := by
  norm_num

theorem candidate_zm_gcd_nine :
    Nat.gcd (653 ^ 9 - 1) 1729 = 1729 := by
  norm_num

theorem candidate_zm_gcd_twentyseven :
    Nat.gcd (653 ^ 27 - 1) 1729 = 1729 := by
  norm_num

/-- The rational value of the ZM divisor formula for H. -/
theorem candidate_zm_delta_formula :
    (1 : ℚ) + (2240 : ℚ) / 1729 *
      ((1 : ℚ) / 3 + 1 / 9 + 1 / 27) =
        (75803 : ℚ) / 46683 := by
  norm_num

end Leinster
