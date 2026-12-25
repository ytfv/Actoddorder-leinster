import Mathlib

/-!
# Closed periodic case: finite stabilizer reduction

This file formalizes the finite-group part of the proposed closed-periodic
argument. It deliberately does not assume or assert the missing geometric
facts about central letters, lifted tracks, or tree centres.

The mathematical input is a subgroup H of relative translates preserving
the finite explored tree. If all pairwise relative translates of walkers lie
in H and |H| ≤ 2, then a set containing at least half the group has at most
two elements, and hence the whole group has order at most four.
-/

namespace PseudoArc

/-- A subset of a finite set with at least the same cardinality is the whole
set. This is the finite-tree inclusion step used in the closed case. -/
theorem finite_subset_eq_of_card_le
    {α : Type*} [DecidableEq α] (A B : Finset α)
    (hAB : A ⊆ B) (hcard : B.card ≤ A.card) : A = B :=
  Finset.eq_of_subset_of_card_le hAB hcard

/-- If all pairwise relative differences of elements of S lie in a
subgroup H, then S has at most |H| elements.

The map is g ↦ f₀⁻¹g for one fixed f₀ ∈ S; it is injective and lands in H. -/
theorem card_le_card_of_pairwise_relative_mem
    {G : Type*} [Group G] [Fintype G]
    (S : Finset G) (H : Subgroup G)
    (hS : S.Nonempty)
    (hpair : ∀ g ∈ S, ∀ f ∈ S, f⁻¹ * g ∈ H) :
    S.card ≤ Fintype.card H := by
  classical
  obtain ⟨f₀, hf₀⟩ := hS
  let φ : S → H := fun g =>
    ⟨f₀⁻¹ * (g : G), hpair g g.property f₀ hf₀⟩
  have hφ : Function.Injective φ := by
    intro a b hab
    apply Subtype.ext
    have hv := congrArg (fun x : H => (x : G)) hab
    exact mul_left_cancel hv
  have hcard := Fintype.card_le_of_injective φ hφ
  simpa using hcard

/-- A subgroup occupying at least half the ambient finite group has index
at most two. -/
theorem subgroup_index_le_two_of_card_bound
    {G : Type*} [Group G] [Fintype G]
    (H : Subgroup G)
    (hbound : Fintype.card G ≤ 2 * Fintype.card H) :
    H.index ≤ 2 := by
  classical
  have hmul : Fintype.card H * H.index = Fintype.card G := by
    simpa only [Nat.card_eq_fintype_card] using H.card_mul_index
  have hpos : 0 < Fintype.card H := by
    exact Fintype.card_pos_iff.mpr ⟨⟨1, one_mem H⟩⟩
  have hmul_le : Fintype.card H * H.index ≤ Fintype.card H * 2 := by
    calc
      Fintype.card H * H.index = Fintype.card G := hmul
      _ ≤ 2 * Fintype.card H := hbound
      _ = Fintype.card H * 2 := by omega
  exact Nat.le_of_mul_le_mul_left hmul_le hpos

/-- Pairwise relative translates lying in H, together with a half-sized
walker set, force H to have index at most two. In the drifting-axis case H
is the image in G of the orientation-preserving axis stabilizer. -/
theorem subgroup_index_le_two_of_pairwise_relative_mem
    {G : Type*} [Group G] [Fintype G]
    (S : Finset G) (H : Subgroup G)
    (hS : S.Nonempty)
    (hpair : ∀ g ∈ S, ∀ f ∈ S, f⁻¹ * g ∈ H)
    (hhalf : Fintype.card G ≤ 2 * S.card) :
    H.index ≤ 2 := by
  have hSsmall := card_le_card_of_pairwise_relative_mem S H hS hpair
  have hbound : Fintype.card G ≤ 2 * Fintype.card H := by omega
  exact subgroup_index_le_two_of_card_bound H hbound

/-- The closed-periodic counting conclusion, isolated from the geometric
claim that the tree stabilizer has order at most two. -/
theorem closed_periodic_group_card_le_four
    {G : Type*} [Group G] [Fintype G]
    (S : Finset G) (H : Subgroup G)
    (hS : S.Nonempty)
    (hpair : ∀ g ∈ S, ∀ f ∈ S, f⁻¹ * g ∈ H)
    (hH : Fintype.card H ≤ 2)
    (hhalf : Fintype.card G ≤ 2 * S.card) :
    Fintype.card G ≤ 4 := by
  have hSsmall := card_le_card_of_pairwise_relative_mem S H hS hpair
  have hS2 : S.card ≤ 2 := hSsmall.trans hH
  omega

/-- A finite nested-image argument reduces to equality once the two images
have equal cardinality. The action-specific proof that permutation images
have equal cardinality is kept separate from this elementary lemma. -/
theorem nested_finite_images_equal
    {α : Type*} [DecidableEq α]
    (A B : Finset α) (hAB : A ⊆ B)
    (hcard : B.card ≤ A.card) : A = B :=
  finite_subset_eq_of_card_le A B hAB hcard

end PseudoArc
