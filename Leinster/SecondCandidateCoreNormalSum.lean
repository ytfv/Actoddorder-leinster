import Mathlib
import Leinster.SecondCandidateCoreNormalSubgroups
import Leinster.CyclicNormalSum
import Leinster.SecondCandidateZMStructure
import Leinster.NormalSumProduct

namespace Leinster

/-- The subgroup of the core induced by a subgroup of SecondCandidateH. -/
def secondCandidateHSubgroupMap (K : Subgroup SecondCandidateH) : Subgroup SecondCandidateCore :=
  K.map SecondCandidateH.subtype

/-- Every subgroup of SecondCandidateH maps into SecondCandidateH. -/
theorem secondCandidateHSubgroupMap_le (K : Subgroup SecondCandidateH) :
    secondCandidateHSubgroupMap K ≤ SecondCandidateH := by
  intro x hx
  rcases (Subgroup.mem_map).1 hx with ⟨y, hy, rfl⟩
  exact y.property

/-- SecondCandidateH is a proper subgroup of the core. -/
theorem secondCandidateH_ne_top : SecondCandidateH ≠ ⊤ := by
  intro h
  have hcard : Nat.card SecondCandidateH = Nat.card SecondCandidateCore := by
    rw [h]
    simp
  have hH : Nat.card SecondCandidateH = 787059 := secondCandidateH_card
  have hG : Nat.card SecondCandidateCore = 2361177 := by
    rw [Nat.card_eq_fintype_card, secondCandidateCore_card]
  omega

/-- The image of a subgroup of SecondCandidateH is normal in the core. -/
theorem secondCandidateHSubgroupMap_normal (K : Subgroup SecondCandidateH) :
    (secondCandidateHSubgroupMap K).Normal :=
  normal_of_le_normal_cyclic SecondCandidateH secondCandidateH_normal
    (secondCandidateHSubgroupMap K) (secondCandidateHSubgroupMap_le K)

/-- The image of a subgroup of SecondCandidateH has the same cardinality. -/
theorem secondCandidateHSubgroupMap_card (K : Subgroup SecondCandidateH) :
    Nat.card (secondCandidateHSubgroupMap K) = Nat.card K := by
  let e : K ≃* secondCandidateHSubgroupMap K :=
    Subgroup.equivMapOfInjective K SecondCandidateH.subtype
      (by intro x y h; exact Subtype.ext h)
  exact (Nat.card_congr e.toEquiv).symm

/-- Normal subgroups of the core are the subgroups of SecondCandidateH, plus the
whole core. -/
noncomputable def secondCandidateCoreNormalSubgroupEquiv :
    NormalSubgroups SecondCandidateCore ≃ Option (Subgroup SecondCandidateH) where
  toFun N :=
    if h : N.1 = ⊤ then none else some (N.1.subgroupOf SecondCandidateH)
  invFun
    | none => ⟨⊤, inferInstance⟩
    | some K =>
        ⟨secondCandidateHSubgroupMap K, secondCandidateHSubgroupMap_normal K⟩
  left_inv N := by
    by_cases htop : N.1 = ⊤
    · simp [secondCandidateCoreNormalSubgroupEquiv, htop]
    · have hle : N.1 ≤ SecondCandidateH := by
        rcases secondCandidateCore_normal_le_H_or_top N.1 N.2 with hle | htop'
        · exact hle
        · exact (htop htop').elim
      simp [secondCandidateCoreNormalSubgroupEquiv, htop]
      apply Subtype.ext
      exact Subgroup.map_subgroupOf_eq_of_le hle
  right_inv o := by
    cases o with
    | none =>
        simp [secondCandidateCoreNormalSubgroupEquiv, secondCandidateH_ne_top]
    | some K =>
        have hne : secondCandidateHSubgroupMap K ≠ ⊤ := by
          intro htop
          apply secondCandidateH_ne_top
          apply top_le_iff.mp
          rw [← htop]
          exact secondCandidateHSubgroupMap_le K
        simp [secondCandidateCoreNormalSubgroupEquiv, hne]
        apply Subgroup.ext
        intro x
        constructor
        · intro hx
          rcases (Subgroup.mem_map).1 hx with ⟨y, hy, hxy⟩
          have hyx : y = x := Subtype.ext hxy
          simpa [hyx] using hy
        · intro hx
          exact (Subgroup.mem_map).2 ⟨x, hx, rfl⟩

local instance : Fintype SecondCandidateH := Fintype.ofFinite _
local instance : IsCyclic SecondCandidateH := secondCandidateH_isCyclic

/-- The cyclic index-three subgroup contributes 1,445,808. -/
theorem secondCandidateH_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateH = 1445808 := by
  have hcard : Fintype.card SecondCandidateH = 787059 := by
    simpa [Nat.card_eq_fintype_card] using secondCandidateH_card
  rw [normalSubgroupOrderSum_cyclic, hcard]
  native_decide

/-- The exact normal-subgroup order sum of the second ZM core is 3,806,985. -/
theorem secondCandidateCore_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateCore = 3806985 := by
  classical
  letI : Fintype (NormalSubgroups SecondCandidateCore) := Fintype.ofFinite _
  letI : Fintype (Subgroup SecondCandidateH) := Fintype.ofFinite _
  let e := secondCandidateCoreNormalSubgroupEquiv
  have hsumOption :
      (∑ o : Option (Subgroup SecondCandidateH), Nat.card (e.symm o).1) =
        Nat.card SecondCandidateCore +
          ∑ K : Subgroup SecondCandidateH, Nat.card K := by
    rw [Fintype.sum_option]
    simp [e, secondCandidateCoreNormalSubgroupEquiv,
      secondCandidateHSubgroupMap_card]
  have hsumH :
      (∑ K : Subgroup SecondCandidateH, Nat.card K) =
        normalSubgroupOrderSum SecondCandidateH :=
    (normalSubgroupOrderSum_eq_sum_all_subgroups_of_cyclic SecondCandidateH).symm
  calc
    normalSubgroupOrderSum SecondCandidateCore =
        ∑ N : NormalSubgroups SecondCandidateCore, Nat.card N.1 := rfl
    _ = ∑ o : Option (Subgroup SecondCandidateH), Nat.card (e.symm o).1 := by
          exact Fintype.sum_equiv e
            (fun N => Nat.card N.1)
            (fun o => Nat.card (e.symm o).1)
            (by intro N; simp)
    _ = Nat.card SecondCandidateCore + normalSubgroupOrderSum SecondCandidateH := by
          rw [hsumOption, hsumH]
    _ = 3806985 := by
          rw [secondCandidateH_normalSubgroupOrderSum]
          have hcard : Nat.card SecondCandidateCore = 2361177 := by
            rw [Nat.card_eq_fintype_card, secondCandidateCore_card]
          omega

/-- Named value form used by the secondCandidate product certificate. -/
theorem secondCandidateCore_normalSubgroupOrderSum_value :
    normalSubgroupOrderSum SecondCandidateCore = 3806985 :=
  secondCandidateCore_normalSubgroupOrderSum

end Leinster
