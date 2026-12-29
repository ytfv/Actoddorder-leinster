import Mathlib
import Leinster.SecondCandidateZM
import Leinster.GoursatKernel
import Leinster.NormalSumProduct
import Leinster.SecondCandidateCoreNormalSum
import Leinster.CyclicNormalSum
import Leinster.Infinitude

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

/-!
# Coprime-order splitting for the concrete second candidate

The core has order 2,361,177 and the cyclic correction has order 69,725.
These orders are coprime, so every subgroup of their direct product splits
across the two axes and the normal-subgroup order sum is multiplicative.
-/

namespace Leinster

/-- Every element of the cyclic correction factor is killed by 69725. -/
theorem secondCandidateCorrection_exp_69725 (a : SecondCandidateCorrection) :
    a ^ 69725 = 1 := by
  have h : a ^ Fintype.card SecondCandidateCorrection = 1 := by
    exact pow_card_eq_one
  simpa [SecondCandidateCorrection] using h

/-- The normal-subgroup order sum factors across the secondCandidate product. -/
theorem secondCandidateGroup_normalSum_mul :
    normalSubgroupOrderSum SecondCandidateGroup =
      normalSubgroupOrderSum SecondCandidateCore *
        normalSubgroupOrderSum SecondCandidateCorrection := by
  apply normalSubgroupOrderSum_mul_of_coprime_card
  rw [secondCandidateCore_card]
  norm_num [SecondCandidateCorrection]


/-- The cyclic correction factor has normal-subgroup order sum 86,490. -/
theorem secondCandidateCorrection_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateCorrection = 86490 := by
  rw [normalSubgroupOrderSum_cyclic]
  have hcard : Nat.card SecondCandidateCorrection = 69725 := by
    rw [Nat.card_eq_fintype_card]
    norm_num [SecondCandidateCorrection]
  rw [hcard]
  decide

/-- The 164,633,066,325-order second candidate is a Leinster group. -/
theorem secondCandidateGroup_isLeinster : IsLeinster SecondCandidateGroup := by
  unfold IsLeinster
  rw [secondCandidateGroup_normalSum_mul,
    secondCandidateCore_normalSubgroupOrderSum_value,
    secondCandidateCorrection_normalSubgroupOrderSum,
    secondCandidateGroup_card]

/-- The concrete secondCandidate is nonabelian. -/
theorem secondCandidateGroup_nonabelian :
    ∃ x y : SecondCandidateGroup, x * y ≠ y * x := by
  have hcore : ∃ x y : SecondCandidateCore, x * y ≠ y * x := by
    by_contra h
    push_neg at h
    exact secondCandidateCore_nonabelian h
  rcases hcore with ⟨x, y, hxy⟩
  refine ⟨(x, 1), (y, 1), ?_⟩
  simpa using hxy

/-- The project has a formally specified odd-order nonabelian Leinster example. -/
theorem secondCandidateGroup_isOddOrderNonabelianLeinster :
    IsOddOrderLeinster SecondCandidateGroup ∧
      ∃ x y : SecondCandidateGroup, x * y ≠ y * x := by
  exact ⟨⟨secondCandidateGroup_isLeinster, secondCandidateGroup_odd⟩,
    secondCandidateGroup_nonabelian⟩


/-- The concrete second candidate inhabits the infinitude target's
canonical-order predicate. -/
theorem secondCandidate_has_odd_order_nonabelian_leinster :
    HasOddOrderNonabelianLeinster 164633066325 := by
  rcases secondCandidateGroup_isOddOrderNonabelianLeinster with ⟨h, hnonabelian⟩
  rw [← secondCandidateGroup_card]
  exact hasOddOrderNonabelianLeinster_of_group
    SecondCandidateGroup h hnonabelian

/-- The verified secondCandidate inhabits the canonical infinitude predicate. -/
theorem secondCandidateGroup_hasOddOrderNonabelianLeinster :
    HasOddOrderNonabelianLeinster 164633066325 := by
  rw [← secondCandidateGroup_card]
  exact hasOddOrderNonabelianLeinster_of_group
    SecondCandidateGroup secondCandidateGroup_isOddOrderNonabelianLeinster.1
      secondCandidateGroup_isOddOrderNonabelianLeinster.2

end Leinster
