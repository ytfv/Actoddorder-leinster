import Mathlib
import Leinster.SecondCandidateCoreNormalSubgroups
import Leinster.CyclicNormalSum
import Leinster.NormalSumProduct
import Leinster.SecondCandidateZMStructure

namespace Leinster

noncomputable section

set_option maxRecDepth 1000000
set_option maxHeartbeats 2000000

/-- The subgroup of the core induced by a subgroup of SecondCandidateH. -/
noncomputable def secondCandidateHSubgroupMap
    (K : Subgroup SecondCandidateH) : Subgroup SecondCandidateCore :=
  K.map SecondCandidateH.subtype

theorem secondCandidateHSubgroupMap_le (K : Subgroup SecondCandidateH) :
    secondCandidateHSubgroupMap K ≤ SecondCandidateH := by
  intro x hx
  rcases (Subgroup.mem_map).1 hx with ⟨y, hy, rfl⟩
  exact y.property

theorem secondCandidateH_ne_top : SecondCandidateH ≠ ⊤ := by
  intro h
  have hcard : Nat.card SecondCandidateH = Nat.card SecondCandidateCore := by
    rw [h]
    simp
  have hH : Nat.card SecondCandidateH = 787059 := secondCandidateH_card
  have hG : Nat.card SecondCandidateCore = 2361177 := by
    rw [Nat.card_eq_fintype_card, secondCandidateCore_card]
  omega

theorem secondCandidateHSubgroupMap_normal (K : Subgroup SecondCandidateH) :
    (secondCandidateHSubgroupMap K).Normal := by
  haveI : IsCyclic SecondCandidateH := secondCandidateH_isCyclic
  exact normal_of_le_normal_cyclic SecondCandidateH secondCandidateH_normal
    (secondCandidateHSubgroupMap K) (secondCandidateHSubgroupMap_le K)

theorem secondCandidateHSubgroupMap_card (K : Subgroup SecondCandidateH) :
    Nat.card (secondCandidateHSubgroupMap K) = Nat.card K := by
  let e : K ≃* secondCandidateHSubgroupMap K :=
    Subgroup.equivMapOfInjective K SecondCandidateH.subtype
      (by intro x y h; exact Subtype.ext h)
  exact Nat.card_congr e.toEquiv.symm

