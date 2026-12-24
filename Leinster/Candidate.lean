import Mathlib
import Leinster.Basic

/-!
# Arithmetic for the current odd-order candidate

The candidate under investigation is H = (C7 × C13 × C19) ⋊ C27,
with C27 acting through its quotient C3 by the explicit scalars
2 mod 7, 3 mod 13, and 7 mod 19, and A = C833. These scalars are
certified in Leinster/Scalars.lean to be nontrivial cube roots of unity.

The next structural tasks are to classify the normal subgroups of H and
prove that normal subgroups of H × A split. The common prime 7 means that
ordinary coprime-order multiplicativity cannot be invoked.

The theorems below verify integer arithmetic only. They do not assert the
group-theoretic classification.
-/

namespace Leinster

/-- Sum of orders of invariant coordinate subproducts of C7 × C13 × C19. -/
theorem candidate_module_subproduct_sum :
    (1 + 7) * (1 + 13) * (1 + 19) = 2240 := by
  norm_num

/-- Proposed normal-subgroup sum for H, conditional on its classification. -/
theorem candidate_core_sum_arithmetic :
    13 * ((1 + 7) * (1 + 13) * (1 + 19)) +
      27 * (7 * 13 * 19) = 75803 := by
  norm_num

/-- Divisor sum of 833 = 7^2 * 17. -/
theorem candidate_correction_sum_arithmetic :
    (1 + 7 + 49) * (1 + 17) = 1026 := by
  norm_num

/-- Product of the candidate orders. -/
theorem candidate_order_arithmetic :
    (7 * 13 * 19 * 27) * 833 = 38886939 := by
  norm_num

/-- Exact numerical identity needed for the Leinster equation. -/
theorem candidate_leinster_arithmetic :
    75803 * 1026 = 2 * ((7 * 13 * 19 * 27) * 833) := by
  norm_num

/-- The same identity written as the two blocks in the full normal-sum count. -/
theorem candidate_full_normal_sum_arithmetic :
    13 * 8 * 14 * 20 * 57 * 18 +
      27 * 7 * 13 * 19 * 57 * 18 =
        2 * (7 * 13 * 19 * 49 * 17 * 27) := by
  norm_num

end Leinster
