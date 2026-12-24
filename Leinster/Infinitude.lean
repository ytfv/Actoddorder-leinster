import Mathlib
import Leinster.Basic

/-!
# The infinitude target

We encode a finite group of order n on the canonical carrier Fin n.
Transport along an equivalence shows that this loses no finite groups.
This file states the conjecture as a proposition; it deliberately does not
introduce an axiom or use sorry to pretend the conjecture is proved.
-/

namespace Leinster

/-- There is a nonabelian odd-order Leinster group of order n. -/
def HasOddOrderNonabelianLeinster (n : ℕ) : Prop :=
  ∃ inst : Group (Fin n),
    letI : Group (Fin n) := inst
    IsOddOrderLeinster (Fin n) ∧
      ∃ x y : Fin n, x * y ≠ y * x

/-- The desired infinitude statement: infinitely many distinct orders occur. -/
def InfinitelyManyOddOrderNonabelianLeinsterGroups : Prop :=
  Set.Infinite { n : ℕ | HasOddOrderNonabelianLeinster n }

/-- A useful unpacking lemma for the target predicate. -/
theorem has_odd_order_nonabelian_leinster_iff (n : ℕ) :
    HasOddOrderNonabelianLeinster n ↔
      ∃ inst : Group (Fin n),
        letI : Group (Fin n) := inst
        @IsOddOrderLeinster (Fin n) inst inferInstance ∧
          ∃ x y : Fin n, x * y ≠ y * x := by
  rfl

/--
A strictly increasing family of odd-order nonabelian Leinster groups
immediately proves the infinitude target.  This isolates the final
packaging step: the remaining mathematical work is to construct such a
family and prove each member has the required normal-subgroup sum.
-/
theorem infinitelyMany_of_strictMono_family
    (f : ℕ → ℕ) (hf : StrictMono f)
    (hfamily : ∀ k, HasOddOrderNonabelianLeinster (f k)) :
    InfinitelyManyOddOrderNonabelianLeinsterGroups := by
  change Set.Infinite { n : ℕ | HasOddOrderNonabelianLeinster n }
  have hsubset : Set.range f ⊆ { n : ℕ | HasOddOrderNonabelianLeinster n } := by
    intro n hn
    change ∃ k, f k = n at hn
    rcases hn with ⟨k, rfl⟩
    exact hfamily k
  have hrange : (Set.range f).Infinite :=
    Set.infinite_range_of_injective hf.injective
  exact Set.Infinite.mono hsubset hrange


end Leinster
