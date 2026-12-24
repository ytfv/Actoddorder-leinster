import Mathlib
import Leinster.NormalSumProduct
import Leinster.CandidateZMNormalClassification
import Leinster.CyclicNormalSum

namespace Leinster

/-- Normal subgroups of the concrete core are parametrised by the
subgroups of its cyclic index-three subgroup, together with the whole core. -/
noncomputable def candidateCoreNormalSubgroupsEquiv :
    NormalSubgroups CandidateCore ≃ Option (Subgroup CandidateH) where
  toFun N :=
    if h : N.1 = ⊤ then none else some (N.1.subgroupOf CandidateH)
  invFun o :=
    match o with
    | none => ⟨⊤, inferInstance⟩
    | some S =>
        ⟨S.map CandidateH.subtype,
          normal_of_le_normal_cyclic CandidateH candidateH_normal
            (S.map CandidateH.subtype) (by
              intro x hx
              rcases Subgroup.mem_map.mp hx with ⟨s, hs, rfl⟩
              exact s.property)⟩
  left_inv N := by
    by_cases htop : N.1 = ⊤
    · simp [candidateCoreNormalSubgroupsEquiv, htop]
    · have hle : N.1 ≤ CandidateH :=
        (candidateCore_normal_subgroup_le_kernel_or_top N.1 N.2).resolve_right htop
      simp [candidateCoreNormalSubgroupsEquiv, htop]
      apply Subtype.ext
      exact Subgroup.map_subgroupOf_eq_of_le hle
  right_inv o := by
    cases o with
    | none =>
        simp [candidateCoreNormalSubgroupsEquiv]
    | some S =>
        apply Subtype.ext
        apply Subgroup.ext
        intro x
        simp [candidateCoreNormalSubgroupsEquiv, Subgroup.mem_map]

private def candidateCoreNormalSubgroupWeight :
    Option (Subgroup CandidateH) → ℕ
  | none => Nat.card CandidateCore
  | some S => Nat.card S

private theorem candidateCoreNormalSubgroupWeight_eq
    (N : NormalSubgroups CandidateCore) :
    Nat.card N.1 =
      candidateCoreNormalSubgroupWeight
        (candidateCoreNormalSubgroupsEquiv N) := by
  by_cases htop : N.1 = ⊤
  · simp [candidateCoreNormalSubgroupsEquiv, candidateCoreNormalSubgroupWeight, htop]
    exact (Nat.card_congr Subgroup.topEquiv).symm
  · have hle : N.1 ≤ CandidateH :=
      (candidateCore_normal_subgroup_le_kernel_or_top N.1 N.2).resolve_right htop
    simp [candidateCoreNormalSubgroupsEquiv,
      candidateCoreNormalSubgroupWeight, htop]
    exact (Nat.card_congr (Subgroup.subgroupOfEquivOfLe hle).toEquiv).symm

/-- The normal-subgroup order sum of the core is the cyclic-core sum plus
the contribution of the top subgroup. -/
theorem candidateCore_normalSubgroupOrderSum_eq :
    normalSubgroupOrderSum CandidateCore =
      normalSubgroupOrderSum CandidateH + Nat.card CandidateCore := by
  classical
  letI : Fintype (NormalSubgroups CandidateCore) := Fintype.ofFinite _
  letI : Fintype (Option (Subgroup CandidateH)) := Fintype.ofFinite _
  rw [normalSubgroupOrderSum_eq_subtype]
  change (∑ N : NormalSubgroups CandidateCore, Nat.card N.1) = _
  calc
    (∑ N : NormalSubgroups CandidateCore, Nat.card N.1) =
        ∑ N : NormalSubgroups CandidateCore,
          candidateCoreNormalSubgroupWeight
            (candidateCoreNormalSubgroupsEquiv N) := by
              apply Finset.sum_congr rfl
              intro N hN
              exact candidateCoreNormalSubgroupWeight_eq N
    _ = ∑ o : Option (Subgroup CandidateH),
          candidateCoreNormalSubgroupWeight o := by
            exact Fintype.sum_equiv candidateCoreNormalSubgroupsEquiv
              (fun o => candidateCoreNormalSubgroupWeight o)
    _ = Nat.card CandidateCore +
          ∑ S : Subgroup CandidateH, Nat.card S := by
            simp [candidateCoreNormalSubgroupWeight, Fintype.sum_option]
    _ = Nat.card CandidateCore + normalSubgroupOrderSum CandidateH := by
            congr 1
            letI : CommGroup CandidateH :=
              commGroupOfCyclicCenterQuotient (MonoidHom.id CandidateH) (by simp)
            have hnormal : ∀ S : Subgroup CandidateH, S.Normal := by
              intro S
              rw [Subgroup.normalizer_eq_top_iff]
              exact CommGroup.normalizer_eq_top (S : Set CandidateH)
            simp [normalSubgroupOrderSum, normalSubgroupOrderTerm, hnormal]

/-- The concrete semidirect-product core has normal-subgroup sum 75,803. -/
theorem candidateCore_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateCore = 75803 := by
  rw [candidateCore_normalSubgroupOrderSum_eq,
    candidateH_normalSubgroupOrderSum]
  norm_num [candidateCore_card]

end Leinster
