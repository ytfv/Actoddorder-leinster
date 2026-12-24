import Mathlib
import Leinster.CandidateZM
import Leinster.CandidateProductSplit
import Leinster.CandidateCoreNormalSum
import Leinster.CyclicNormalSum
import Leinster.Infinitude

/-!
# A fully formal odd-order nonabelian Leinster example

This file assembles the core normal-subgroup classification, the
Goursat splitting theorem for the correction factor, and the exact
divisor sum of C833.  It proves existence of one example, not
infinitude.
-/

namespace Leinster

/-- The divisor-order sum of the cyclic correction factor C833. -/
theorem candidateCorrection_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateCorrection = 1026 := by
  rw [normalSubgroupOrderSum_cyclic]
  norm_num [CandidateCorrection, Nat.divisors]

/-- The full normal-subgroup order sum of the 38,886,939-order candidate. -/
theorem candidateGroup_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateGroup =
      2 * Fintype.card CandidateGroup := by
  rw [candidateGroup_normalSum_mul,
    candidateCore_normalSubgroupOrderSum,
    candidateCorrection_normalSubgroupOrderSum,
    candidateGroup_card]
  norm_num

/-- The concrete candidate satisfies the Leinster equation and has odd order. -/
theorem candidateGroup_isOddOrderLeinster :
    IsOddOrderLeinster CandidateGroup :=
  ⟨candidateGroup_normalSubgroupOrderSum, candidateGroup_odd⟩

/-- The full candidate remains nonabelian because its core is nonabelian. -/
theorem candidateGroup_nonabelian :
    ∃ x y : CandidateGroup, x * y ≠ y * x := by
  by_contra h
  push_neg at h
  apply candidateCore_nonabelian
  intro x y
  exact congrArg Prod.fst (h (x, 1) (y, 1))

/-- The candidate gives a concrete witness to the canonical Fin-order predicate. -/
theorem candidateGroup_hasOddOrderNonabelianLeinster :
    HasOddOrderNonabelianLeinster (Fintype.card CandidateGroup) :=
  hasOddOrderNonabelianLeinster_of_group CandidateGroup
    candidateGroup_isOddOrderLeinster candidateGroup_nonabelian

end Leinster
