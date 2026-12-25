import Leinster.CandidateZMStructure
import Leinster.CandidateZMQuotientCenter

/-!
# Normal subgroups of the candidate ZM core

The action-kernel preimage CandidateH is cyclic of index three. A
normal subgroup not contained in it contains the whole cyclic kernel
C1729, because every nontrivial complement action has a surjective
commutator map on that kernel. Its image in C27 then contains a
generator, so the subgroup is the whole core.
-/

namespace Leinster

/-- The reverse commutator is the inverse of the forward commutator. -/
theorem candidateCore_inl_reverse_commutator
    (x : CandidateCore) (v : CandidateV) :
    SemidirectProduct.inl v * x * (SemidirectProduct.inl v)⁻¹ * x⁻¹ =
      SemidirectProduct.inl
        ((candidateZMAction x.right v * v⁻¹)⁻¹) := by
  calc
    SemidirectProduct.inl v * x * (SemidirectProduct.inl v)⁻¹ * x⁻¹ =
        (x * SemidirectProduct.inl v * x⁻¹ *
          (SemidirectProduct.inl v)⁻¹)⁻¹ := by group
    _ = (SemidirectProduct.inl
        (candidateZMAction x.right v * v⁻¹))⁻¹ := by
      rw [candidateCore_commutator_with_inl]
    _ = SemidirectProduct.inl
        ((candidateZMAction x.right v * v⁻¹)⁻¹) := by simp

/--
Every normal subgroup of the candidate core is either contained in
the cyclic index-three subgroup CandidateH, or is the whole core.
-/
theorem candidateCore_normal_le_H_or_top
    (N : Subgroup CandidateCore) (hN : N.Normal) :
    N ≤ CandidateH ∨ N = ⊤ := by
  classical
  by_cases hNH : N ≤ CandidateH
  · exact Or.inl hNH
  · right
    change ¬ ∀ x : CandidateCore, x ∈ N → x ∈ CandidateH at hNH
    push_neg at hNH
    obtain ⟨x, hxN, hxH⟩ := hNH
    have hk : x.right ∉ candidateZMAction.ker := by
      simpa [CandidateH] using hxH
    have hbase :
        (SemidirectProduct.inl : CandidateV →* CandidateCore).range ≤ N := by
      intro z hz
      obtain ⟨v, rfl⟩ := (MonoidHom.mem_range).1 hz
      obtain ⟨w, hw⟩ :=
        candidateZMActionCommutatorHom_surjective x.right hk (v⁻¹)
      have hconj :
          SemidirectProduct.inl w * x *
            (SemidirectProduct.inl w)⁻¹ ∈ N :=
        hN.conj_mem x hxN (SemidirectProduct.inl w)
      have hcomm :
          SemidirectProduct.inl w * x *
            (SemidirectProduct.inl w)⁻¹ * x⁻¹ ∈ N :=
        N.mul_mem hconj (N.inv_mem hxN)
      rw [candidateCore_inl_reverse_commutator] at hcomm
      have hw' : candidateZMAction x.right w * w⁻¹ = v⁻¹ := by
        simpa [candidateZMActionCommutatorHom] using hw
      rw [hw'] at hcomm
      simpa using hcomm
    have hxR :
        x.right ∈ Subgroup.map SemidirectProduct.rightHom N :=
      Subgroup.mem_map.mpr ⟨x, hxN, rfl⟩
    have hZle :
        Subgroup.zpowers x.right ≤
          Subgroup.map SemidirectProduct.rightHom N :=
      Subgroup.zpowers_le.2 hxR
    have hzpow :
        Subgroup.zpowers x.right = ⊤ :=
      candidateK_zpowers_eq_top_of_not_mem_kernel x.right (by
        simpa [CandidateL] using hk)
    have hR :
        Subgroup.map SemidirectProduct.rightHom N = ⊤ := by
      apply le_antisymm le_top
      rw [← hzpow]
      exact hZle
    apply le_antisymm le_top
    intro y hy
    have hyR :
        SemidirectProduct.rightHom y ∈
          Subgroup.map SemidirectProduct.rightHom N := by
      rw [hR]
      exact Subgroup.mem_top _
    obtain ⟨n, hn, hny⟩ := (Subgroup.mem_map).1 hyR
    have hker :
        y * n⁻¹ ∈ (SemidirectProduct.rightHom).ker := by
      rw [MonoidHom.mem_ker]
      change SemidirectProduct.rightHom (y * n⁻¹) = 1
      rw [map_mul, map_inv, hny]
      simp
    have hrange :
        y * n⁻¹ ∈
          (SemidirectProduct.inl : CandidateV →* CandidateCore).range := by
      rw [SemidirectProduct.range_inl_eq_ker_rightHom]
      exact hker
    have hmul := N.mul_mem (hbase hrange) hn
    simpa using hmul

end Leinster
