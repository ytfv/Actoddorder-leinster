import Mathlib

/-!
# Standard Leinster groups (all subgroups)

The standard Leinster condition sums the orders of all subgroups, not
only normal subgroups. The older development in namespace Leinster
uses the normal-subgroup sum; that is a different invariant and cannot
by itself certify a standard Leinster group.

This namespace deliberately keeps the standard definition separate until
the existing normal-subgroup arguments have been rebuilt for all subgroups.
-/

namespace Leinster.Standard

/-- Sum of the orders of every subgroup of a finite group. -/
noncomputable def subgroupOrderSum
    (G : Type*) [Group G] [Fintype G] : ℕ := by
  classical
  letI : Fintype (Subgroup G) := Fintype.ofFinite _
  exact ∑ H : Subgroup G, Nat.card H

/-- Standard Leinster condition: the sum ranges over all subgroups. -/
def IsLeinster
    (G : Type*) [Group G] [Fintype G] : Prop :=
  subgroupOrderSum G = 2 * Fintype.card G

/-- Standard odd-order Leinster condition. -/
def IsOddOrderLeinster
    (G : Type*) [Group G] [Fintype G] : Prop :=
  IsLeinster G ∧ Odd (Fintype.card G)

/-- There is a nonabelian standard odd-order Leinster group of order n. -/
def HasOddOrderNonabelianLeinster (n : ℕ) : Prop :=
  ∃ (G : Type) (instG : Group G) (instF : Fintype G),
    letI : Group G := instG
    letI : Fintype G := instF
    Fintype.card G = n ∧ IsOddOrderLeinster G ∧
      ∃ x y : G, x * y ≠ y * x

/-- The actual infinitude target, with the standard all-subgroups definition. -/
def InfinitelyManyOddOrderNonabelianLeinsterGroups : Prop :=
  Set.Infinite {n : ℕ | HasOddOrderNonabelianLeinster n}

/-- A strictly increasing family of standard examples proves infinitude. -/
theorem infinitelyMany_of_strictMono_family
    (f : ℕ → ℕ) (hf : StrictMono f)
    (hfamily : ∀ k, HasOddOrderNonabelianLeinster (f k)) :
    InfinitelyManyOddOrderNonabelianLeinsterGroups := by
  change Set.Infinite {n : ℕ | HasOddOrderNonabelianLeinster n}
  have hsub : Set.range f ⊆
      {n : ℕ | HasOddOrderNonabelianLeinster n} := by
    intro n hn
    rcases Set.mem_range.mp hn with ⟨k, hk⟩
    subst n
    exact hfamily k
  have hrange : (Set.range f).Infinite :=
    Set.infinite_range_of_injective hf.injective
  exact Set.Infinite.mono hsub hrange

end Leinster.Standard
