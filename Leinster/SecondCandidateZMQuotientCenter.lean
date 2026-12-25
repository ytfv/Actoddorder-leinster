import Leinster.SecondCandidateZM
import Leinster.GoursatKernel

namespace Leinster

set_option maxRecDepth 1000000
set_option maxHeartbeats 2000000

/-- In multiplicative notation, the secondCandidate scalar is the 69631rd power map. -/
theorem secondCandidateZMScalarAut_apply (v : SecondCandidateV) :
    secondCandidateZMScalarAut v = v ^ 69631 := by
  ext
  simp [secondCandidateZMScalarAut, secondCandidateZMScalarAddEquiv,
    secondCandidateZMScalarUnit]

/-- Conjugation by an arbitrary semidirect-product element acts on V
through its complement coordinate. -/
theorem secondCandidateCore_commutator_with_inl
    (x : SecondCandidateCore) (v : SecondCandidateV) :
    x * SemidirectProduct.inl v * x⁻¹ *
        (SemidirectProduct.inl v)⁻¹ =
      SemidirectProduct.inl
        (secondCandidateZMAction x.right v * v⁻¹) :=
  semidirect_inl_commutator secondCandidateZMAction x v

/-- Commuting with the complement generator modulo K kills the V-coordinate. -/
theorem secondCandidateCore_complement_commutator (x : SecondCandidateCore) :
    SemidirectProduct.inr secondCandidateKGenerator * x *
        SemidirectProduct.inr secondCandidateKGenerator⁻¹ * x⁻¹ =
      SemidirectProduct.inl
        (secondCandidateZMScalarAut x.left * x.left⁻¹) := by
  let inrK : SecondCandidateK →* SecondCandidateCore :=
    @SemidirectProduct.inr SecondCandidateV SecondCandidateK inferInstance inferInstance
      secondCandidateZMAction
  have hx : x = SemidirectProduct.inl x.left * inrK x.right := by
    simp [inrK]
  have hx_inv : x⁻¹ =
      (SemidirectProduct.inl x.left * inrK x.right)⁻¹ :=
    congrArg Inv.inv hx
  have hK0 : x.right * secondCandidateKGenerator⁻¹ * x.right⁻¹ =
      secondCandidateKGenerator⁻¹ := by
    simp [mul_assoc, mul_comm, mul_left_comm]
  have hK :
      inrK x.right * inrK secondCandidateKGenerator⁻¹ *
          (inrK x.right)⁻¹ = inrK secondCandidateKGenerator⁻¹ := by
    calc
      inrK x.right * inrK secondCandidateKGenerator⁻¹ *
          (inrK x.right)⁻¹ =
        inrK (x.right * secondCandidateKGenerator⁻¹ * x.right⁻¹) := by
          simp only [map_mul, map_inv]
      _ = inrK secondCandidateKGenerator⁻¹ := by rw [hK0]
  change inrK secondCandidateKGenerator * x *
      inrK secondCandidateKGenerator⁻¹ * x⁻¹ =
    SemidirectProduct.inl
      (secondCandidateZMScalarAut x.left * x.left⁻¹)
  calc
    inrK secondCandidateKGenerator * x *
        inrK secondCandidateKGenerator⁻¹ * x⁻¹ =
      inrK secondCandidateKGenerator *
        SemidirectProduct.inl x.left *
        (inrK x.right *
          inrK secondCandidateKGenerator⁻¹ *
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
    _ = inrK secondCandidateKGenerator *
        SemidirectProduct.inl x.left *
        inrK secondCandidateKGenerator⁻¹ *
        (SemidirectProduct.inl x.left)⁻¹ := by rw [hK]
    _ = SemidirectProduct.inl
        (secondCandidateZMAction secondCandidateKGenerator x.left * x.left⁻¹) := by
      simpa [inrK, map_inv] using
        (semidirect_inr_inl_commutator secondCandidateZMAction
          secondCandidateKGenerator x.left)
    _ = SemidirectProduct.inl
        (secondCandidateZMScalarAut x.left * x.left⁻¹) := by
      rw [secondCandidateZMAction_apply_generator]

/--
Every element central modulo a normal subgroup of the secondCandidate core has
27th power in that subgroup. The complement generator acts on the cyclic
kernel by the fixed-point-free scalar 69631, whose difference from 1 is the
unit 69630 modulo 87451. Thus the V-coordinate of a central coset vanishes;
the coset is represented by an element of C27.
-/
theorem secondCandidateCore_central_mod_normal_pow_27
    (K : Subgroup SecondCandidateCore) (hK : K.Normal)
    (x : SecondCandidateCore)
    (hcentral : ∀ g : SecondCandidateCore, g * x * g⁻¹ * x⁻¹ ∈ K) :
    x ^ 27 ∈ K := by
  classical
  letI : K.Normal := hK
  let W : Subgroup SecondCandidateV := Subgroup.comap SemidirectProduct.inl K
  have hcomm :
      SemidirectProduct.inl
          (secondCandidateZMScalarAut x.left * x.left⁻¹) ∈ K := by
    have hh := hcentral (SemidirectProduct.inr secondCandidateKGenerator)
    rw [← map_inv, secondCandidateCore_complement_commutator] at hh
    exact hh
  have hdiff : secondCandidateZMScalarAut x.left * x.left⁻¹ ∈ W := hcomm
  have hpow : x.left ^ 69630 ∈ W := by
    rw [secondCandidateZMScalarAut_apply] at hdiff
    have heq : x.left ^ 69631 * x.left⁻¹ = x.left ^ 69630 := by
      rw [pow_succ]
      group
    rw [heq] at hdiff
    exact hdiff
  have horder : x.left ^ 87451 = 1 := by
    have hcard : Fintype.card SecondCandidateV = 87451 := by
      norm_num [SecondCandidateV]
    have hdvd : orderOf x.left ∣ 87451 := by
      have h : orderOf x.left ∣ Fintype.card SecondCandidateV := orderOf_dvd_card
      simpa [hcard] using h
    exact (orderOf_dvd_iff_pow_eq_one).mp hdvd
  have hpow' : x.left ^ (69630 * 64240) ∈ W := by
    rw [pow_mul]
    exact W.pow_mem hpow 64240
  have hexp : x.left ^ (69630 * 64240) = x.left := by
    have hnum : 69630 * 64240 = 1 + 87451 * 51149 := by norm_num
    calc
      x.left ^ (69630 * 64240) = x.left ^ (1 + 87451 * 51149) := by rw [hnum]
      _ = x.left * (x.left ^ 87451) ^ 51149 := by
        rw [pow_add, pow_mul]
        simp only [pow_one]
      _ = x.left := by
        rw [horder]
        simp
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
    have hcard : Fintype.card SecondCandidateK = 27 := by
      norm_num [SecondCandidateK]
    have hdvd : orderOf x.right ∣ 27 := by
      have h : orderOf x.right ∣ Fintype.card SecondCandidateK := orderOf_dvd_card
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

/-- The Goursat common quotient for the secondCandidate product is annihilated by 27. -/
theorem secondCandidateGroup_first_projection_pow_27
    (N : Subgroup (SecondCandidateCore × SecondCandidateCorrection)) (hN : N.Normal) :
    ∀ p : SecondCandidateCore,
      (∀ g : SecondCandidateCore, g * p * g⁻¹ * p⁻¹ ∈ firstAxisKernel N) →
        p ^ 27 ∈ firstAxisKernel N := by
  intro p hp
  exact secondCandidateCore_central_mod_normal_pow_27
    (firstAxisKernel N) (firstAxisKernel_normal N hN) p hp

/-- Every normal subgroup of the proposed secondCandidate splits across its axes. -/
theorem secondCandidateGroup_normal_subgroup_splits
    (N : Subgroup SecondCandidateGroup) (hN : N.Normal) :
    N = (firstAxisKernel N).prod (secondAxisKernel N) := by
  have hexp : ∀ a : SecondCandidateCorrection, a ^ 69725 = 1 := by
    intro a
    have hcard : Fintype.card SecondCandidateCorrection = 69725 := by
      norm_num [SecondCandidateCorrection]
    have hdvd : orderOf a ∣ 69725 := by
      have h : orderOf a ∣ Fintype.card SecondCandidateCorrection := orderOf_dvd_card
      simpa [hcard] using h
    exact (orderOf_dvd_iff_pow_eq_one).mp hdvd
  have hproj := firstProjection_le_kernel_of_commutator_exponent
    N hN 27 69725 (by norm_num [Nat.Coprime]) hexp
    (secondCandidateGroup_first_projection_pow_27 N hN)
  exact subgroup_eq_prod_axisKernels N hproj

end Leinster
