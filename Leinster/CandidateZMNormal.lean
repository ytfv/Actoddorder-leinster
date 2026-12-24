import Leinster.CandidateZMStructure
import Leinster.CandidateZMQuotientCenter

namespace Leinster

/-- The kernel of the complement projection is exactly the normal
cyclic module subgroup. -/
theorem candidateCore_rightHom_ker_eq_V :
    SemidirectProduct.rightHom.ker =
      (SemidirectProduct.inl : CandidateV →* CandidateCore).range := by
  ext x
  constructor
  · intro hx
    have hx' : x.right = 1 := by simpa using hx
    refine ⟨x.left, ?_⟩
    apply SemidirectProduct.ext
    · simp
    · simpa using hx'
  · rintro ⟨v, rfl⟩
    simp

/-- Any normal subgroup not contained in the action-kernel core is the
whole candidate ZM group. -/
theorem candidateCore_normal_eq_top_of_not_le_H
    (N : Subgroup CandidateCore) (hN : N.Normal)
    (hnot : ¬ N ≤ CandidateH) : N = ⊤ := by
  classical
  obtain ⟨x, hxN, hxH⟩ := not_le.mp hnot
  have hk : x.right ∉ candidateZMAction.ker := by
    simpa [CandidateH] using hxH
  have hsurj :=
    candidateZMActionCommutatorHom_surjective x.right hk
  have hV :
      (SemidirectProduct.inl : CandidateV →* CandidateCore).range ≤ N := by
    rintro y ⟨v, rfl⟩
    obtain ⟨w, hw⟩ := hsurj v
    have hconj :
        SemidirectProduct.inl w * x⁻¹ *
          (SemidirectProduct.inl w)⁻¹ ∈ N :=
      hN.conj_mem x⁻¹ (N.inv_mem hxN) (SemidirectProduct.inl w)
    have hcomm :
        x * SemidirectProduct.inl w * x⁻¹ *
          (SemidirectProduct.inl w)⁻¹ ∈ N :=
      N.mul_mem hxN hconj
    rw [candidateCore_commutator_with_inl] at hcomm
    have hw' : candidateZMAction x.right w * w⁻¹ = v := by
      simpa [candidateZMActionCommutatorHom] using hw
    rw [hw'] at hcomm
    exact hcomm
  let D : Subgroup CandidateK := Subgroup.map SemidirectProduct.rightHom N
  have hDnot : ¬ D ≤ candidateZMAction.ker := by
    intro hD
    apply hnot
    intro z hz
    change z.right ∈ candidateZMAction.ker
    apply hD
    exact ⟨z, hz, rfl⟩
  have hLindex : candidateZMAction.ker.index = 3 := by
    have hmul := Subgroup.index_mul_card candidateZMAction.ker
    rw [candidateZMAction_kernel_card] at hmul
    have hKcard : Nat.card CandidateK = 27 := by
      norm_num [CandidateK]
    rw [hKcard] at hmul
    omega
  have hDindexDiv : D.index ∣ 27 := by
    have h := Subgroup.index_dvd_card D
    simpa [CandidateK] using h
  have hDtop : D = ⊤ := by
    by_contra hDtop
    have hDindexNe : D.index ≠ 1 := by
      intro hidx
      have hmul := Subgroup.index_mul_card D
      rw [hidx] at hmul
      have hcard : Nat.card D = Nat.card CandidateK := by
        simpa using hmul
      exact hDtop (Subgroup.eq_top_of_card_eq hcard)
    have h3dvd : 3 ∣ D.index := by
      obtain ⟨k, hk, hpow⟩ :=
        (Nat.dvd_prime_pow (by norm_num : Nat.Prime 3)).mp (by
          simpa [CandidateK] using hDindexDiv)
      have hkpos : 0 < k := by
        by_contra h
        have hk0 : k = 0 := by omega
        subst k
        simp at hpow
        exact hDindexNe hpow
      rw [hpow]
      exact dvd_pow_self 3 (Nat.ne_of_gt hkpos)
    have hDle : D ≤ candidateZMAction.ker := by
      rw [IsCyclic.subgroup_le_iff_index_dvd]
      rw [hLindex]
      exact h3dvd
    exact (hDnot hDle).elim
  apply Subgroup.eq_top_iff'.2
  intro z
  have hzD : SemidirectProduct.rightHom z ∈ D := by
    rw [hDtop]
    exact Subgroup.mem_top _
  rcases (Subgroup.mem_map).1 hzD with ⟨n, hnN, hmap⟩
  have hker : SemidirectProduct.rightHom (n⁻¹ * z) = 1 := by
    simp [hmap]
  have hVmem :
      n⁻¹ * z ∈ (SemidirectProduct.inl : CandidateV →* CandidateCore).range := by
    rw [← candidateCore_rightHom_ker_eq_V]
    exact hker
  have hzN : n * (n⁻¹ * z) ∈ N := N.mul_mem hnN (hV hVmem)
  simpa using hzN

/-- The normal subgroups of the candidate core are precisely the
subgroups of CandidateH together with the whole group. -/
theorem candidateCore_normal_subgroup_classification
    (N : Subgroup CandidateCore) (hN : N.Normal) :
    N ≤ CandidateH ∨ N = ⊤ := by
  by_cases h : N ≤ CandidateH
  · exact Or.inl h
  · exact Or.inr (candidateCore_normal_eq_top_of_not_le_H N hN h)

end Leinster
