import Leinster.CandidateZMQuotientCenter
import Leinster.CyclicNormalSum

/-!
# Normal-subgroup classification for the 38,886,939-order candidate core

The cyclic subgroup CandidateH is normal and has index three in the
complement. Any normal subgroup not contained in CandidateH contains the
entire additive kernel, because a complement element outside the action
kernel has a surjective commutator map on that kernel.
-/

namespace Leinster

/-- Every normal subgroup of the candidate core is contained in CandidateH
or is the whole core. -/
theorem candidateCore_normal_subgroup_le_H_or_eq_top
    (N : Subgroup CandidateCore) (hN : N.Normal) :
    N ≤ CandidateH ∨ N = ⊤ := by
  by_cases hle : N ≤ CandidateH
  · exact Or.inl hle
  · right
    obtain ⟨x, hxN, hxH⟩ := not_le.mp hle
    have hxK : x.right ∉ CandidateL := by
      simpa [CandidateH] using hxH

    have hxmap : x.right ∈ N.map SemidirectProduct.rightHom := by
      exact Subgroup.mem_map.mpr ⟨x, hxN, rfl⟩
    have hzp : Subgroup.zpowers x.right ≤
        N.map SemidirectProduct.rightHom :=
      Subgroup.zpowers_le.2 hxmap
    have hmap : N.map SemidirectProduct.rightHom = ⊤ := by
      apply le_antisymm
      · exact le_top
      · rw [← candidateK_zpowers_eq_top_of_not_mem_kernel x.right hxK]
        exact hzp

    have hV : ∀ v : CandidateV, SemidirectProduct.inl v ∈ N := by
      intro v
      obtain ⟨w, hw⟩ :=
        candidateZMActionCommutatorHom_surjective x.right hxK v
      have hconj :
          SemidirectProduct.inl w * x⁻¹ *
            (SemidirectProduct.inl w)⁻¹ ∈ N :=
        hN.conj_mem x⁻¹ (inv_mem hxN) (SemidirectProduct.inl w)
      have hcomm :
          x * SemidirectProduct.inl w * x⁻¹ *
            (SemidirectProduct.inl w)⁻¹ ∈ N := by
        calc
          x * SemidirectProduct.inl w * x⁻¹ *
              (SemidirectProduct.inl w)⁻¹ =
            x * (SemidirectProduct.inl w * x⁻¹ *
              (SemidirectProduct.inl w)⁻¹) := by group
          _ ∈ N := N.mul_mem hxN hconj
      have hcomm' :
          SemidirectProduct.inl
            (candidateZMAction x.right w * w⁻¹) ∈ N := by
        rw [← candidateCore_commutator_with_inl x w]
        exact hcomm
      have hw' : candidateZMAction x.right w * w⁻¹ = v := by
        simpa [candidateZMActionCommutatorHom] using hw
      rw [hw'] at hcomm'
      exact hcomm'

    have hker : (SemidirectProduct.rightHom).ker ≤ N := by
      rw [← SemidirectProduct.range_inl_eq_ker_rightHom]
      rintro z ⟨v, rfl⟩
      exact hV v

    apply le_antisymm
    · exact le_top
    · intro y _
      have hy : y.right ∈ N.map SemidirectProduct.rightHom := by
        rw [hmap]
        simp
      rcases (Subgroup.mem_map).mp hy with ⟨z, hzN, hzR⟩
      have hdiff : y * z⁻¹ ∈ (SemidirectProduct.rightHom).ker := by
        change SemidirectProduct.rightHom (y * z⁻¹) = 1
        simp [hzR]
      have hdiffN : y * z⁻¹ ∈ N := hker hdiff
      have hyN : (y * z⁻¹) * z ∈ N := N.mul_mem hdiffN hzN
      simpa [mul_assoc] using hyN

end Leinster
