import Mathlib
import Leinster.CandidateZM
import Leinster.CandidateZMQuotientCenter
import Leinster.GoursatKernel
import Leinster.NormalSumProduct
import Leinster.CandidateCoreNormalSum
import Leinster.CyclicNormalSum
import Leinster.Infinitude

/-!
# Goursat splitting for the concrete 38-million-order candidate

The center of every normal quotient of the ZM core has exponent dividing
27. The cyclic correction factor has exponent dividing 833, and these
exponents are coprime. The general Goursat criterion therefore gives
coordinate splitting and multiplicativity of the normal-subgroup sum.
-/

namespace Leinster

/-- Every element of the cyclic correction factor is killed by 833. -/
theorem candidateCorrection_exp_833 (a : CandidateCorrection) :
    a ^ 833 = 1 := by
  have h : a ^ Fintype.card CandidateCorrection = 1 := pow_card_eq_one
  simpa [CandidateCorrection] using h

/-- The normal-subgroup order sum factors across the candidate product. -/
theorem candidateGroup_normalSum_mul :
    normalSubgroupOrderSum CandidateGroup =
      normalSubgroupOrderSum CandidateCore *
        normalSubgroupOrderSum CandidateCorrection := by
  apply normalSubgroupOrderSum_mul_of_coprime_exponents
    (G := CandidateCore) (A := CandidateCorrection) 27 833
  · norm_num
  · exact candidateCorrection_exp_833
  · intro N hN g hg
    have hK : (firstAxisKernel N).Normal :=
      firstAxisKernel_normal N hN
    have hcenter : ∀ x : CandidateCore,
        x * g * x⁻¹ * g⁻¹ ∈ firstAxisKernel N := by
      intro x
      exact firstProjection_commutator_mem_kernel N hN hg x
    exact candidateCore_central_mod_normal_pow_27
      (firstAxisKernel N) hK g hcenter


/-- The cyclic correction factor has normal-subgroup order sum 1,026. -/
theorem candidateCorrection_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateCorrection = 1026 := by
  rw [normalSubgroupOrderSum_cyclic]
  have hcard : Nat.card CandidateCorrection = 833 := by
    rw [Nat.card_eq_fintype_card]
    norm_num [CandidateCorrection]
  have hdivsum : (Nat.divisors 833).sum id = 1026 := by
    rw [show 833 = 7 ^ 2 * 17 by norm_num]
    rw [Nat.Coprime.divisors_mul
      (by norm_num [Nat.Coprime] : Nat.Coprime (7 ^ 2) 17)]
    rw [Finset.sum_map]
    change (∑ x ∈ ((7 ^ 2).divisors ×ˢ Nat.divisors 17).attach,
      (↑x).1 * (↑x).2) = _
    rw [Finset.sum_attach]
    simp [Finset.sum_product,
      Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 7),
      Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 17)]
  rw [hcard, hdivsum]

/-- The 38,886,939-order candidate is a Leinster group. -/
theorem candidateGroup_isLeinster : IsLeinster CandidateGroup := by
  unfold IsLeinster
  rw [candidateGroup_normalSum_mul,
    candidateCore_normalSubgroupOrderSum_value,
    candidateCorrection_normalSubgroupOrderSum,
    candidateGroup_card]

/-- The concrete candidate is nonabelian. -/
theorem candidateGroup_nonabelian :
    ∃ x y : CandidateGroup, x * y ≠ y * x := by
  have hcore : ∃ x y : CandidateCore, x * y ≠ y * x := by
    by_contra h
    push_neg at h
    exact candidateCore_nonabelian h
  rcases hcore with ⟨x, y, hxy⟩
  refine ⟨(x, 1), (y, 1), ?_⟩
  simpa using hxy

/-- The project has a formally specified odd-order nonabelian Leinster example. -/
theorem candidateGroup_isOddOrderNonabelianLeinster :
    IsOddOrderLeinster CandidateGroup ∧
      ∃ x y : CandidateGroup, x * y ≠ y * x := by
  exact ⟨⟨candidateGroup_isLeinster, candidateGroup_odd⟩,
    candidateGroup_nonabelian⟩


/-- The concrete 38,886,939-order group inhabits the infinitude target's
canonical-order predicate. -/
theorem candidate_has_odd_order_nonabelian_leinster :
    HasOddOrderNonabelianLeinster 38886939 := by
  rcases candidateGroup_isOddOrderNonabelianLeinster with ⟨h, hnonabelian⟩
  have h' := hasOddOrderNonabelianLeinster_of_group
    CandidateGroup h hnonabelian
  rw [candidateGroup_card] at h'
  exact h'

/-- The verified candidate inhabits the canonical infinitude predicate. -/
theorem candidateGroup_hasOddOrderNonabelianLeinster :
    HasOddOrderNonabelianLeinster 38886939 := by
  have h := hasOddOrderNonabelianLeinster_of_group
    CandidateGroup candidateGroup_isOddOrderNonabelianLeinster.1
      candidateGroup_isOddOrderNonabelianLeinster.2
  rw [candidateGroup_card] at h
  exact h

end Leinster
