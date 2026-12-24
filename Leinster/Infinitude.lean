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
    @IsOddOrderLeinster (Fin n) inst inferInstance ∧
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

end Leinster
