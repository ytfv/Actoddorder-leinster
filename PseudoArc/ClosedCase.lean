import Mathlib

/-!
# Closed periodic case: finite stabilizer reduction

This file formalizes the finite-group part of the proposed closed-periodic
argument. It deliberately does not assume or assert the missing geometric
facts about central letters, lifted tracks, or tree centres.
-/

namespace PseudoArc

theorem finite_subset_eq_of_card_le
    {α : Type*} [DecidableEq α] (A B : Finset α)
    (hAB : A ⊆ B) (hcard : B.card ≤ A.card) : A = B :=
  Finset.eq_of_subset_of_card_le hAB hcard

/-- If all pairwise relative differences of elements of S lie in H, then
S has at most the cardinality of H. -/
theorem card_le_card_of_pairwise_relative_mem
    {G : Type*} [Group G] [Fintype G]
    (S : Finset G) (H : Subgroup G)
    (hS : S.Nonempty)
    (hpair : ∀ g ∈ S, ∀ f ∈ S, f⁻¹ * g ∈ H) :
    S.card ≤ Nat.card H := by
  classical
  letI : Fintype H := Fintype.ofFinite H
  obtain ⟨f₀, hf₀⟩ := hS
  let φ : S → H := fun g =>
    ⟨f₀⁻¹ * (g : G), hpair g g.property f₀ hf₀⟩
  have hφ : Function.Injective φ := by
    intro a b hab
    apply Subtype.ext
    have hv := congrArg (fun x : H => (x : G)) hab
    exact mul_left_cancel hv
  have hcard := Fintype.card_le_of_injective φ hφ
  calc
    S.card = Fintype.card S := by simp
    _ ≤ Fintype.card H := hcard
    _ = Nat.card H := by simp

/-- A subgroup occupying at least half the ambient finite group has index
at most two. -/
theorem subgroup_index_le_two_of_card_bound
    {G : Type*} [Group G] [Fintype G]
    (H : Subgroup G)
    (hbound : Fintype.card G ≤ 2 * Nat.card H) :
    H.index ≤ 2 := by
  have hmul : Nat.card H * H.index = Nat.card G := H.card_mul_index
  haveI : Nonempty H := ⟨⟨1, one_mem H⟩⟩
  have hpos : 0 < Nat.card H := by
    have hcardpos : 1 ≤ Nat.card H := Nat.card_pos
    omega
  have hbound' : Nat.card G ≤ 2 * Nat.card H := by
    simpa only [Nat.card_eq_fintype_card] using hbound
  have hmul_le : Nat.card H * H.index ≤ Nat.card H * 2 := by
    calc
      Nat.card H * H.index = Nat.card G := hmul
      _ ≤ 2 * Nat.card H := hbound'
      _ = Nat.card H * 2 := by omega
  exact Nat.le_of_mul_le_mul_left hmul_le hpos

/-- Pairwise relative translates lying in H, together with a half-sized
walker set, force H to have index at most two. -/
theorem subgroup_index_le_two_of_pairwise_relative_mem
    {G : Type*} [Group G] [Fintype G]
    (S : Finset G) (H : Subgroup G)
    (hS : S.Nonempty)
    (hpair : ∀ g ∈ S, ∀ f ∈ S, f⁻¹ * g ∈ H)
    (hhalf : Fintype.card G ≤ 2 * S.card) :
    H.index ≤ 2 := by
  have hSsmall := card_le_card_of_pairwise_relative_mem S H hS hpair
  have hbound : Fintype.card G ≤ 2 * Nat.card H := by omega
  exact subgroup_index_le_two_of_card_bound H hbound

/-- The closed-periodic counting conclusion, isolated from the geometric
claim that the tree stabilizer has order at most two. -/
theorem closed_periodic_group_card_le_four
    {G : Type*} [Group G] [Fintype G]
    (S : Finset G) (H : Subgroup G)
    (hS : S.Nonempty)
    (hpair : ∀ g ∈ S, ∀ f ∈ S, f⁻¹ * g ∈ H)
    (hH : Nat.card H ≤ 2)
    (hhalf : Fintype.card G ≤ 2 * S.card) :
    Fintype.card G ≤ 4 := by
  have hSsmall := card_le_card_of_pairwise_relative_mem S H hS hpair
  have hS2 : S.card ≤ 2 := hSsmall.trans hH
  omega

theorem nested_finite_images_equal
    {α : Type*} [DecidableEq α]
    (A B : Finset α) (hAB : A ⊆ B)
    (hcard : B.card ≤ A.card) : A = B :=
  finite_subset_eq_of_card_le A B hAB hcard

end PseudoArc
