import Mathlib
import Leinster.SecondCandidateZM
import Leinster.SecondCandidateZMQuotientCenter
import Leinster.GoursatKernel
import Leinster.NormalSumProduct
import Leinster.SecondCandidateCoreNormalSum
import Leinster.CyclicNormalSum
import Leinster.Infinitude
import Leinster.SecondCandidateArithmetic

/-!
# Goursat splitting for the concrete 38-million-order candidate

The center of every normal quotient of the ZM core has exponent dividing
27. The cyclic correction factor has exponent dividing 69725, and these
exponents are coprime. The general Goursat criterion therefore gives
coordinate splitting and multiplicativity of the normal-subgroup sum.
-/

namespace Leinster

/-- Every element of the cyclic correction factor is killed by 69725. -/
theorem secondCandidateCorrection_exp_69725 (a : SecondCandidateCorrection) :
    a ^ 69725 = 1 := by
  have h := pow_card_eq_one a
  simpa [SecondCandidateCorrection] using h

/-- The normal-subgroup order sum factors across the candidate product. -/
theorem secondCandidateGroup_normalSum_mul :
    normalSubgroupOrderSum SecondCandidateGroup =
      normalSubgroupOrderSum SecondCandidateCore *
        normalSubgroupOrderSum SecondCandidateCorrection := by
  apply normalSubgroupOrderSum_mul_of_coprime_exponents
    (G := SecondCandidateCore) (A := SecondCandidateCorrection) 27 69725
  · norm_num
  · exact secondCandidateCorrection_exp_69725
  · intro N hN g hg
    have hK : (firstAxisKernel N).Normal :=
      firstAxisKernel_normal N hN
    have hcenter : ∀ x : SecondCandidateCore,
        x * g * x⁻¹ * g⁻¹ ∈ firstAxisKernel N := by
      intro x
      exact firstProjection_commutator_mem_kernel N hN hg x
    exact secondCandidateCore_central_mod_normal_pow_27
      (firstAxisKernel N) hK g hcenter


/-- The cyclic correction factor has normal-subgroup order sum 1,026. -/
theorem secondCandidateCorrection_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateCorrection = 86490 := by
  rw [normalSubgroupOrderSum_cyclic]
  have hcard : Nat.card SecondCandidateCorrection = 69725 := by
    rw [Nat.card_eq_fintype_card]
    norm_num [SecondCandidateCorrection]
  rw [hcard]
  change (∑ d ∈ Nat.divisors 69725, d) = 86490
  rw [Nat.sum_divisors (by norm_num : 69725 ≠ 0)]
  norm_num [Nat.primeFactors, Nat.factorization]

/-- The second 164,633,066,325-order candidate is a Leinster group. -/
theorem secondCandidateGroup_isLeinster : IsLeinster SecondCandidateGroup := by
  unfold IsLeinster
  rw [secondCandidateGroup_normalSum_mul,
    secondCandidateCore_normalSubgroupOrderSum_value,
    secondCandidateCorrection_normalSubgroupOrderSum,
    secondCandidateGroup_card]
  norm_num

/-- The second concrete candidate is nonabelian. -/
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


/-- The concrete 164,633,066,325-order group inhabits the infinitude target's
canonical-order predicate. -/
theorem secondCandidate_has_odd_order_nonabelian_leinster :
    HasOddOrderNonabelianLeinster 164633066325 := by
  rcases secondCandidateGroup_isOddOrderNonabelianLeinster with ⟨h, hnonabelian⟩
  have h' := hasOddOrderNonabelianLeinster_of_group
    SecondCandidateGroup h hnonabelian
  simpa [secondCandidateGroup_card] using h'

/-- The verified candidate inhabits the canonical infinitude predicate. -/
theorem secondCandidateGroup_hasOddOrderNonabelianLeinster :
    HasOddOrderNonabelianLeinster 164633066325 := by
  have h := hasOddOrderNonabelianLeinster_of_group
    SecondCandidateGroup secondCandidateGroup_isOddOrderNonabelianLeinster.1
      secondCandidateGroup_isOddOrderNonabelianLeinster.2
  simpa [secondCandidateGroup_card] using h

end Leinster
