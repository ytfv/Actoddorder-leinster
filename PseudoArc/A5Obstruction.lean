import Mathlib.GroupTheory.SpecificGroups.Alternating.Simple
import PseudoArc.ClosedCase

/-!
# The final A₅ obstruction

The periodic-word argument is intended to force a cyclic subgroup of index
at most two. This file records the group-theoretic contradiction for A₅:
A₅ is simple and has order 60, so it has no cyclic subgroup of index at
most two.
-/

namespace PseudoArc

theorem a5_no_cyclic_subgroup_index_le_two
    (H : Subgroup (alternatingGroup (Fin 5)))
    (hcyclic : IsCyclic H)
    (hindex : H.index ≤ 2) : False := by
  classical
  letI : IsSimpleGroup (alternatingGroup (Fin 5)) :=
    alternatingGroup.isSimpleGroup (α := Fin 5) (by norm_num)
  have hcard : Nat.card (alternatingGroup (Fin 5)) = 60 := by
    rw [nat_card_alternatingGroup]
    norm_num
  have hindex_ne_zero : H.index ≠ 0 :=
    Subgroup.index_ne_zero_of_finite
  have hcases : H.index = 1 ∨ H.index = 2 := by omega
  rcases hcases with hone | htwo
  · have htop : H = ⊤ := Subgroup.index_eq_one.mp hone
    have hGcyclic : IsCyclic (alternatingGroup (Fin 5)) := by
      letI : IsCyclic H := hcyclic
      apply isCyclic_of_surjective H.subtype
      intro g
      refine ⟨⟨g, ?_⟩, rfl⟩
      simp [htop]
    haveI : IsMulCommutative (alternatingGroup (Fin 5)) :=
      hGcyclic.isMulCommutative
    have hprime :
        (Nat.card (alternatingGroup (Fin 5))).Prime :=
      (Group.is_simple_iff_prime_card).mp inferInstance
    rw [hcard] at hprime
    norm_num at hprime
  · have hnormal : H.Normal := Subgroup.normal_of_index_eq_two htwo
    rcases IsSimpleGroup.eq_bot_or_eq_top_of_normal H with hbot | htop
    · rw [hbot, Subgroup.index_bot, hcard] at htwo
      norm_num at htwo
    · rw [htop, Subgroup.index_top] at htwo
      norm_num at htwo

/-- Fully formal finite-group endpoint of the drifting-axis argument:
if a half-sized set of A₅ elements has all pairwise relative differences
inside a cyclic subgroup, that cyclic subgroup would have index at most two,
which is impossible in A₅. -/
theorem a5_obstruction_of_cyclic_relative_stabilizer
    (S : Finset (alternatingGroup (Fin 5)))
    (H : Subgroup (alternatingGroup (Fin 5)))
    (hS : S.Nonempty)
    (hpair : ∀ g ∈ S, ∀ f ∈ S, f⁻¹ * g ∈ H)
    (hhalf : Fintype.card (alternatingGroup (Fin 5)) ≤ 2 * S.card)
    (hcyclic : IsCyclic H) : False := by
  apply a5_no_cyclic_subgroup_index_le_two H hcyclic
  exact subgroup_index_le_two_of_pairwise_relative_mem S H hS hpair hhalf


/-- The stronger group-theoretic endpoint actually needed for A₅. The full
axis stabilizer may contain reflections, so it need not be cyclic; it has a
cyclic subgroup of index at most two. A half-sized coset forces its image D
to have index at most two in A₅. Simplicity forces D=A₅, after which its
cyclic index-two subgroup contradicts simplicity again. -/
theorem a5_obstruction_of_virtually_cyclic_relative_stabilizer
    (S : Finset (alternatingGroup (Fin 5)))
    (D C : Subgroup (alternatingGroup (Fin 5)))
    (hS : S.Nonempty)
    (hpair : ∀ g ∈ S, ∀ f ∈ S, f⁻¹ * g ∈ D)
    (hhalf : Fintype.card (alternatingGroup (Fin 5)) ≤ 2 * S.card)
    (hCD : C ≤ D)
    (hrel : C.relIndex D ≤ 2)
    (hcyclic : IsCyclic C) : False := by
  classical
  letI : IsSimpleGroup (alternatingGroup (Fin 5)) :=
    alternatingGroup.isSimpleGroup (α := Fin 5) (by norm_num)
  have hDindex :=
    subgroup_index_le_two_of_pairwise_relative_mem S D hS hpair hhalf
  have hcard : Nat.card (alternatingGroup (Fin 5)) = 60 := by
    rw [nat_card_alternatingGroup]
    norm_num
  by_cases hDtop : D = ⊤
  · have hDindexOne : D.index = 1 := by simp [hDtop]
    have hmul := Subgroup.relIndex_mul_index hCD
    rw [hDindexOne] at hmul
    have hCindex : C.index ≤ 2 := by
      have hrelEq : C.index = C.relIndex D := by simpa using hmul.symm
      rw [hrelEq]
      exact hrel
    exact a5_no_cyclic_subgroup_index_le_two C hcyclic hCindex
  · have hDindexNeOne : D.index ≠ 1 := by
      intro h
      exact hDtop (Subgroup.index_eq_one.mp h)
    have hDindexNeZero : D.index ≠ 0 :=
      Subgroup.index_ne_zero_of_finite
    have hDindexTwo : D.index = 2 := by omega
    letI : D.Normal := Subgroup.normal_of_index_eq_two hDindexTwo
    rcases IsSimpleGroup.eq_bot_or_eq_top_of_normal D with hbot | htop
    · have hDbotIndex : D.index = 60 := by
        rw [hbot, Subgroup.index_bot, hcard]
      rw [hDbotIndex] at hDindexTwo
      norm_num at hDindexTwo
    · exact hDtop htop

end PseudoArc
