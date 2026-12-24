import Mathlib
import Leinster.CandidateZMStructure

/-!
# Normal subgroups outside the cyclic index-three subgroup

An element outside the action-kernel preimage acts fixed-point-freely
on the cyclic kernel. Its commutator map is therefore surjective.
Normality then forces a normal subgroup containing such an element
to contain the entire kernel C_1729.
-/

namespace Leinster

/-- Conjugation by a semidirect-product element acts on the kernel
through its complement coordinate. -/
theorem candidateCore_conjugate_inl (x : CandidateCore) (v : CandidateV) :
    x * SemidirectProduct.inl v * x⁻¹ =
      SemidirectProduct.inl (candidateZMAction x.right v) := by
  rw [SemidirectProduct.inl_left_mul_inr_right x]
  simp [SemidirectProduct.inl_aut, mul_assoc]

/-- The commutator with a kernel element is the action-difference
element in the kernel. -/
theorem candidateCore_commutator (x : CandidateCore) (v : CandidateV) :
    x * SemidirectProduct.inl v * x⁻¹ *
        (SemidirectProduct.inl v)⁻¹ =
      SemidirectProduct.inl
        (candidateZMAction x.right v * v⁻¹) := by
  rw [candidateCore_conjugate_inl]
  simp

/-- If a normal subgroup contains an element outside CandidateH,
then it contains the entire cyclic kernel CandidateV. -/
theorem candidateV_le_of_normal_not_le_H
    (N : Subgroup CandidateCore) (hN : N.Normal)
    (hnot : ¬ N ≤ CandidateH) :
    ∀ v : CandidateV, SemidirectProduct.inl v ∈ N := by
  obtain ⟨x, hxN, hxH⟩ := not_le.mp hnot
  have hxker : x.right ∉ candidateZMAction.ker := by
    intro hx
    exact hxH hx
  have hsurj := candidateZMActionCommutatorHom_surjective x.right hxker
  intro v
  obtain ⟨w, hw⟩ := hsurj v⁻¹
  change candidateZMAction x.right w * w⁻¹ = v⁻¹ at hw
  have hconj : SemidirectProduct.inl w * x *
      (SemidirectProduct.inl w)⁻¹ ∈ N :=
    hN.conj_mem x hxN (SemidirectProduct.inl w)
  have hmul : SemidirectProduct.inl w * x *
      (SemidirectProduct.inl w)⁻¹ * x⁻¹ ∈ N :=
    N.mul_mem hconj (N.inv_mem hxN)
  have htarget :
      SemidirectProduct.inl w * x *
        (SemidirectProduct.inl w)⁻¹ * x⁻¹ =
      SemidirectProduct.inl v := by
    calc
      SemidirectProduct.inl w * x *
          (SemidirectProduct.inl w)⁻¹ * x⁻¹ =
        (x * SemidirectProduct.inl w * x⁻¹ *
          (SemidirectProduct.inl w)⁻¹)⁻¹ := by group
      _ = (SemidirectProduct.inl
          (candidateZMAction x.right w * w⁻¹))⁻¹ := by
            rw [candidateCore_commutator]
      _ = SemidirectProduct.inl
          ((candidateZMAction x.right w * w⁻¹)⁻¹) := by simp
      _ = SemidirectProduct.inl v := by rw [hw]; simp
  rw [htarget] at hmul
  exact hmul

end Leinster
