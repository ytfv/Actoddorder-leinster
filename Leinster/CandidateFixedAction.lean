import Mathlib
import Leinster.CandidateZM

namespace Leinster

/-- In the order-three action image, every nonidentity element is a
generator. Consequently its fixed points on V are trivial. -/
theorem candidateZMAction_fixed_eq_one_of_ne_one
    (k : CandidateK)
    (hk : candidateZMAction k ≠ 1)
    (x : CandidateV)
    (hx : candidateZMAction k x = x) :
    x = 1 := by
  let α : MulAut CandidateV := candidateZMAction k
  have hαmem : α ∈ candidateZMAction.range := ⟨k, rfl⟩
  let α' : candidateZMAction.range := ⟨α, hαmem⟩
  have hαne : α' ≠ 1 := by
    intro h
    apply hk
    exact congrArg Subtype.val h
  have hcardRange : Fintype.card candidateZMAction.range = 3 := by
    rw [← Nat.card_eq_fintype_card, candidateZMAction_range_card]
  have hdiv : orderOf α' ∣ 3 := by
    rw [← hcardRange]
    exact orderOf_dvd_card α'
  have horder : orderOf α' = 3 := by
    rcases (Nat.dvd_prime (by norm_num : Nat.Prime 3)).1 hdiv with h | h
    · exact (hαne (orderOf_eq_one_iff.mp h)).elim
    · exact h.symm
  have htopCard : Nat.card (⊤ : Subgroup candidateZMAction.range) = 3 := by
    rw [Nat.card_top, Nat.card_eq_fintype_card, hcardRange]
  have hpowCard :
      Nat.card (Subgroup.zpowers α') =
        Nat.card (⊤ : Subgroup candidateZMAction.range) := by
    rw [Nat.card_zpowers, horder, htopCard]
  have htop : Subgroup.zpowers α' = ⊤ :=
    (Subgroup.card_eq_iff_eq_top).mp hpowCard
  let S : Subgroup (MulAut CandidateV) :=
    { carrier := {f | f x = x}
      one_mem' := by simp
      mul_mem' := by
        intro f g hf hg
        simp [map_mul, hf, hg]
      inv_mem' := by
        intro f hf
        have h := congrArg f⁻¹ hf
        simpa using h.symm }
  have hαS : α ∈ S := hx
  have hscalarMem : candidateZMScalarAut ∈ candidateZMAction.range := by
    rw [candidateZMAction_range_eq]
    exact Subgroup.mem_zpowers_self _
  let scalar' : candidateZMAction.range :=
    ⟨candidateZMScalarAut, hscalarMem⟩
  have hscalarZ : scalar' ∈ Subgroup.zpowers α' := by
    rw [htop]
    exact Subgroup.mem_top
  rcases Subgroup.mem_zpowers_iff.mp hscalarZ with ⟨n, hn⟩
  have hscalarPow : α ^ n = candidateZMScalarAut :=
    congrArg Subtype.val hn
  have hscalarS : candidateZMScalarAut ∈ S := by
    rw [← hscalarPow]
    exact (Subgroup.zpowers_le.mpr hαS)
      (Subgroup.mem_zpowers_iff.mpr ⟨n, rfl⟩)
  have hrangeS : candidateZMAction.range ≤ S := by
    rw [candidateZMAction_range_eq]
    exact Subgroup.zpowers_le.mpr hscalarS
  apply candidateZMAction_global_fixed_trivial
  intro l
  exact hrangeS ⟨l, rfl⟩

end Leinster
