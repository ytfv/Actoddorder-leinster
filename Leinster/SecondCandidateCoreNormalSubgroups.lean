import Leinster.SecondCandidateZMStructure
import Leinster.SecondCandidateZMQuotientCenter

/-!
# Normal subgroups of the candidate ZM core

The action-kernel preimage SecondCandidateH is cyclic of index three. A
normal subgroup not contained in it contains the whole cyclic kernel
C87451, because every nontrivial complement action has a surjective
commutator map on that kernel. Its image in C27 then contains a
generator, so the subgroup is the whole core.
-/

namespace Leinster

/-- The reverse commutator is the inverse of the forward commutator. -/
theorem secondCandidateCore_inl_reverse_commutator
    (x : SecondCandidateCore) (v : SecondCandidateV) :
    SemidirectProduct.inl v * x * (SemidirectProduct.inl v)⁻¹ * x⁻¹ =
      SemidirectProduct.inl
        ((secondCandidateZMAction x.right v * v⁻¹)⁻¹) := by
  calc
    SemidirectProduct.inl v * x * (SemidirectProduct.inl v)⁻¹ * x⁻¹ =
        (x * SemidirectProduct.inl v * x⁻¹ *
          (SemidirectProduct.inl v)⁻¹)⁻¹ := by group
    _ = (SemidirectProduct.inl
        (secondCandidateZMAction x.right v * v⁻¹))⁻¹ := by
      rw [secondCandidateCore_commutator_with_inl]
    _ = SemidirectProduct.inl
        ((secondCandidateZMAction x.right v * v⁻¹)⁻¹) := by simp

/--
Every normal subgroup of the candidate core is either contained in
the cyclic index-three subgroup SecondCandidateH, or is the whole core.
-/
theorem secondCandidateCore_normal_le_H_or_top
    (N : Subgroup SecondCandidateCore) (hN : N.Normal) :
    N ≤ SecondCandidateH ∨ N = ⊤ := by
  classical
  by_cases hNH : N ≤ SecondCandidateH
  · exact Or.inl hNH
  · right
    change ¬ ∀ x : SecondCandidateCore, x ∈ N → x ∈ SecondCandidateH at hNH
    push_neg at hNH
    obtain ⟨x, hxN, hxH⟩ := hNH
    have hk : x.right ∉ secondCandidateZMAction.ker := by
      simpa [SecondCandidateH] using hxH
    have hbase :
        (SemidirectProduct.inl : SecondCandidateV →* SecondCandidateCore).range ≤ N := by
      intro z hz
      obtain ⟨v, rfl⟩ := (MonoidHom.mem_range).1 hz
      obtain ⟨w, hw⟩ :=
        secondCandidateZMActionCommutatorHom_surjective x.right hk (v⁻¹)
      have hconj :
          SemidirectProduct.inl w * x *
            (SemidirectProduct.inl w)⁻¹ ∈ N :=
        hN.conj_mem x hxN (SemidirectProduct.inl w)
      have hcomm :
          SemidirectProduct.inl w * x *
            (SemidirectProduct.inl w)⁻¹ * x⁻¹ ∈ N :=
        N.mul_mem hconj (N.inv_mem hxN)
      rw [secondCandidateCore_inl_reverse_commutator] at hcomm
      have hw' : secondCandidateZMAction x.right w * w⁻¹ = v⁻¹ := by
        simpa [secondCandidateZMActionCommutatorHom] using hw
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
      secondCandidateK_zpowers_eq_top_of_not_mem_kernel x.right (by
        simpa [SecondCandidateL] using hk)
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
          (SemidirectProduct.inl : SecondCandidateV →* SecondCandidateCore).range := by
      rw [SemidirectProduct.range_inl_eq_ker_rightHom]
      exact hker
    have hmul := N.mul_mem (hbase hrange) hn
    simpa using hmul

end Leinster
