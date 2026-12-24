import Mathlib
import Leinster.CandidateZMStructure

namespace Leinster

/-- Conjugating a core element by an element of the normal cyclic kernel
produces the corresponding action commutator. -/
theorem candidateCore_inl_commutator (w : CandidateV) (x : CandidateCore) :
    SemidirectProduct.inl w * x * (SemidirectProduct.inl w)⁻¹ * x⁻¹ =
      SemidirectProduct.inl
        (w * candidateZMAction x.right (w⁻¹)) := by
  apply SemidirectProduct.ext
  · simp [SemidirectProduct.mul_left, SemidirectProduct.mul_right,
      SemidirectProduct.inv_left, SemidirectProduct.inv_right,
      mul_assoc, mul_comm, mul_left_comm]
  · simp [SemidirectProduct.mul_right, SemidirectProduct.inv_right]

/--
Every normal subgroup of the concrete ZM core is either contained in the
cyclic action-kernel preimage H or is the whole core. The proof uses the
surjective action-commutator map to force the full V-kernel into N, then
uses the fact that any complement element outside C9 generates C27.
-/
theorem candidateCore_normal_le_H_or_eq_top
    (N : Subgroup CandidateCore) (hN : N.Normal) :
    N ≤ CandidateH ∨ N = ⊤ := by
  let D : Subgroup CandidateK :=
    Subgroup.map SemidirectProduct.rightHom N
  by_cases hD : D ≤ CandidateL
  · left
    intro x hx
    change x.right ∈ CandidateL
    exact hD ((Subgroup.mem_map).2 ⟨x, hx, rfl⟩)
  · right
    obtain ⟨k, hkD, hkL⟩ := not_le.mp hD
    have hgen : Subgroup.zpowers k = ⊤ :=
      candidateK_zpowers_eq_top_of_not_mem_kernel k hkL
    have hpowD : Subgroup.zpowers k ≤ D := by
      intro z hz
      rcases Subgroup.mem_zpowers_iff.mp hz with ⟨m, rfl⟩
      exact D.zpow_mem hkD m
    have hV : ∀ v : CandidateV, SemidirectProduct.inl v ∈ N := by
      intro v
      obtain ⟨x, hxN, hxright⟩ := (Subgroup.mem_map).1 hkD
      have hxright' : x.right = k := by simpa using hxright
      obtain ⟨w, hw⟩ :=
        candidateZMActionCommutatorHom_surjective k hkL (v⁻¹)
      have hconj : SemidirectProduct.inl w * x *
          (SemidirectProduct.inl w)⁻¹ ∈ N :=
        hN.conj_mem x hxN (SemidirectProduct.inl w)
      have hcomm : SemidirectProduct.inl w * x *
          (SemidirectProduct.inl w)⁻¹ * x⁻¹ ∈ N :=
        N.mul_mem hconj (N.inv_mem hxN)
      rw [candidateCore_inl_commutator] at hcomm
      have hval : w * candidateZMAction k (w⁻¹) = v := by
        calc
          w * candidateZMAction k (w⁻¹) =
              (candidateZMAction k w * w⁻¹)⁻¹ := by
                simp [map_inv, mul_assoc, mul_comm, mul_left_comm]
          _ = (v⁻¹)⁻¹ := by
                simpa [candidateZMActionCommutatorHom] using hw
          _ = v := by simp
      simpa [hxright', hval] using hcomm
    apply top_unique
    intro x
    have hxD : x.right ∈ D := hpowD (by rw [hgen]; exact Subgroup.mem_top)
    obtain ⟨y, hyN, hyright⟩ := (Subgroup.mem_map).1 hxD
    have hyright' : y.right = x.right := by simpa using hyright
    have hleft : SemidirectProduct.inl y.left ∈ N := hV y.left
    have hright : SemidirectProduct.inr x.right ∈ N := by
      have h := N.mul_mem (N.inv_mem hleft) hyN
      rw [SemidirectProduct.inl_left_mul_inr_right y] at h
      simpa [hyright'] using h
    have hprod := N.mul_mem (hV x.left) hright
    rw [SemidirectProduct.inl_left_mul_inr_right x]
    exact hprod

end Leinster
