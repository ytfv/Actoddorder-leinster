import Mathlib
import Leinster.Basic
import Leinster.CandidateZMStructure
import Leinster.CyclicNormalSum

/-!
# Exact normal-subgroup sum of the concrete ZM core

The normal-subgroup classification splits the normal subgroups into:
subgroups of the cyclic index-three subgroup C₁₇₂₉ × C₉, and the
whole core.  This computes the core's exact normal-subgroup order sum.
-/

namespace Leinster

abbrev CandidateCoreNormalSubgroups :=
  {N : Subgroup CandidateCore // N.Normal}

/-- The chosen generator of C₂₇ is not in the order-nine action kernel. -/
private theorem candidateKGenerator_not_mem_CandidateL :
    candidateKGenerator ∉ CandidateL := by
  intro h
  have hker : candidateZMAction candidateKGenerator = 1 :=
    (MonoidHom.mem_ker).1 h
  exact candidateZMScalarAut_ne_one
    (by simpa [candidateZMAction_apply_generator] using hker)

/-- The cyclic index-three subgroup is proper. -/
private theorem candidateCore_not_top_le_H :
    ¬ (⊤ : Subgroup CandidateCore) ≤ CandidateH := by
  intro htop
  have hmem : SemidirectProduct.inr candidateKGenerator ∈ CandidateH :=
    htop (by simp)
  change candidateKGenerator ∈ CandidateL at hmem
  exact candidateKGenerator_not_mem_CandidateL hmem

/-- Every subgroup of the cyclic subgroup CandidateH is normal in CandidateH. -/
private theorem candidateH_all_subgroups_normal (S : Subgroup CandidateH) :
    S.Normal := by
  letI : IsCyclic CandidateH := candidateH_isCyclic
  letI : CommGroup CandidateH :=
    commGroupOfCyclicCenterQuotient (MonoidHom.id CandidateH) (by simp)
  rw [Subgroup.normalizer_eq_top_iff]
  exact CommGroup.normalizer_eq_top (S : Set CandidateH)

/-- The image of a subgroup of CandidateH is contained in CandidateH. -/
private theorem candidateCore_map_subgroup_le (S : Subgroup CandidateH) :
    Subgroup.map CandidateH.subtype S ≤ CandidateH := by
  intro x hx
  rcases Subgroup.mem_map.mp hx with ⟨y, hy, rfl⟩
  exact y.2

/-- Mapping the comap of a subgroup below CandidateH recovers that subgroup. -/
private theorem candidateCore_map_comap_eq
    (N : Subgroup CandidateCore) (hN : N ≤ CandidateH) :
    Subgroup.map CandidateH.subtype (Subgroup.comap CandidateH.subtype N) = N := by
  ext x
  constructor
  · intro hx
    rcases Subgroup.mem_map.mp hx with ⟨y, hy, rfl⟩
    exact hy
  · intro hx
    exact Subgroup.mem_map.mpr ⟨⟨x, hN hx⟩, hx, rfl⟩

/-- Taking the comap after mapping a subgroup of CandidateH recovers it. -/
private theorem candidateH_comap_map_eq (S : Subgroup CandidateH) :
    Subgroup.comap CandidateH.subtype (Subgroup.map CandidateH.subtype S) = S := by
  ext x
  constructor
  · intro hx
    change CandidateH.subtype x ∈ Subgroup.map CandidateH.subtype S at hx
    rcases Subgroup.mem_map.mp hx with ⟨y, hy, hxy⟩
    have hyx : y = x := Subtype.ext hxy
    simpa [hyx] using hy
  · intro hx
    exact Subgroup.mem_map.mpr ⟨x, hx, rfl⟩

/-- A subgroup below CandidateH is equivalent to its comap in CandidateH. -/
private def candidateCoreSubgroupComapEquiv
    (N : Subgroup CandidateCore) (hN : N ≤ CandidateH) :
    N ≃ Subgroup.comap CandidateH.subtype N where
  toFun x := ⟨⟨x.1, hN x.2⟩, x.2⟩
  invFun x := ⟨x.1.1, x.2⟩
  left_inv x := rfl
  right_inv x := by
    apply Subtype.ext
    rfl

/--
Normal subgroups of the core correspond to subgroups of CandidateH,
together with one extra element for the whole core.
-/
noncomputable def candidateCoreNormalSubgroupEquiv :
    CandidateCoreNormalSubgroups ≃ Subgroup CandidateH ⊕ PUnit := by
  classical
  refine
    { toFun := fun N =>
        if h : N.1 ≤ CandidateH then
          Sum.inl (Subgroup.comap CandidateH.subtype N.1)
        else Sum.inr PUnit.unit
      invFun := fun
        | Sum.inl S => by
            letI : IsCyclic CandidateH := candidateH_isCyclic
            exact
              ⟨Subgroup.map CandidateH.subtype S,
                normal_of_le_normal_cyclic CandidateH candidateH_normal _
                  (candidateCore_map_subgroup_le S)⟩
        | Sum.inr _ => ⟨⊤, by infer_instance⟩
      left_inv := ?_
      right_inv := ?_ }
  · intro N
    by_cases h : N.1 ≤ CandidateH
    · simp [h]
      apply Subtype.ext
      exact candidateCore_map_comap_eq N.1 h
    · have htop : N.1 = ⊤ :=
        (candidateCore_normal_subgroup_classification N.1 N.2).resolve_left h
      simp [h, htop, candidateCore_not_top_le_H]
  · intro s
    cases s with
    | inl S =>
        have hle := candidateCore_map_subgroup_le S
        simp [hle]
        apply Sum.inl.inj
        apply Subtype.ext
        exact candidateH_comap_map_eq S
    | inr u =>
        cases u
        simp [candidateCore_not_top_le_H]

/-- The contribution of a subgroup or the whole core under the above equivalence. -/
private def candidateCoreNormalWeight :
    Subgroup CandidateH ⊕ PUnit → ℕ
  | Sum.inl S => Nat.card S
  | Sum.inr _ => Nat.card (⊤ : Subgroup CandidateCore)

/-- The whole subgroup has the same cardinality as the core. -/
private theorem candidateCore_top_card :
    Nat.card (⊤ : Subgroup CandidateCore) = 46683 := by
  let e : (⊤ : Subgroup CandidateCore) ≃ CandidateCore where
    toFun x := x.1
    invFun x := ⟨x, by simp⟩
    left_inv x := by
      apply Subtype.ext
      rfl
    right_inv x := rfl
  rw [Nat.card_congr e]
  simp [candidateCore_card]

/-- Since CandidateH is cyclic, its subgroup-order sum is its normal sum. -/
private theorem candidateH_subgroup_sum :
    (∑ S : Subgroup CandidateH, Nat.card S) =
      normalSubgroupOrderSum CandidateH := by
  classical
  letI : IsCyclic CandidateH := candidateH_isCyclic
  letI : CommGroup CandidateH :=
    commGroupOfCyclicCenterQuotient (MonoidHom.id CandidateH) (by simp)
  symm
  simp [normalSubgroupOrderSum, normalSubgroupOrderTerm,
    candidateH_all_subgroups_normal]

/-- The exact normal-subgroup order sum of the concrete ZM core. -/
theorem candidateCore_normalSubgroupOrderSum :
    normalSubgroupOrderSum CandidateCore = 75803 := by
  classical
  letI : Fintype CandidateCoreNormalSubgroups := Fintype.ofFinite _
  letI : Fintype (Subgroup CandidateH) := Fintype.ofFinite _
  let e := candidateCoreNormalSubgroupEquiv
  have hweight : ∀ N : CandidateCoreNormalSubgroups,
      Nat.card N.1 = candidateCoreNormalWeight (e N) := by
    intro N
    by_cases h : N.1 ≤ CandidateH
    · simp [e, candidateCoreNormalSubgroupEquiv,
        candidateCoreNormalWeight, h]
      exact Nat.card_congr (candidateCoreSubgroupComapEquiv N.1 h)
    · have htop : N.1 = ⊤ :=
        (candidateCore_normal_subgroup_classification N.1 N.2).resolve_left h
      simp [e, candidateCoreNormalSubgroupEquiv,
        candidateCoreNormalWeight, h, htop]
  calc
    normalSubgroupOrderSum CandidateCore =
        ∑ N : CandidateCoreNormalSubgroups, Nat.card N.1 := by
          simp [normalSubgroupOrderSum]
    _ = ∑ N : CandidateCoreNormalSubgroups,
          candidateCoreNormalWeight (e N) := by
          apply Finset.sum_congr rfl
          intro N hN
          exact hweight N
    _ = ∑ P : Subgroup CandidateH ⊕ PUnit, candidateCoreNormalWeight P := by
          exact Equiv.sum_comp e candidateCoreNormalWeight
    _ = (∑ S : Subgroup CandidateH, Nat.card S) +
          Nat.card (⊤ : Subgroup CandidateCore) := by
          simp [candidateCoreNormalWeight, Finset.sum_sum_type]
    _ = normalSubgroupOrderSum CandidateH + 46683 := by
          rw [candidateH_subgroup_sum, candidateCore_top_card]
    _ = 75803 := by
          rw [candidateH_normalSubgroupOrderSum]
          norm_num

end Leinster
