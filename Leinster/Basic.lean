import Mathlib

/-!
# Basic definitions for Leinster groups

A finite group is Leinster when the sum of the orders of all its normal
subgroups is exactly twice its order.
-/

namespace Leinster

/-- The sum of the orders of all normal subgroups of a finite group. -/
noncomputable def normalSubgroupOrderSum
    (G : Type*) [Group G] [Fintype G] : ℕ := by
  classical
  letI : Fintype (Subgroup G) := Fintype.ofFinite (Subgroup G)
  exact ∑ H : Subgroup G, if H.Normal then Nat.card H else 0

/-- A finite group is Leinster if its normal-subgroup order sum is twice its order. -/
def IsLeinster
    (G : Type*) [Group G] [Fintype G] : Prop :=
  normalSubgroupOrderSum G = 2 * Fintype.card G

/-- The odd-order restriction in the conjecture. -/
def IsOddOrderLeinster
    (G : Type*) [Group G] [Fintype G] : Prop :=
  IsLeinster G ∧ Odd (Fintype.card G)

end Leinster
