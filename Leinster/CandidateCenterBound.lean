import Mathlib
import Leinster.CandidateZM
import Leinster.GoursatKernel
import Leinster.SemidirectCenter

/-!
# Central exponent bound for the concrete ZM core

The complement C27 has exponent 27.  Raising any core element to the
27th power therefore lands in the cyclic kernel C1729.  If that power
is central modulo a normal subgroup, conjugation by the chosen
complement generator shows that its 652nd power lies in the subgroup.
Since gcd(652,1729)=1, the original 27th power lies there as well.
-/

namespace Leinster

/-- The scalar action is the 653rd power map on the multiplicative
cyclic kernel. -/
theorem candidateZMScalarAut_apply_pow (v : CandidateV) :
    candidateZMScalarAut v = v ^ 653 := by
  apply Multiplicative.toAdd_injective
  simp [candidateZMScalarAut, candidateZMScalarAddEquiv,
    candidateZMScalarUnit]

/-- The commutator of the chosen complement generator with a kernel
element is its 652nd power. -/
theorem candidateCore_generator_commutator (v : CandidateV) :
    SemidirectProduct.inr candidateKGenerator *
        SemidirectProduct.inl v *
        (SemidirectProduct.inr candidateKGenerator)⁻¹ *
        (SemidirectProduct.inl v)⁻¹ =
      SemidirectProduct.inl (v ^ 652) := by
  rw [semidirect_inr_inl_commutator]
  rw [candidateZMAction_apply_generator, candidateZMScalarAut_apply_pow]
  simp [pow_succ, mul_assoc]

/--
Every element which is central modulo a normal subgroup has its
27th power in that subgroup.
-/
theorem candidateCore_central_pow_27_mem
    (K : Subgroup CandidateCore) (hK : K.Normal)
    (x : CandidateCore)
    (hcenter : ∀ g : CandidateCore, g * x * g⁻¹ * x⁻¹ ∈ K) :
    x ^ 27 ∈ K := by
  letI : K.Normal := hK
  have hxbase : x ^ 27 ∈
      (SemidirectProduct.inl : CandidateV →* CandidateCore).range := by
    rw [SemidirectProduct.range_inl_eq_ker_rightHom]
    change SemidirectProduct.rightHom (x ^ 27) = 1
    rw [map_pow]
    have hpow : x.right ^ 27 = 1 := by
      have h := pow_card_eq_one x.right
      simpa [CandidateK] using h
    exact hpow
  obtain ⟨v, hv⟩ := (MonoidHom.mem_range).1 hxbase
  have hcenter27 : ∀ g : CandidateCore,
      g * x ^ 27 * g⁻¹ * (x ^ 27)⁻¹ ∈ K :=
    commutator_pow_mem K hK hcenter 27
  have hcomm : SemidirectProduct.inl (v ^ 652) ∈ K := by
    have h := hcenter27 (SemidirectProduct.inr candidateKGenerator)
    rw [hv, candidateCore_generator_commutator] at h
    exact h
  let q : CandidateCore ⧸ K :=
    QuotientGroup.mk' K (SemidirectProduct.inl v)
  have hq652 : q ^ 652 = 1 := by
    change QuotientGroup.mk' K ((SemidirectProduct.inl v) ^ 652) = 1
    rw [map_pow]
    have hq :
        QuotientGroup.mk' K (SemidirectProduct.inl (v ^ 652)) =
          QuotientGroup.mk' K 1 :=
      (QuotientGroup.eq_iff_div_mem).2 (by simpa using hcomm)
    exact hq
  have hvpow : v ^ 1729 = 1 := by
    have h := pow_card_eq_one v
    simpa [CandidateV] using h
  have hq1729 : q ^ 1729 = 1 := by
    change QuotientGroup.mk' K ((SemidirectProduct.inl v) ^ 1729) = 1
    rw [map_pow, map_pow, hvpow]
    simp
  have hcop : Nat.Coprime 652 1729 := by norm_num
  have hqone :=
    eq_one_of_pow_eq_one_coprime q 652 1729 hcop hq652 hq1729
  have hqeq :
      QuotientGroup.mk' K (SemidirectProduct.inl v) =
        QuotientGroup.mk' K 1 := by
    simpa [q] using hqone
  have hmem : (SemidirectProduct.inl v) / 1 ∈ K :=
    (QuotientGroup.eq_iff_div_mem).1 hqeq
  simpa [hv] using hmem

end Leinster