/-- Normal subgroups of the core are the subgroups of SecondCandidateH, plus
the whole core. -/
noncomputable def secondCandidateCoreNormalSubgroupEquiv :
    NormalSubgroups SecondCandidateCore ≃ Option (Subgroup SecondCandidateH) := by
  classical
  let toCore : NormalSubgroups SecondCandidateCore → Option (Subgroup SecondCandidateH) :=
    fun N => by
      by_cases htop : N.1 = ⊤
      · exact none
      · have hle : N.1 ≤ SecondCandidateH := by
          rcases secondCandidateCore_normal_le_H_or_top N.1 N.2 with hle | htop'
          · exact hle
          · exact (htop htop').elim
        letI : N.1 ≤ SecondCandidateH := hle
        exact some (N.1.subgroupOf SecondCandidateH)
  let fromCore : Option (Subgroup SecondCandidateH) → NormalSubgroups SecondCandidateCore
    | none => ⟨⊤, inferInstance⟩
    | some K => ⟨secondCandidateHSubgroupMap K, secondCandidateHSubgroupMap_normal K⟩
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
    · have hle : N.1 ≤ SecondCandidateH := by
        rcases secondCandidateCore_normal_le_H_or_top N.1 N.2 with hle | htop'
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
        have hne : secondCandidateHSubgroupMap K ≠ ⊤ := by
          intro htop
          apply secondCandidateH_ne_top
          apply top_le_iff.mp
          rw [← htop]
          exact secondCandidateHSubgroupMap_le K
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

local instance : Fintype SecondCandidateH := Fintype.ofFinite _
local instance : IsCyclic SecondCandidateH := secondCandidateH_isCyclic

/-- The cyclic index-three subgroup contributes 1,445,808. -/
theorem secondCandidateH_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateH = 1445808 := by
  rw [normalSubgroupOrderSum_cyclic, secondCandidateH_card]
  decide

/-- The exact normal-subgroup order sum of the second ZM core is 3,806,985. -/
theorem secondCandidateCore_normalSubgroupOrderSum :
    normalSubgroupOrderSum SecondCandidateCore = 3806985 := by
  classical
  letI : Fintype (Subgroup SecondCandidateH) := SetLike.instFintype
  haveI : IsCyclic SecondCandidateH := secondCandidateH_isCyclic
  let e : NormalSubgroups SecondCandidateCore ≃ Option (Subgroup SecondCandidateH) :=
    secondCandidateCoreNormalSubgroupEquiv
  have hsumOption :
      (∑ o : Option (Subgroup SecondCandidateH), Nat.card (e.symm o).1) =
        Nat.card SecondCandidateCore +
          ∑ K : Subgroup SecondCandidateH, Nat.card K := by
    rw [Fintype.sum_option (M := ℕ)]
    have hnone : Nat.card (e.symm none).1 = Nat.card SecondCandidateCore := by
      change Nat.card (⊤ : Subgroup SecondCandidateCore) = Nat.card SecondCandidateCore
      simp
    have hsome (K : Subgroup SecondCandidateH) :
        Nat.card (e.symm (some K)).1 = Nat.card K := by
      change Nat.card (secondCandidateHSubgroupMap K) = Nat.card K
      exact secondCandidateHSubgroupMap_card K
    rw [hnone]
    simp_rw [hsome]
  have hsumHval :
      (∑ K : Subgroup SecondCandidateH, Nat.card K) = 1445808 := by
    rw [← normalSubgroupOrderSum_eq_sum_all_subgroups_of_cyclic SecondCandidateH]
    exact secondCandidateH_normalSubgroupOrderSum
  calc
    normalSubgroupOrderSum SecondCandidateCore =
        ∑ N : NormalSubgroups SecondCandidateCore, Nat.card N.1 := rfl
    _ = ∑ o : Option (Subgroup SecondCandidateH), Nat.card (e.symm o).1 := by
          exact Fintype.sum_equiv (M := ℕ) e
            (fun N => Nat.card N.1)
            (fun o => Nat.card (e.symm o).1)
            (by intro N; simp)
    _ = Nat.card SecondCandidateCore + 1445808 := by
          rw [hsumOption, hsumHval]
    _ = 3806985 := by
          have hV : Nat.card SecondCandidateV = 87451 := by
            rw [Nat.card_congr
              (Multiplicative.toAdd : SecondCandidateV ≃ ZMod 87451)]
            rw [Nat.card_eq_fintype_card]
            simp
          have hK : Nat.card SecondCandidateK = 27 := by
            rw [Nat.card_congr
              (Multiplicative.toAdd : SecondCandidateK ≃ ZMod 27)]
            rw [Nat.card_eq_fintype_card]
            simp
          have hcard : Nat.card SecondCandidateCore = 2361177 := by
            calc
              Nat.card SecondCandidateCore =
                  Nat.card (SecondCandidateV × SecondCandidateK) :=
                Nat.card_congr
                  (SemidirectProduct.equivProd :
                    SecondCandidateCore ≃ SecondCandidateV × SecondCandidateK)
              _ = Nat.card SecondCandidateV * Nat.card SecondCandidateK :=
                Nat.card_prod SecondCandidateV SecondCandidateK
              _ = 2361177 := by rw [hV, hK]
          rw [hcard]

theorem secondCandidateCore_normalSubgroupOrderSum_value :
    normalSubgroupOrderSum SecondCandidateCore = 3806985 :=
  secondCandidateCore_normalSubgroupOrderSum

end

end Leinster
