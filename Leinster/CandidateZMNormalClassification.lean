import Mathlib
import Leinster.CandidateZMStructure
import Leinster.SemidirectCenter

namespace Leinster

/-- Conjugation by a semidirect-product element acts on the abelian kernel
through its complement coordinate. -/
theorem candidateCore_inl_commutator (x : CandidateCore) (w : CandidateV) :
    x * SemidirectProduct.inl w * x⁻¹ *
        (SemidirectProduct.inl w)⁻¹ =
      SemidirectProduct.inl
        (candidateZMAction x.right w * w⁻¹) := by
  rw [SemidirectProduct.inl_left_mul_inr_right x]
  have hVcomm :
      SemidirectProduct.inl x.left⁻¹ * SemidirectProduct.inl w⁻¹ =
        SemidirectProduct.inl w⁻¹ * SemidirectProduct.inl x.left⁻¹ := by
    simp [← map_mul, mul_comm]
  calc
    (SemidirectProduct.inl x.left * SemidirectProduct.inr x.right) *
        SemidirectProduct.inl w *
        (SemidirectProduct.inl x.left * SemidirectProduct.inr x.right)⁻¹ *
        (SemidirectProduct.inl w)⁻¹ =
      SemidirectProduct.inl x.left *
        (SemidirectProduct.inr x.right * SemidirectProduct.inl w *
          (SemidirectProduct.inr x.right)⁻¹ *
          (SemidirectProduct.inl w)⁻¹) *
        (SemidirectProduct.inl x.left)⁻¹ := by
          simp [mul_assoc, mul_inv_rev, hVcomm]
    _ = SemidirectProduct.inl x.left *
        SemidirectProduct.inl
          (candidateZMAction x.right w * w⁻¹) *
        (SemidirectProduct.inl x.left)⁻¹ := by
          rw [semidirect_inr_inl_commutator]
    _ = SemidirectProduct.inl
        (candidateZMAction x.right w * w⁻¹) := by
          simp [mul_assoc, mul_comm, mul_left_comm]

/--
A normal subgroup of the candidate core is either contained in the
cyclic action-kernel preimage C1729 × C9, or is the whole core.
-/
theorem candidateCore_normal_subgroup_le_kernel_or_top
    (N : Subgroup CandidateCore) (hN : N.Normal) :
    N ≤ CandidateH ∨ N = ⊤ := by
  classical
  by_cases hNH : N ≤ CandidateH
  · exact Or.inl hNH
  · right
    have hex : ∃ x : CandidateCore, x ∈ N ∧ x ∉ CandidateH := by
      by_contra h
      push_neg at h
      exact hNH h
    obtain ⟨x, hx, hxH⟩ := hex
    have hk : x.right ∉ CandidateL := by
      intro hker
      exact hxH hker
    have hsurj :=
      candidateZMActionCommutatorHom_surjective x.right hk
    have hV : ∀ v : CandidateV, SemidirectProduct.inl v ∈ N := by
      intro v
      obtain ⟨w, hw⟩ := hsurj v
      have hconj :
          SemidirectProduct.inl w * x *
              (SemidirectProduct.inl w)⁻¹ ∈ N :=
        hN.conj_mem x hx (SemidirectProduct.inl w)
      have hcomm :
          SemidirectProduct.inl w * x *
              (SemidirectProduct.inl w)⁻¹ * x⁻¹ ∈ N :=
        N.mul_mem hconj (N.inv_mem hx)
      have hcomm' :
          x * SemidirectProduct.inl w * x⁻¹ *
              (SemidirectProduct.inl w)⁻¹ ∈ N := by
        have h := N.inv_mem hcomm
        simpa [mul_inv_rev, mul_assoc] using h
      rw [candidateCore_inl_commutator] at hcomm'
      have hw' :
          candidateZMAction x.right w * w⁻¹ = v := by
        simpa [candidateZMActionCommutatorHom] using hw
      simpa [hw'] using hcomm'
    have hgen : SemidirectProduct.inr x.right ∈ N := by
      have hleft := hV x.left
      have hmul :
          (SemidirectProduct.inl x.left)⁻¹ * x ∈ N :=
        N.mul_mem (N.inv_mem hleft) hx
      rw [SemidirectProduct.inl_left_mul_inr_right x] at hmul
      simpa using hmul
    have hdiv : orderOf x.right ∣ 3 ^ 3 := by
      have h := orderOf_dvd_natCard x.right
      simpa [CandidateK] using h
    obtain ⟨e, he, hpow⟩ :=
      (Nat.dvd_prime_pow (by norm_num : Nat.Prime 3)).1 hdiv
    have heq : e = 3 := by
      by_contra hne
      have hele : e ≤ 2 := by omega
      have hdiv9 : orderOf x.right ∣ 3 ^ 2 := by
        rw [hpow]
        exact Nat.pow_dvd_pow 3 heле
      have hle : Subgroup.zpowers x.right ≤ CandidateL := by
        apply (IsCyclic.subgroup_le_iff_card_dvd).2
        simpa [Nat.card_zpowers, candidateZMAction_kernel_card] using hdiv9
      exact hk (hle (Subgroup.mem_zpowers_iff.mpr ⟨1, by simp⟩))
    have horder : orderOf x.right = 27 := by
      rw [hpow, heq]
      norm_num
    have htop : Subgroup.zpowers x.right = ⊤ := by
      apply (IsCyclic.subgroup_eq_iff_card_eq).2
      simp [Nat.card_zpowers, horder, CandidateK]
    have hinr : ∀ k : CandidateK, SemidirectProduct.inr k ∈ N := by
      intro k
      have hkz : k ∈ Subgroup.zpowers x.right := by
        rw [htop]
        exact Subgroup.mem_top
      obtain ⟨n, hn⟩ := (Subgroup.mem_zpowers_iff).1 hkz
      have hpowN : (SemidirectProduct.inr x.right) ^ n ∈ N :=
        N.zpow_mem hgen n
      simpa [hn] using hpowN
    apply top_unique
    intro y hy
    rw [SemidirectProduct.inl_left_mul_inr_right y]
    exact N.mul_mem (hV y.left) (hinr y.right)

end Leinster
