import Mathlib
import Leinster.ZMArithmetic
import Mathlib.GroupTheory.SpecificGroups.Cyclic
import Leinster.SemidirectCenter

/-!
# The concrete odd-order ZM core

We define the semidirect product ZM(1729,27,653) using the
multiplicative wrapper on the additive cyclic group ZMod 1729.
The complement is cyclic of order 27; its generator is sent to the
order-three scalar automorphism x ↦ 653*x.

This file begins the group-level formalisation of the 38,886,939-order
candidate.  It does not yet classify all normal subgroups of the core.
-/

namespace Leinster

abbrev CandidateV := Multiplicative (ZMod 1729)
abbrev CandidateK := Multiplicative (ZMod 27)

/-- The scalar 653 is a unit modulo 1729. -/
noncomputable def candidateZMScalarUnit : (ZMod 1729)ˣ :=
  ZMod.unitOfCoprime 653 (by norm_num [Nat.Coprime])

/-- Multiplication by 653 is an additive automorphism of ZMod 1729. -/
noncomputable def candidateZMScalarAddEquiv : ZMod 1729 ≃+ ZMod 1729 where
  toFun x := (candidateZMScalarUnit : ZMod 1729) * x
  invFun x := ((candidateZMScalarUnit)⁻¹ : (ZMod 1729)ˣ) * x
  left_inv x := by
    simp [mul_assoc]
  right_inv x := by
    simp [mul_assoc]
  map_add' x y := by
    simp [mul_add]

/-- The corresponding multiplicative automorphism of the cyclic group. -/
noncomputable def candidateZMScalarAut : MulAut CandidateV :=
  candidateZMScalarAddEquiv.toMultiplicative

/-- The scalar action has order dividing three. -/
theorem candidateZMScalarAut_cube :
    candidateZMScalarAut ^ 3 = 1 := by
  ext x
  change (candidateZMScalarUnit : ZMod 1729) *
      ((candidateZMScalarUnit : ZMod 1729) *
        ((candidateZMScalarUnit : ZMod 1729) * x.toAdd)) = x.toAdd
  have hscalar : (candidateZMScalarUnit : ZMod 1729) ^ 3 = 1 := by
    change (653 : ZMod 1729) ^ 3 = 1
    have hmod : 653 ^ 3 ≡ 1 [MOD 1729] := by
      norm_num [Nat.ModEq]
    have hcast : (↑(653 ^ 3) : ZMod 1729) = 1 :=
      (ZMod.natCast_eq_natCast_iff (653 ^ 3) 1 1729).2 hmod
    simpa only [Nat.cast_pow] using hcast
  calc
    (candidateZMScalarUnit : ZMod 1729) *
        ((candidateZMScalarUnit : ZMod 1729) *
          ((candidateZMScalarUnit : ZMod 1729) * x.toAdd)) =
        (candidateZMScalarUnit : ZMod 1729) ^ 3 * x.toAdd := by ring
    _ = x.toAdd := by rw [hscalar]; simp

/-- The scalar automorphism is not the identity. -/
theorem candidateZMScalarAut_ne_one :
    candidateZMScalarAut ≠ 1 := by
  intro h
  have h' := congrArg
    (fun f : MulAut CandidateV =>
      (f (Multiplicative.ofAdd (1 : ZMod 1729))).toAdd) h
  have hval :
      (candidateZMScalarAut
        (Multiplicative.ofAdd (1 : ZMod 1729))).toAdd = 653 := by
    simp [candidateZMScalarAut, candidateZMScalarAddEquiv,
      candidateZMScalarUnit]
  rw [hval] at h'
  have hcast : (653 : ZMod 1729) = 1 := by simpa using h'
  have hmod := (ZMod.natCast_eq_natCast_iff 653 1 1729).mp hcast
  norm_num [Nat.ModEq] at hmod

/-- The scalar automorphism has exact order three. -/
theorem candidateZMScalarAut_order :
    orderOf candidateZMScalarAut = 3 := by
  have hdvd : orderOf candidateZMScalarAut ∣ 3 :=
    orderOf_dvd_of_pow_eq_one candidateZMScalarAut_cube
  have hne : orderOf candidateZMScalarAut ≠ 1 := by
    intro h
    exact candidateZMScalarAut_ne_one (orderOf_eq_one_iff.mp h)
  rcases (Nat.dvd_prime (by norm_num : Nat.Prime 3)).1 hdvd with h | h
  · exact (hne h).elim
  · exact h

