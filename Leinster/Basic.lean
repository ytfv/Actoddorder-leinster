import Mathlib

/-!
# Basic definitions for Leinster groups

A finite group is Leinster when the sum of the orders of all its normal
subgroups is exactly twice its order.
-/

namespace Leinster

/-- The contribution of a subgroup to the normal-subgroup order sum. -/
noncomputable def normalSubgroupOrderTerm
    (G : Type*) [Group G] [Fintype G] (H : Subgroup G) : ℕ := by
  classical
  letI : Decidable H.Normal := Classical.propDecidable _
  exact if H.Normal then Nat.card H else 0

/-- The sum of the orders of all normal subgroups of a finite group. -/
noncomputable def normalSubgroupOrderSum
    (G : Type*) [Group G] [Fintype G] : ℕ := by
  classical
  letI : Fintype (Subgroup G) := Fintype.ofFinite (Subgroup G)
  exact ∑ H : Subgroup G, normalSubgroupOrderTerm G H

/-- The trivial subgroup is normal and contributes exactly one. -/
@[simp] theorem normalSubgroupOrderTerm_bot
    (G : Type*) [Group G] [Fintype G] :
    normalSubgroupOrderTerm G (⊥ : Subgroup G) = 1 := by
  classical
  simp [normalSubgroupOrderTerm]

/-- The whole group is normal and contributes exactly the order of the group. -/
@[simp] theorem normalSubgroupOrderTerm_top
    (G : Type*) [Group G] [Fintype G] :
    normalSubgroupOrderTerm G (⊤ : Subgroup G) = Fintype.card G := by
  classical
  simp [normalSubgroupOrderTerm]

/-- A finite group is Leinster if its normal-subgroup order sum is twice its order. -/
def IsLeinster
    (G : Type*) [Group G] [Fintype G] : Prop :=
  normalSubgroupOrderSum G = 2 * Fintype.card G

/-- The odd-order restriction in the conjecture. -/
def IsOddOrderLeinster
    (G : Type*) [Group G] [Fintype G] : Prop :=
  IsLeinster G ∧ Odd (Fintype.card G)

end Leinster
