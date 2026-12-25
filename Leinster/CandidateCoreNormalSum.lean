import Mathlib
import Leinster.CandidateCoreNormalSubgroups
import Leinster.CyclicNormalSum
import Leinster.NormalSumProduct

set_option maxRecDepth 1000000
set_option maxHeartbeats 2000000

namespace Leinster

noncomputable section

/-- The subgroup of the core induced by a subgroup of CandidateH. -/
noncomputable def candidateHSubgroupMap (K : Subgroup CandidateH) : Subgroup CandidateCore :=
  K.map CandidateH.subtype

/-- Every subgroup of CandidateH maps into CandidateH. -/
theorem candidateHSubgroupMap_le (K : Subgroup CandidateH) :
    candidateHSubgroupMap K ≤ CandidateH := by
  intro x hx
  rcases (Subgroup.mem_map).1 hx with ⟨y, hy, rfl⟩
  exact y.property

/-- CandidateH is a proper subgroup of the core. -/
theorem candidateH_ne_top : CandidateH ≠ ⊤ := by
  intro h
  have hcard : Nat.card CandidateH = Nat.card CandidateCore := by
    rw [h]
    simp
  have hH : Nat.card CandidateH = 15561 := candidateH_card
  have hG : Nat.card CandidateCore = 46683 := by
    rw [Nat.card_eq_fintype_card, candidateCore_card]
  omega

/-- The image of a subgroup of CandidateH is normal in the core. -/
theorem candidateHSubgroupMap_normal (K : Subgroup CandidateH) :
    (candidateHSubgroupMap K).Normal := by
  haveI : IsCyclic CandidateH := candidateH_isCyclic
  exact normal_of_le_normal_cyclic CandidateH candidateH_normal
    (candidateHSubgroupMap K) (candidateHSubgroupMap_le K)

/-- The image of a subgroup of CandidateH has the same cardinality. -/
theorem candidateHSubgroupMap_card (K : Subgroup CandidateH) :
    Nat.card (candidateHSubgroupMap K) = Nat.card K := by
  let e : K ≃* candidateHSubgroupMap K :=
    Subgroup.equivMapOfInjective K CandidateH.subtype
      (by intro x y h; exact Subtype.ext h)
  exact Nat.card_congr e.toEquiv.symm

/-- Normal subgroups of the core are the subgroups of CandidateH, plus the
whole core. -/
noncomputable def candidateCoreNormalSubgroupEquiv :
    NormalSubgroups CandidateCore ≃ Option (Subgroup CandidateH) := by
  classical
  let toCore : NormalSubgroups CandidateCore → Option (Subgroup CandidateH) :=
    fun N => by
      classical
      by_cases htop : N.1 = ⊤
      · exact none
      · have hle : N.1 ≤ CandidateH := by
          rcases candidateCore_normal_le_H_or_top N.1 N.2 with hle | htop'
          · exact hle
          · exact (htop htop').elim
        letI : N.1 ≤ CandidateH := hle
        exact some (N.1.subgroupOf CandidateH)
  let fromCore : Option (Subgroup CandidateH) → NormalSubgroups CandidateCore
    | none => ⟨⊤, inferInstance⟩
    | some K => ⟨candidateHSubgroupMap K, candidateHSubgroupMap_normal K⟩
  refine
    { toFun := toCore
      invFun := fromCore
      left_inv := ?_
      right_inv := ?_ }
  · intro N
    dsimp [toCore, fromCore]
    by_cases htop : N.1 = ⊤
    · apply Subtype.ext
      simp [htop]
    · have hle : N.1 ≤ CandidateH := by
        rcases candidateCore_normal_le_H_or_top N.1 N.2 with hle | htop'
        · exact hle
        · exact (htop htop').elim
      simp only [htop, if_false]
      apply Subtype.ext
      exact Subgroup.map_subgroupOf_eq_of_le hle
  · intro o
    cases o with
    | none =>
        dsimp [toCore, fromCore]
        simp
    | some K =>
        dsimp [toCore, fromCore]
        have hne : candidateHSubgroupMap K ≠ ⊤ := by
          intro htop
          apply candidateH_ne_top
          apply top_le_iff.mp
          rw [← htop]
          exact candidateHSubgroupMap_le K
        simp only [hne, if_false]
        apply congrArg some
        apply Subgroup.ext
        intro x
        constructor
        · intro hx
          rcases (Subgroup.mem_map).1 hx with ⟨y, hy, hxy⟩
          have hyx : y = x := Subtype.ext hxy
          simpa [hyx] using hy
        · intro hx
          exact (Subgroup.mem_map).2 ⟨x, hx, rfl⟩

local instance : Fintype CandidateH := Fintype.ofFinite _
local instance : IsCyclic CandidateH := candidateH_isCyclic

/-- The cyclic subgroup CandidateH contributes 29,120. -/
theorem candidateH_normalSubgroupOrderSum_local :
    normalSubgroupOrderSum CandidateH = 29120 := by
  have hcard : Fintype.card CandidateH = 15561 := by
    simpa [Nat.card_eq_fintype_card] using candidateH_card
  rw [normalSubgroupOrderSum_cyclic, hcard]
  decide

/-- The exact normal-subgroup order sum of the ZM core is 75,803. -/
theorem candidateCore_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateCore = 75803 := by
  classical
  letI : Fintype (Subgroup CandidateH) := SetLike.instFintype
  let e : NormalSubgroups CandidateCore ≃ Option (Subgroup CandidateH) :=
    candidateCoreNormalSubgroupEquiv
  have hsumOption :
      (∑ o : Option (Subgroup CandidateH), Nat.card (e.symm o).1) =
        Nat.card CandidateCore +
          ∑ K : Subgroup CandidateH, Nat.card K := by
    rw [Fintype.sum_option (M := ℕ)]
    have hnone : Nat.card (e.symm none).1 = Nat.card CandidateCore := by
      change Nat.card (⊤ : Subgroup CandidateCore) = Nat.card CandidateCore
      simp
    have hsome (K : Subgroup CandidateH) :
        Nat.card (e.symm (some K)).1 = Nat.card K := by
      change Nat.card (candidateHSubgroupMap K) = Nat.card K
      exact candidateHSubgroupMap_card K
    rw [hnone]
    simp_rw [hsome]
  have hsumHval :
      (∑ K : Subgroup CandidateH, Nat.card K) = 29120 := by
    rw [← normalSubgroupOrderSum_eq_sum_all_subgroups_of_cyclic CandidateH]
    exact candidateH_normalSubgroupOrderSum_local
  calc
    normalSubgroupOrderSum CandidateCore =
        ∑ N : NormalSubgroups CandidateCore, Nat.card N.1 := rfl
    _ = ∑ o : Option (Subgroup CandidateH), Nat.card (e.symm o).1 := by
          exact Fintype.sum_equiv (M := ℕ) e
            (fun N => Nat.card N.1)
            (fun o => Nat.card (e.symm o).1)
            (by intro N; simp)
    _ = Nat.card CandidateCore + 29120 := by
          rw [hsumOption, hsumHval]
    _ = 75803 := by
          have hcard : Nat.card CandidateCore = 46683 := by
            rw [Nat.card_eq_fintype_card, candidateCore_card]
          rw [hcard]
          norm_num

/-- Named value form used by the candidate product certificate. -/
theorem candidateCore_normalSubgroupOrderSum_value :
    normalSubgroupOrderSum CandidateCore = 75803 :=
  candidateCore_normalSubgroupOrderSum

end

end Leinster
