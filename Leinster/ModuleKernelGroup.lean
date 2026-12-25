import Mathlib
import Leinster.ModuleKernelArithmetic
import Mathlib.GroupTheory.SpecificGroups.Cyclic

/-!
# The mixed elementary-module semidirect product

The additive kernel is (ZMod 7)^2 × ZMod 13 × ZMod 19.  The automorphism
is multiplication by the integer 653 on the four coordinates.  This file
constructs the finite semidirect-product core; the normal-subgroup
classification and normal-sum calculation are developed separately.
-/

namespace Leinster

private theorem moduleKernel_scalar_action_cube
    {R : Type*} [CommRing R] (u x : R) (hu : u ^ 3 = 1) :
    u * (u * (u * x)) = x := by
  calc
    u * (u * (u * x)) = u ^ 3 * x := by ring
    _ = 1 * x := by rw [hu]
    _ = x := by ring

noncomputable section

abbrev ModuleKernelAdd :=
  (ZMod 7 × ZMod 7) × (ZMod 13 × ZMod 19)

abbrev ModuleKernelV := Multiplicative ModuleKernelAdd
abbrev ModuleKernelK := Multiplicative (ZMod 3)

/-- The scalar units on the four primary coordinates. -/
noncomputable def moduleKernelUnit7 : (ZMod 7)ˣ :=
  ZMod.unitOfCoprime 653 (by norm_num [Nat.Coprime])

noncomputable def moduleKernelUnit13 : (ZMod 13)ˣ :=
  ZMod.unitOfCoprime 653 (by norm_num [Nat.Coprime])

noncomputable def moduleKernelUnit19 : (ZMod 19)ˣ :=
  ZMod.unitOfCoprime 653 (by norm_num [Nat.Coprime])

/-- Multiplication by 653 on each primary coordinate. -/
noncomputable def moduleKernelScalarAddEquiv :
    ModuleKernelAdd ≃+ ModuleKernelAdd where
  toFun x :=
    (((moduleKernelUnit7 : ZMod 7) * x.1.1,
       (moduleKernelUnit7 : ZMod 7) * x.1.2),
      ((moduleKernelUnit13 : ZMod 13) * x.2.1,
       (moduleKernelUnit19 : ZMod 19) * x.2.2))
  invFun x :=
    (((moduleKernelUnit7⁻¹ : ZMod 7) * x.1.1,
       (moduleKernelUnit7⁻¹ : ZMod 7) * x.1.2),
      ((moduleKernelUnit13⁻¹ : ZMod 13) * x.2.1,
       (moduleKernelUnit19⁻¹ : ZMod 19) * x.2.2))
  left_inv x := by
    rcases x with ⟨⟨x₁, x₂⟩, ⟨y, z⟩⟩
    simp [mul_assoc]
  right_inv x := by
    rcases x with ⟨⟨x₁, x₂⟩, ⟨y, z⟩⟩
    simp [mul_assoc]
  map_add' x y := by
    ext <;> simp [mul_add]

/-- The corresponding multiplicative automorphism of the kernel group. -/
noncomputable def moduleKernelScalarAut : MulAut ModuleKernelV :=
  moduleKernelScalarAddEquiv.toMultiplicative

/-- The common scalar is of order dividing three on every coordinate. -/
theorem moduleKernelScalarAut_cube :
    moduleKernelScalarAut ^ 3 = 1 := by
  apply DFunLike.ext
  intro x
  apply (Equiv.injective Multiplicative.toAdd)
  change moduleKernelScalarAddEquiv
      (moduleKernelScalarAddEquiv
        (moduleKernelScalarAddEquiv x.toAdd)) = x.toAdd
  have h7 : (moduleKernelUnit7 : ZMod 7) ^ 3 = 1 := by
    simpa [moduleKernelUnit7, moduleKernel_common_scalar.1] using
      moduleKernel_scalar_cube.1
  have h13 : (moduleKernelUnit13 : ZMod 13) ^ 3 = 1 := by
    simpa [moduleKernelUnit13, moduleKernel_common_scalar.2.1] using
      moduleKernel_scalar_cube.2.1
  have h19 : (moduleKernelUnit19 : ZMod 19) ^ 3 = 1 := by
    simpa [moduleKernelUnit19, moduleKernel_common_scalar.2.2] using
      moduleKernel_scalar_cube.2.2
  rcases x.toAdd with ⟨⟨x₁, x₂⟩, ⟨y, z⟩⟩
  ext <;> simp only [moduleKernelScalarAddEquiv]
  · exact moduleKernel_scalar_action_cube _ _ h7
  · exact moduleKernel_scalar_action_cube _ _ h7
  · exact moduleKernel_scalar_action_cube _ _ h13
  · exact moduleKernel_scalar_action_cube _ _ h19

