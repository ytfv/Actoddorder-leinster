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



/-- Pulling a normal subgroup back along a group homomorphism preserves
normality. -/
private theorem normal_comap
    {G H : Type*} [Group G] [Group H]
    (f : G →* H) (N : Subgroup H) (hN : N.Normal) :
    (Subgroup.comap f N).Normal := by
  constructor
  intro x hx g
  change f x ∈ N at hx
  change f (g * x * g⁻¹) ∈ N
  have h := hN.conj_mem (f x) hx (f g)
  simpa using h

/-- The equivalence on subgroups induced by a group equivalence, written
using preimages so normality is immediate. -/
private def subgroupComapEquiv
    {G H : Type*} [Group G] [Group H]
    (e : G ≃* H) (M : Subgroup H) :
    M ≃ Subgroup.comap e.toMonoidHom M where
  toFun := fun y : M =>
    (⟨e.symm y.1, by
      change e (e.symm y.1) ∈ M
      simpa using y.2⟩ : Subgroup.comap e.toMonoidHom M)
  invFun := fun x : Subgroup.comap e.toMonoidHom M =>
    (⟨e x.1, x.2⟩ : M)
  left_inv y := by
    apply Subtype.ext
    simp
  right_inv x := by
    apply Subtype.ext
    simp

/-- Normal subgroups correspond under a group equivalence. -/
private def normalSubgroupEquiv
    {G H : Type*} [Group G] [Group H]
    (e : G ≃* H) :
    {N : Subgroup G // N.Normal} ≃ {M : Subgroup H // M.Normal} where
  toFun N :=
    (⟨Subgroup.comap e.symm.toMonoidHom N.1,
      normal_comap e.symm.toMonoidHom N.1 N.2⟩ :
      {M : Subgroup H // M.Normal})
  invFun M :=
    (⟨Subgroup.comap e.toMonoidHom M.1,
      normal_comap e.toMonoidHom M.1 M.2⟩ :
      {N : Subgroup G // N.Normal})
  left_inv N := by
    apply Subtype.ext
    ext x
    simp [Subgroup.mem_comap]
  right_inv M := by
    apply Subtype.ext
    ext y
    simp [Subgroup.mem_comap]

/-- The normal-subgroup order sum is invariant under group isomorphism. -/
theorem normalSubgroupOrderSum_congr
    {G H : Type*} [Group G] [Group H] [Fintype G] [Fintype H]
    (e : G ≃* H) :
    normalSubgroupOrderSum G = normalSubgroupOrderSum H := by
  classical
  let E := normalSubgroupEquiv e
  letI : Fintype {N : Subgroup G // N.Normal} := Fintype.ofFinite _
  letI : Fintype {M : Subgroup H // M.Normal} := Fintype.ofFinite _
  unfold normalSubgroupOrderSum
  calc
    (∑ N : {N : Subgroup G // N.Normal}, Nat.card N.1) =
        ∑ M : {M : Subgroup H // M.Normal}, Nat.card (E.symm M).1 := by
          exact Fintype.sum_equiv E _ _ (by intro N; simp [E])
    _ = ∑ M : {M : Subgroup H // M.Normal}, Nat.card M.1 := by
          apply Fintype.sum_congr
          intro M
          exact (Nat.card_congr (subgroupComapEquiv e M.1)).symm


end Leinster
