import Mathlib
import Leinster.CandidateCoreNormalSum
import Leinster.CandidateProductSplit

namespace Leinster

/-- The cyclic correction C833 has normal-subgroup order sum 1,026. -/
theorem candidateCorrection_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateCorrection = 1026 := by
  rw [normalSubgroupOrderSum_cyclic]
  norm_num [CandidateCorrection, Nat.divisors]

/-- The full 38,886,939-order candidate has normal-subgroup sum 77,773,878. -/
theorem candidateGroup_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateGroup = 77773878 := by
  rw [candidateGroup_normalSum_mul,
    candidateCore_normalSubgroupOrderSum,
    candidateCorrection_normalSubgroupOrderSum]
  norm_num

/-- The candidate satisfies the exact Leinster equation. -/
theorem candidateGroup_isLeinster :
    IsLeinster CandidateGroup := by
  change normalSubgroupOrderSum CandidateGroup =
    2 * Fintype.card CandidateGroup
  rw [candidateGroup_normalSubgroupOrderSum, candidateGroup_card]
  norm_num

/-- The candidate has odd order. -/
theorem candidateGroup_isOddOrderLeinster :
    IsOddOrderLeinster CandidateGroup := by
  exact ⟨candidateGroup_isLeinster, candidateGroup_odd⟩

/-- The candidate is nonabelian because its first direct factor is nonabelian. -/
theorem candidateGroup_nonabelian :
    ¬ ∀ x y : CandidateGroup, x * y = y * x := by
  intro h
  apply candidateCore_nonabelian
  intro x y
  have hxy := h (x, 1) (y, 1)
  exact congrArg Prod.fst hxy

end Leinster
