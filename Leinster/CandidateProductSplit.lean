import Mathlib
import Leinster.CandidateZM
import Leinster.CandidateZMQuotientCenter
import Leinster.GoursatKernel
import Leinster.NormalSumProduct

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
  have h := pow_card_eq_one a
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

end Leinster
