import Mathlib
import Leinster.CandidateZM
import Leinster.CandidateProductSplit
import Leinster.CandidateCoreNormalSum
import Leinster.CyclicNormalSum

namespace Leinster

/-- The cyclic correction factor C_833 contributes σ(833)=1,026. -/
theorem candidateCorrection_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateCorrection = 1026 := by
  have hcard : Nat.card CandidateCorrection = 833 := by
    norm_num [CandidateCorrection]
  rw [normalSubgroupOrderSum_cyclic, hcard]
  norm_num [Nat.divisors]

/-- The complete normal-subgroup order sum of the 38,886,939-order group. -/
theorem candidateGroup_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateGroup = 77773878 := by
  rw [candidateGroup_normalSum_mul,
    candidateCore_normalSubgroupOrderSum,
    candidateCorrection_normalSubgroupOrderSum]
  norm_num

/-- The concrete 38,886,939-order candidate is a Leinster group. -/
theorem candidateGroup_isLeinster : IsLeinster CandidateGroup := by
  unfold IsLeinster
  rw [candidateGroup_normalSubgroupOrderSum, candidateGroup_card]
  norm_num

/-- The candidate is nonabelian because its ZM core is nonabelian. -/
theorem candidateGroup_nonabelian :
    ∃ x y : CandidateGroup, x * y ≠ y * x := by
  by_contra h
  push_neg at h
  apply candidateCore_nonabelian
  intro x y
  have hxy := h (x, 1) (y, 1)
  exact congrArg Prod.fst hxy

/-- The concrete candidate is an odd-order nonabelian Leinster group. -/
theorem candidateGroup_isOddOrderNonabelianLeinster :
    IsOddOrderLeinster CandidateGroup ∧
      ∃ x y : CandidateGroup, x * y ≠ y * x := by
  exact ⟨⟨candidateGroup_isLeinster, candidateGroup_odd⟩,
    candidateGroup_nonabelian⟩

end Leinster
