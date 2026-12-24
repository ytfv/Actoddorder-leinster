import Leinster.CandidateZM
import Leinster.GoursatKernel

namespace Leinster

set_option maxRecDepth 1000000
set_option maxHeartbeats 2000000

/-- In multiplicative notation, the candidate scalar is the 653rd power map. -/
theorem candidateZMScalarAut_apply (v : CandidateV) :
    candidateZMScalarAut v = v ^ 653 := by
  ext
  simp [candidateZMScalarAut, candidateZMScalarAddEquiv,
    candidateZMScalarUnit]

/-- Conjugation by an arbitrary semidirect-product element acts on V
through its complement coordinate. -/
theorem candidateCore_commutator_with_inl
    (x : CandidateCore) (v : CandidateV) :
    x * SemidirectProduct.inl v * x⁻¹ *
        (SemidirectProduct.inl v)⁻¹ =
      SemidirectProduct.inl
        (candidateZMAction x.right v * v⁻¹) :=
  semidirect_inl_commutator candidateZMAction x v

/-- Commuting with the complement generator modulo K kills the V-coordinate. -/
theorem candidateCore_complement_commutator (x : CandidateCore) :
    SemidirectProduct.inr candidateKGenerator * x *
        SemidirectProduct.inr candidateKGenerator⁻¹ * x⁻¹ =
      SemidirectProduct.inl
        (candidateZMScalarAut x.left * x.left⁻¹) := by
  let inrK : CandidateK →* CandidateCore :=
    @SemidirectProduct.inr CandidateV CandidateK inferInstance inferInstance
      candidateZMAction
  have hx : x = SemidirectProduct.inl x.left * inrK x.right := by
    simp [inrK]
  have hx_inv : x⁻¹ =
      (SemidirectProduct.inl x.left * inrK x.right)⁻¹ :=
    congrArg Inv.inv hx
  have hK0 : x.right * candidateKGenerator⁻¹ * x.right⁻¹ =
      candidateKGenerator⁻¹ := by
    simp [mul_assoc, mul_comm, mul_left_comm]
  have hK :
      inrK x.right * inrK candidateKGenerator⁻¹ *
          (inrK x.right)⁻¹ = inrK candidateKGenerator⁻¹ := by
    calc
      inrK x.right * inrK candidateKGenerator⁻¹ *
          (inrK x.right)⁻¹ =
        inrK (x.right * candidateKGenerator⁻¹ * x.right⁻¹) := by
          simp only [map_mul, map_inv]
      _ = inrK candidateKGenerator⁻¹ := by rw [hK0]
  change inrK candidateKGenerator * x *
      inrK candidateKGenerator⁻¹ * x⁻¹ =
    SemidirectProduct.inl
      (candidateZMScalarAut x.left * x.left⁻¹)
  calc
    inrK candidateKGenerator * x *
        inrK candidateKGenerator⁻¹ * x⁻¹ =
      inrK candidateKGenerator *
        SemidirectProduct.inl x.left *
        (inrK x.right *
          inrK candidateKGenerator⁻¹ *
          (inrK x.right)⁻¹) *
        (SemidirectProduct.inl x.left)⁻¹ := by
          conv_lhs =>
            arg 1
            arg 1
            arg 2
            rw [hx]
          conv_lhs =>
            arg 2
            rw [hx_inv]
          simp only [map_inv, mul_inv_rev]
          group
    _ = inrK candidateKGenerator *
        SemidirectProduct.inl x.left *
        inrK candidateKGenerator⁻¹ *
        (SemidirectProduct.inl x.left)⁻¹ := by rw [hK]
    _ = SemidirectProduct.inl
        (candidateZMAction candidateKGenerator x.left * x.left⁻¹) := by
      simpa [inrK, map_inv] using
        (semidirect_inr_inl_commutator candidateZMAction
          candidateKGenerator x.left)
    _ = SemidirectProduct.inl
        (candidateZMScalarAut x.left * x.left⁻¹) := by
      rw [candidateZMAction_apply_generator]

