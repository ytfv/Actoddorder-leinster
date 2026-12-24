import Mathlib
import Leinster.ZMArithmetic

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
  change Multiplicative.ofAdd
    (candidateZMScalarAddEquiv
      (candidateZMScalarAddEquiv
        (candidateZMScalarAddEquiv x.toAdd))) =
    Multiplicative.ofAdd x.toAdd
  congr 1
  have hscalar : (653 : ZMod 1729) ^ 3 = 1 := by norm_num
  simp [candidateZMScalarAddEquiv, candidateZMScalarUnit,
    mul_assoc, hscalar]

/-- A cyclic group of order 27 maps to the order-three scalar automorphism. -/
noncomputable def candidateZMAction : CandidateK →* MulAut CandidateV := by
  classical
  obtain ⟨g, hg⟩ := IsCyclic.exists_generator CandidateK
  have hcard : orderOf g = 27 := by
    rw [orderOf_eq_card_of_forall_mem_zpowers hg]
    norm_num [CandidateK]
  have hdiv3 : orderOf candidateZMScalarAut ∣ 3 :=
    orderOf_dvd_of_pow_eq_one candidateZMScalarAut_cube
  have hdiv27 : orderOf candidateZMScalarAut ∣ orderOf g := by
    rw [hcard]
    exact hdiv3.trans (by norm_num)
  exact MonoidHom.monoidHomOfForallMemZpowers hg
    (g' := candidateZMScalarAut) hdiv27

/-- The concrete semidirect-product core ZM(1729,27,653). -/
abbrev CandidateCore := CandidateV ⋊[candidateZMAction] CandidateK

/-- The order of the semidirect-product core. -/
theorem candidateCore_card : Fintype.card CandidateCore = 46683 := by
  simp [CandidateCore, CandidateV, CandidateK, Fintype.card_prod]
  norm_num

/-- The core has odd order. -/
theorem candidateCore_odd : Odd (Fintype.card CandidateCore) := by
  rw [candidateCore_card]
  norm_num


/-- The cyclic correction factor C_833. -/
abbrev CandidateCorrection := Multiplicative (ZMod 833)

/-- The proposed 38,886,939-order odd-order candidate. -/
abbrev CandidateGroup := CandidateCore × CandidateCorrection

/-- The full candidate has the claimed order 38,886,939. -/
theorem candidateGroup_card : Fintype.card CandidateGroup = 38886939 := by
  simp [CandidateGroup, CandidateCorrection, candidateCore_card]
  norm_num

/-- The full candidate has odd order. -/
theorem candidateGroup_odd : Odd (Fintype.card CandidateGroup) := by
  rw [candidateGroup_card]
  norm_num

end Leinster
