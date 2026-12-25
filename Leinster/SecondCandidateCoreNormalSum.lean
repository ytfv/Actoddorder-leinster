import Mathlib
import Leinster.SecondCandidateCoreNormalSubgroups
import Leinster.SecondCandidateCyclicSum
import Leinster.NormalSumProduct

namespace Leinster

/-- The subgroup of the core induced by a subgroup of SecondSecondCandidateH. -/
def secondCandidateHSubgroupMap (K : Subgroup SecondSecondCandidateH) : Subgroup SecondCandidateCore :=
  K.map SecondSecondCandidateH.subtype

/-- Every subgroup of SecondSecondCandidateH maps into SecondSecondCandidateH. -/
theorem secondCandidateHSubgroupMap_le (K : Subgroup SecondSecondCandidateH) :
    secondCandidateHSubgroupMap K ≤ SecondSecondCandidateH := by
  intro x hx
  rcases (Subgroup.mem_map).1 hx with ⟨y, hy, rfl⟩
  exact y.property

/-- SecondSecondCandidateH is a proper subgroup of the core. -/
theorem secondCandidateH_ne_top : SecondSecondCandidateH ≠ ⊤ := by
  intro h
  have hcard : Nat.card SecondSecondCandidateH = Nat.card SecondCandidateCore := by
    rw [h]
    simp
  have hH : Nat.card SecondSecondCandidateH = 15561 := secondCandidateH_card
  have hG : Nat.card SecondCandidateCore = 2361177 := by
    rw [Nat.card_eq_fintype_card, secondCandidateCore_card]
  omega

/-- The image of a subgroup of SecondSecondCandidateH is normal in the core. -/
theorem secondCandidateHSubgroupMap_normal (K : Subgroup SecondSecondCandidateH) :
    (secondCandidateHSubgroupMap K).Normal :=
  normal_of_le_normal_cyclic SecondSecondCandidateH secondCandidateH_normal
    (secondCandidateHSubgroupMap K) (secondCandidateHSubgroupMap_le K)

/-- The image of a subgroup of SecondSecondCandidateH has the same cardinality. -/
theorem secondCandidateHSubgroupMap_card (K : Subgroup SecondSecondCandidateH) :
    Nat.card (secondCandidateHSubgroupMap K) = Nat.card K := by
  let e : K ≃* secondCandidateHSubgroupMap K :=
    Subgroup.equivMapOfInjective K SecondSecondCandidateH.subtype
      (by intro x y h; exact Subtype.ext h)
  exact (Nat.card_congr e.toEquiv).symm

/-- Normal subgroups of the core are the subgroups of SecondSecondCandidateH, plus the
whole core. -/
noncomputable def secondCandidateCoreNormalSubgroupEquiv :
    NormalSubgroups SecondCandidateCore ≃ Option (Subgroup SecondSecondCandidateH) where
  toFun N :=
    if h : N.1 = ⊤ then none else some (N.1.subgroupOf SecondSecondCandidateH)
  invFun
    | none => ⟨⊤, inferInstance⟩
    | some K =>
        ⟨secondCandidateHSubgroupMap K, secondCandidateHSubgroupMap_normal K⟩
  left_inv N := by
    by_cases htop : N.1 = ⊤
    · simp [secondCandidateCoreNormalSubgroupEquiv, htop]
    · have hle : N.1 ≤ SecondSecondCandidateH := by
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

/-- The exact normal-subgroup order sum of the ZM core is 75,803. -/
theorem secondCandidateCore_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateCore = 3806985 := by
  classical
  letI : Fintype (NormalSubgroups SecondCandidateCore) := Fintype.ofFinite _
  letI : Fintype (Subgroup SecondSecondCandidateH) := Fintype.ofFinite _
  let e := secondCandidateCoreNormalSubgroupEquiv
  have hsumOption :
      (∑ o : Option (Subgroup SecondSecondCandidateH), Nat.card (e.symm o).1) =
        Nat.card SecondCandidateCore +
          ∑ K : Subgroup SecondSecondCandidateH, Nat.card K := by
    rw [Fintype.sum_option]
    simp [e, secondCandidateCoreNormalSubgroupEquiv,
      secondCandidateHSubgroupMap_card]
  have hsumH :
      (∑ K : Subgroup SecondSecondCandidateH, Nat.card K) =
        normalSubgroupOrderSum SecondSecondCandidateH :=
    (normalSubgroupOrderSum_eq_sum_all_subgroups_of_cyclic SecondSecondCandidateH).symm
  calc
    normalSubgroupOrderSum SecondCandidateCore =
        ∑ N : NormalSubgroups SecondCandidateCore, Nat.card N.1 := rfl
    _ = ∑ o : Option (Subgroup SecondSecondCandidateH), Nat.card (e.symm o).1 := by
          exact Fintype.sum_equiv e
            (fun N => Nat.card N.1)
            (fun o => Nat.card (e.symm o).1)
            (by intro N; simp)
    _ = Nat.card SecondCandidateCore + normalSubgroupOrderSum SecondSecondCandidateH := by
          rw [hsumOption, hsumH]
    _ = 3806985 := by
          rw [secondCandidateH_normalSubgroupOrderSum]
          have hcard : Nat.card SecondCandidateCore = 2361177 := by
            rw [Nat.card_eq_fintype_card, secondCandidateCore_card]
          omega

/-- Named value form used by the candidate product certificate. -/
theorem secondCandidateCore_normalSubgroupOrderSum_value :
    normalSubgroupOrderSum SecondCandidateCore = 3806985 :=
  secondCandidateCore_normalSubgroupOrderSum

end Leinster