/-- A chosen generator of the cyclic complement C27. -/
noncomputable def candidateKGenerator : CandidateK :=
  Classical.choose (IsCyclic.exists_generator (α := CandidateK))

/-- The chosen element generates the whole complement. -/
theorem candidateKGenerator_generates :
    ∀ x : CandidateK, x ∈ Subgroup.zpowers candidateKGenerator :=
  Classical.choose_spec (IsCyclic.exists_generator (α := CandidateK))

/-- The chosen complement generator has order 27. -/
theorem candidateKGenerator_order :
    orderOf candidateKGenerator = 27 := by
  rw [orderOf_eq_card_of_forall_mem_zpowers candidateKGenerator_generates]
  norm_num [CandidateK]

/-- The order of the scalar automorphism divides the order of the complement generator. -/
theorem candidateZMScalarAut_order_dvd_generator :
    orderOf candidateZMScalarAut ∣ orderOf candidateKGenerator := by
  rw [candidateKGenerator_order, candidateZMScalarAut_order]
  norm_num

/-- A cyclic group of order 27 maps to the order-three scalar automorphism. -/
noncomputable def candidateZMAction : CandidateK →* MulAut CandidateV :=
  monoidHomOfForallMemZpowers candidateKGenerator_generates
    (g' := candidateZMScalarAut) candidateZMScalarAut_order_dvd_generator

/-- The action sends the chosen complement generator to the scalar automorphism. -/
theorem candidateZMAction_apply_generator :
    candidateZMAction candidateKGenerator = candidateZMScalarAut := by
  exact monoidHomOfForallMemZpowers_apply_gen
    candidateKGenerator_generates candidateZMScalarAut_order_dvd_generator

/-- The concrete semidirect-product core ZM(1729,27,653). -/
abbrev CandidateCore := CandidateV ⋊[candidateZMAction] CandidateK

noncomputable instance : Fintype CandidateCore :=
  Fintype.ofEquiv (CandidateV × CandidateK)
    (SemidirectProduct.equivProd (φ := candidateZMAction)).symm

/-- A vector fixed by the order-three scalar must be zero. -/
theorem candidateZMScalar_fixed_eq_one
    (x : CandidateV)
    (h : candidateZMScalarAut x = x) : x = 1 := by
  have hscalar :
      (candidateZMScalarUnit : ZMod 1729) * x.toAdd = x.toAdd := by
    have h' := congrArg Multiplicative.toAdd h
    simpa [candidateZMScalarAut, candidateZMScalarAddEquiv] using h'
  have hmul :
      ((candidateZMScalarUnit : ZMod 1729) - 1) * x.toAdd = 0 := by
    calc
      ((candidateZMScalarUnit : ZMod 1729) - 1) * x.toAdd =
          (candidateZMScalarUnit : ZMod 1729) * x.toAdd - x.toAdd := by ring
      _ = 0 := by rw [hscalar]; ring
  have hcoef :
      (candidateZMScalarUnit : ZMod 1729) - 1 = 652 := by
    norm_num [candidateZMScalarUnit]
  rw [hcoef] at hmul
  let u : (ZMod 1729)ˣ :=
    ZMod.unitOfCoprime 652 (by norm_num [Nat.Coprime])
  have hu : (u : ZMod 1729) = 652 := by simp [u]
  have hzero : x.toAdd = 0 := by
    calc
      x.toAdd = ((u⁻¹ : (ZMod 1729)ˣ) : ZMod 1729) *
          ((u : (ZMod 1729)ˣ) : ZMod 1729) * x.toAdd := by
            simp [mul_assoc]
      _ = ((u⁻¹ : (ZMod 1729)ˣ) : ZMod 1729) *
          ((652 : ZMod 1729) * x.toAdd) := by rw [hu]; ring
      _ = 0 := by rw [hmul]; simp
  change Multiplicative.ofAdd x.toAdd = Multiplicative.ofAdd 0
  rw [hzero]


/-- The square of the order-three scalar also has no nontrivial fixed point. -/
theorem candidateZMScalar_sq_fixed_eq_one
    (x : CandidateV)
    (h : (candidateZMScalarAut ^ 2) x = x) : x = 1 := by
  have h' : candidateZMScalarAut x = x := by
    calc
      candidateZMScalarAut x =
          candidateZMScalarAut ((candidateZMScalarAut ^ 2) x) := by rw [h]
      _ = (candidateZMScalarAut ^ 3) x := by
        simp [pow_succ, mul_assoc]
      _ = x := by
        rw [candidateZMScalarAut_cube]
        rfl
  exact candidateZMScalar_fixed_eq_one x h'

/-- The whole complement action has no nonidentity global fixed point. -/
theorem candidateZMAction_global_fixed_trivial
    (x : CandidateV)
    (h : ∀ k : CandidateK, candidateZMAction k x = x) :
    x = 1 := by
  apply candidateZMScalar_fixed_eq_one
  simpa [candidateZMAction_apply_generator] using h candidateKGenerator

/-- The image of the complement action is the cyclic subgroup
generated by the order-three scalar automorphism. -/
theorem candidateZMAction_range_eq :
    candidateZMAction.range = Subgroup.zpowers candidateZMScalarAut := by
  apply le_antisymm
  · intro x hx
    rcases MonoidHom.mem_range.mp hx with ⟨k, rfl⟩
    rcases Subgroup.mem_zpowers_iff.mp
      (candidateKGenerator_generates k) with ⟨n, hn⟩
    rw [← hn, map_zpow, candidateZMAction_apply_generator]
    exact Subgroup.mem_zpowers_iff.mpr ⟨n, rfl⟩
  · intro x hx
    rcases Subgroup.mem_zpowers_iff.mp hx with ⟨n, hn⟩
    apply MonoidHom.mem_range.mpr
    refine ⟨candidateKGenerator ^ n, ?_⟩
    rw [map_zpow, candidateZMAction_apply_generator]
    exact hn

/-- The action image has order exactly three. -/
theorem candidateZMAction_range_card :
    Nat.card candidateZMAction.range = 3 := by
  rw [candidateZMAction_range_eq, Nat.card_zpowers,
    candidateZMScalarAut_order]

/-- The kernel of the complement action is the subgroup of order nine. -/
theorem candidateZMAction_kernel_card :
    Nat.card candidateZMAction.ker = 9 := by
  have h := Subgroup.card_ker_mul_card_range candidateZMAction
  rw [candidateZMAction_range_card] at h
  have hK : Nat.card CandidateK = 27 := by
    norm_num [CandidateK]
  rw [hK] at h
  omega

/-- The center of the concrete semidirect-product core has 3-power order. -/
theorem candidateCore_center_card_dvd_nine :
    Nat.card (Subgroup.center CandidateCore) ∣ 9 := by
  have h := semidirect_center_card_dvd_action_kernel
    candidateZMAction candidateZMAction_global_fixed_trivial
  rw [candidateZMAction_kernel_card] at h
  exact h

/-- The chosen scalar moves the additive generator of V. -/
theorem candidateZMScalarAut_moves_one :
    candidateZMScalarAut (Multiplicative.ofAdd (1 : ZMod 1729)) ≠
      Multiplicative.ofAdd (1 : ZMod 1729) := by
  intro h
  have h' := congrArg Multiplicative.toAdd h
  have hcast : (653 : ZMod 1729) = 1 := by
    simpa [candidateZMScalarAut, candidateZMScalarAddEquiv,
      candidateZMScalarUnit] using h'
  have hmod := (ZMod.natCast_eq_natCast_iff 653 1 1729).mp hcast
  norm_num [Nat.ModEq] at hmod

/-- The semidirect-product core is genuinely nonabelian. -/
theorem candidateCore_nonabelian :
    ¬ ∀ x y : CandidateCore, x * y = y * x := by
  intro hcomm
  have hconj :
      SemidirectProduct.inl (φ := candidateZMAction)
          (candidateZMAction candidateKGenerator
            (Multiplicative.ofAdd (1 : ZMod 1729))) =
        SemidirectProduct.inl (φ := candidateZMAction) (Multiplicative.ofAdd (1 : ZMod 1729)) := by
    calc
      SemidirectProduct.inl (φ := candidateZMAction)
          (candidateZMAction candidateKGenerator
            (Multiplicative.ofAdd (1 : ZMod 1729))) =
          SemidirectProduct.inr (φ := candidateZMAction) candidateKGenerator *
            SemidirectProduct.inl (φ := candidateZMAction) (Multiplicative.ofAdd (1 : ZMod 1729)) *
            SemidirectProduct.inr (φ := candidateZMAction) candidateKGenerator⁻¹ :=
        SemidirectProduct.inl_aut (φ := candidateZMAction) candidateKGenerator
          (Multiplicative.ofAdd (1 : ZMod 1729))
      _ = SemidirectProduct.inl (φ := candidateZMAction) (Multiplicative.ofAdd (1 : ZMod 1729)) := by
        calc
          _ = (SemidirectProduct.inl (φ := candidateZMAction) (Multiplicative.ofAdd (1 : ZMod 1729)) *
                SemidirectProduct.inr (φ := candidateZMAction) candidateKGenerator) *
                SemidirectProduct.inr (φ := candidateZMAction) candidateKGenerator⁻¹ := by
                  rw [hcomm (SemidirectProduct.inr (φ := candidateZMAction) candidateKGenerator)
                    (SemidirectProduct.inl (φ := candidateZMAction) (Multiplicative.ofAdd (1 : ZMod 1729)))]
          _ = SemidirectProduct.inl (φ := candidateZMAction) (Multiplicative.ofAdd (1 : ZMod 1729)) := by simp
  have hscalar :
      candidateZMScalarAut (Multiplicative.ofAdd (1 : ZMod 1729)) =
        Multiplicative.ofAdd (1 : ZMod 1729) := by
    apply SemidirectProduct.inl_injective (φ := candidateZMAction)
    simpa [candidateZMAction_apply_generator] using hconj
  exact candidateZMScalarAut_moves_one hscalar

/-- The order of the semidirect-product core. -/
theorem candidateCore_card : Fintype.card CandidateCore = 46683 := by
  calc
    Fintype.card CandidateCore = Fintype.card (CandidateV × CandidateK) :=
      Fintype.card_congr (SemidirectProduct.equivProd (φ := candidateZMAction))
    _ = Fintype.card CandidateV * Fintype.card CandidateK := by
      exact Fintype.card_prod CandidateV CandidateK
    _ = 1729 * 27 := by
      rw [← Nat.card_eq_fintype_card, ← Nat.card_eq_fintype_card]
      norm_num [CandidateV, CandidateK]
    _ = 46683 := by norm_num

/-- The core has odd order. -/
theorem candidateCore_odd : Odd (Fintype.card CandidateCore) := by
  rw [candidateCore_card]
  norm_num


/-- The cyclic correction factor C_833. -/
abbrev CandidateCorrection := Multiplicative (ZMod 833)

/-- The proposed 38,886,939-order odd-order candidate. -/
abbrev CandidateGroup := CandidateCore × CandidateCorrection

noncomputable instance : Fintype CandidateGroup := Fintype.ofFinite CandidateGroup

/-- The full candidate has the claimed order 38,886,939. -/
theorem candidateGroup_card : Fintype.card CandidateGroup = 38886939 := by
  calc
    Fintype.card CandidateGroup =
        Fintype.card CandidateCore * Fintype.card CandidateCorrection :=
      Fintype.card_prod CandidateCore CandidateCorrection
    _ = 46683 * 833 := by
      rw [candidateCore_card, ← Nat.card_eq_fintype_card]
      have hC : Nat.card CandidateCorrection = 833 := by
        calc
          Nat.card CandidateCorrection = Nat.card (ZMod 833) :=
            Nat.card_congr Multiplicative.toAdd
          _ = 833 := Nat.card_zmod 833
      rw [hC]
      norm_num
    _ = 38886939 := by norm_num

/-- The full candidate has odd order. -/
theorem candidateGroup_odd : Odd (Fintype.card CandidateGroup) := by
  rw [candidateGroup_card]
  norm_num

end Leinster
