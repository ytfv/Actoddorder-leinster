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
  exact if H.Normal then Nat.card H else 0

/-- The sum of the orders of all normal subgroups of a finite group. -/
noncomputable def normalSubgroupOrderSum
    (G : Type*) [Group G] [Fintype G] : ℕ := by
  classical
  letI : Fintype {H : Subgroup G // H.Normal} := Fintype.ofFinite _
  exact ∑ H : {H : Subgroup G // H.Normal}, Nat.card H.1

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

/-- Normal-subgroup order sums are invariant under group isomorphism. -/
theorem normalSubgroupOrderSum_congr
    {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]
    (e : G ≃* H) :
    normalSubgroupOrderSum G = normalSubgroupOrderSum H := by
  classical
  let E : {N : Subgroup G // N.Normal} ≃ {M : Subgroup H // M.Normal} where
    toFun N := ⟨N.1.map (e : G →* H), (e.normal_map_iff).2 N.2⟩
    invFun M := ⟨M.1.map (e.symm : H →* G), (e.symm.normal_map_iff).2 M.2⟩
    left_inv N := by
      apply Subtype.ext
      simp [Subgroup.map_map]
    right_inv M := by
      apply Subtype.ext
      simp [Subgroup.map_map]
  calc
    normalSubgroupOrderSum G =
        ∑ N : {N : Subgroup G // N.Normal}, Nat.card N.1 := rfl
    _ = ∑ M : {M : Subgroup H // M.Normal}, Nat.card M.1 := by
      exact Fintype.sum_equiv E
        (fun N => Nat.card N.1) (fun M => Nat.card M.1)
        (by
          intro N
          exact Nat.card_congr (e.subgroupMap N.1).toEquiv)

end Leinster