/--
Every element central modulo a normal subgroup of the candidate core has
27th power in that subgroup.  The complement generator acts on the cyclic
kernel by the fixed-point-free scalar 653, whose difference from 1 is the
unit 652 modulo 1729.  Thus the V-coordinate of a central coset vanishes;
the coset is represented by an element of C27.
-/
theorem candidateCore_central_mod_normal_pow_27
    (K : Subgroup CandidateCore) (hK : K.Normal)
    (x : CandidateCore)
    (hcentral : ∀ g : CandidateCore, g * x * g⁻¹ * x⁻¹ ∈ K) :
    x ^ 27 ∈ K := by
  classical
  letI : K.Normal := hK
  let W : Subgroup CandidateV := Subgroup.comap SemidirectProduct.inl K
  have hcomm :
      SemidirectProduct.inl
          (candidateZMScalarAut x.left * x.left⁻¹) ∈ K := by
    have hh := hcentral (SemidirectProduct.inr candidateKGenerator)
    rw [← map_inv, candidateCore_complement_commutator] at hh
    exact hh
  have hdiff : candidateZMScalarAut x.left * x.left⁻¹ ∈ W := hcomm
  have hpow : x.left ^ 652 ∈ W := by
    rw [candidateZMScalarAut_apply] at hdiff
    simpa [pow_succ, mul_assoc] using hdiff
  have horder : x.left ^ 1729 = 1 := by
    have hcard : Fintype.card CandidateV = 1729 := by
      norm_num [CandidateV]
    have hdvd : orderOf x.left ∣ 1729 := by
      have h : orderOf x.left ∣ Fintype.card CandidateV := orderOf_dvd_card
      simpa [hcard] using h
    exact (orderOf_dvd_iff_pow_eq_one).mp hdvd
  have hpow' : x.left ^ (652 * 358) ∈ W := by
    rw [pow_mul]
    exact W.pow_mem hpow 358
  have hexp : x.left ^ (652 * 358) = x.left := by
    have hnum : 652 * 358 = 1 + 1729 * 135 := by norm_num
    calc
      x.left ^ (652 * 358) = x.left ^ (1 + 1729 * 135) := by rw [hnum]
      _ = x.left * (x.left ^ 1729) ^ 135 := by
        rw [pow_add, pow_mul]
        simp
      _ = x.left := by simp [horder]
  have hleft : x.left ∈ W := by
    rw [← hexp]
    exact hpow'
  have hinl : SemidirectProduct.inl x.left ∈ K := hleft
  have hcoset :
      QuotientGroup.mk' K x =
        QuotientGroup.mk' K (SemidirectProduct.inr x.right) := by
    have hx : x = SemidirectProduct.inl x.left * SemidirectProduct.inr x.right :=
      (SemidirectProduct.inl_left_mul_inr_right x).symm
    have hinlq : QuotientGroup.mk' K (SemidirectProduct.inl x.left) = 1 :=
      (QuotientGroup.eq_one_iff _).2 hinl
    calc
      QuotientGroup.mk' K x =
          QuotientGroup.mk' K
            (SemidirectProduct.inl x.left * SemidirectProduct.inr x.right) :=
              congrArg (QuotientGroup.mk' K) hx
      _ = QuotientGroup.mk' K (SemidirectProduct.inr x.right) := by
            rw [map_mul, hinlq]
            simp
  have hright : x.right ^ 27 = 1 := by
    have hcard : Fintype.card CandidateK = 27 := by
      norm_num [CandidateK]
    have hdvd : orderOf x.right ∣ 27 := by
      have h : orderOf x.right ∣ Fintype.card CandidateK := orderOf_dvd_card
      simpa [hcard] using h
    exact (orderOf_dvd_iff_pow_eq_one).mp hdvd
  have hq : QuotientGroup.mk' K (x ^ 27) = 1 := by
    calc
      QuotientGroup.mk' K (x ^ 27) =
          (QuotientGroup.mk' K x) ^ 27 := by simp
      _ = (QuotientGroup.mk' K
          (SemidirectProduct.inr x.right)) ^ 27 := by rw [hcoset]
      _ = QuotientGroup.mk' K
          (SemidirectProduct.inr (x.right ^ 27)) := by simp
      _ = 1 := by rw [hright]; simp
  exact (QuotientGroup.eq_one_iff (x ^ 27)).mp hq

/-- The Goursat common quotient for the candidate product is annihilated by 27. -/
theorem candidateGroup_first_projection_pow_27
    (N : Subgroup (CandidateCore × CandidateCorrection)) (hN : N.Normal) :
    ∀ p : CandidateCore,
      (∀ g : CandidateCore, g * p * g⁻¹ * p⁻¹ ∈ firstAxisKernel N) →
        p ^ 27 ∈ firstAxisKernel N := by
  intro p hp
  exact candidateCore_central_mod_normal_pow_27
    (firstAxisKernel N) (firstAxisKernel_normal N hN) p hp

/-- Every normal subgroup of the proposed candidate splits across its axes. -/
theorem candidateGroup_normal_subgroup_splits
    (N : Subgroup CandidateGroup) (hN : N.Normal) :
    N = (firstAxisKernel N).prod (secondAxisKernel N) := by
  have hexp : ∀ a : CandidateCorrection, a ^ 833 = 1 := by
    intro a
    have hcard : Fintype.card CandidateCorrection = 833 := by
      norm_num [CandidateCorrection]
    have hdvd : orderOf a ∣ 833 := by
      have h : orderOf a ∣ Fintype.card CandidateCorrection := orderOf_dvd_card
      simpa [hcard] using h
    exact (orderOf_dvd_iff_pow_eq_one).mp hdvd
  have hproj := firstProjection_le_kernel_of_commutator_exponent
    N hN 27 833 (by norm_num [Nat.Coprime]) hexp
    (candidateGroup_first_projection_pow_27 N hN)
  exact subgroup_eq_prod_axisKernels N hproj

end Leinster
