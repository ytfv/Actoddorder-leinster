import Mathlib

/-!
# Exact arithmetic for the 46,683 × 833 candidate

These lemmas record only the numerical cancellation used in the exploratory
candidate. They do not assert that the direct product has multiplicative
normal-subgroup sum: the two orders share a factor of 7.
-/

namespace Leinster

/-- The two proposed normal-subgroup-sum ratios multiply to exactly two. -/
theorem candidate_ratio_cancellation :
    (75803 : ℚ) / 46683 * ((1026 : ℚ) / 833) = 2 := by
  norm_num

/-- The candidate factors are not coprime: both orders are divisible by 7. -/
theorem candidate_factors_share_seven :
    7 ∣ 46683 ∧ 7 ∣ 833 := by
  norm_num

end Leinster