/-- The scalar automorphism is nontrivial. -/
theorem moduleKernelScalarAut_ne_one :
    moduleKernelScalarAut ≠ 1 := by
  intro h
  have h' := congrArg
    (fun f : MulAut ModuleKernelV =>
      (f (Multiplicative.ofAdd (((1 : ZMod 7), 0), (0, 0)))).toAdd) h
  have hval :
      (moduleKernelScalarAut
        (Multiplicative.ofAdd (((1 : ZMod 7), 0), (0, 0)))).toAdd =
        ((2, 0), (0, 0)) := by
    simp [moduleKernelScalarAut, moduleKernelScalarAddEquiv,
      moduleKernelUnit7, moduleKernelUnit13, moduleKernelUnit19,
      moduleKernel_common_scalar.1, moduleKernel_common_scalar.2.1,
      moduleKernel_common_scalar.2.2]
  have hcast : (2 : ZMod 7) = 1 := by
    have := congrArg (fun x : ModuleKernelAdd => x.1.1) h'
    simpa [hval] using this
  norm_num at hcast

/-- The scalar automorphism has exact order three. -/
theorem moduleKernelScalarAut_order :
    orderOf moduleKernelScalarAut = 3 := by
  have hdvd : orderOf moduleKernelScalarAut ∣ 3 :=
    orderOf_dvd_of_pow_eq_one moduleKernelScalarAut_cube
  have hne : orderOf moduleKernelScalarAut ≠ 1 := by
    intro h
    exact moduleKernelScalarAut_ne_one (orderOf_eq_one_iff.mp h)
  rcases (Nat.dvd_prime (by norm_num : Nat.Prime 3)).1 hdvd with h | h
  · exact (hne h).elim
  · exact h

/-- A chosen generator of the cyclic complement C3. -/
noncomputable def moduleKernelKGenerator : ModuleKernelK :=
  Classical.choose (IsCyclic.exists_generator (α := ModuleKernelK))

theorem moduleKernelKGenerator_generates :
    ∀ x : ModuleKernelK, x ∈ Subgroup.zpowers moduleKernelKGenerator :=
  Classical.choose_spec (IsCyclic.exists_generator (α := ModuleKernelK))

theorem moduleKernelKGenerator_order :
    orderOf moduleKernelKGenerator = 3 := by
  rw [orderOf_eq_card_of_forall_mem_zpowers moduleKernelKGenerator_generates]
  norm_num [ModuleKernelK]

/-- The cyclic complement acts through the order-three scalar automorphism. -/
noncomputable def moduleKernelAction : ModuleKernelK →* MulAut ModuleKernelV :=
  monoidHomOfForallMemZpowers moduleKernelKGenerator_generates
    (g' := moduleKernelScalarAut)
    (by rw [moduleKernelKGenerator_order, moduleKernelScalarAut_order])

theorem moduleKernelAction_apply_generator :
    moduleKernelAction moduleKernelKGenerator = moduleKernelScalarAut :=
  monoidHomOfForallMemZpowers_apply_gen
    moduleKernelKGenerator_generates
    (by rw [moduleKernelKGenerator_order, moduleKernelScalarAut_order])

/-- The concrete semidirect-product core of order 36,309. -/
abbrev ModuleKernelCore := ModuleKernelV ⋊[moduleKernelAction] ModuleKernelK

instance : Fintype ModuleKernelCore :=
  Fintype.ofEquiv (ModuleKernelV × ModuleKernelK)
    ((SemidirectProduct.equivProd :
      ModuleKernelCore ≃ ModuleKernelV × ModuleKernelK).symm)

/-- The mixed abelian kernel has order 7²·13·19 = 12,103. -/
theorem moduleKernelV_card : Fintype.card ModuleKernelV = 12103 := by
  rw [Fintype.card_congr (Multiplicative.toAdd : ModuleKernelV ≃ ModuleKernelAdd)]
  norm_num [ModuleKernelAdd, Fintype.card_prod]

/-- The semidirect-product core has order 3·7²·13·19 = 36,309. -/
theorem moduleKernelCore_card : Fintype.card ModuleKernelCore = 36309 := by
  rw [Fintype.card_congr (SemidirectProduct.equivProd :
    ModuleKernelCore ≃ ModuleKernelV × ModuleKernelK)]
  rw [Fintype.card_prod, moduleKernelV_card]
  norm_num [ModuleKernelK]

end

end Leinster
