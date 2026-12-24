import Mathlib
import Leinster.CandidateCoreNormalSum
import Leinster.CyclicNormalSum
import Leinster.NormalSumProduct

namespace Leinster

/-- The divisor sum of 833, the cyclic correction factor. -/
theorem candidateCorrection_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateCorrection = 1026 := by
  rw [normalSubgroupOrderSum_cyclic]
  norm_num [CandidateCorrection, Nat.divisors]

/-- The concrete 38,886,939-order candidate is an odd-order Leinster group. -/
theorem candidateGroup_isOddOrderLeinster :
    IsOddOrderLeinster CandidateGroup := by
  have hcop : Nat.Coprime (Fintype.card CandidateCore)
      (Fintype.card CandidateCorrection) := by
    rw [candidateCore_card]
    norm_num [CandidateCorrection]
  have hsum :
      normalSubgroupOrderSum CandidateGroup =
        normalSubgroupOrderSum CandidateCore *
          normalSubgroupOrderSum CandidateCorrection := by
    exact normalSubgroupOrderSum_mul_of_coprime_card hcop
  have hcard : Fintype.card CandidateGroup =
      Fintype.card CandidateCore * Fintype.card CandidateCorrection := by
    simp [CandidateGroup]
  refine ⟨?_, ?_⟩
  · unfold IsLeinster
    rw [hsum, candidateCore_normalSubgroupOrderSum,
      candidateCorrection_normalSubgroupOrderSum,
      candidateCore_card]
    norm_num [CandidateGroup, CandidateCorrection]
  · exact candidateGroup_odd

/-- The candidate is nonabelian, since its core is nonabelian. -/
theorem candidateGroup_nonabelian :
    ∃ x y : CandidateGroup, x * y ≠ y * x := by
  classical
  rcases not_forall.mp candidateCore_nonabelian with ⟨x, hx⟩
  push_neg at hx
  rcases hx with ⟨y, hxy⟩
  exact ⟨(x, 1), (y, 1), by
    intro h
    exact hxy (congrArg Prod.fst h)⟩

end Leinster
