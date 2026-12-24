import Mathlib
import Leinster.CyclicSquarePellAction

/-!
# Semidirect-product cores from the Pell family

For each nontrivial Pell parameter r^2+r+1=3s^2, multiplication by r
defines an automorphism of C_(s^2) of exact order three.  We use it to
build the nonabelian odd-order core C_(s^2) ⋊ C_3.

This file formalises the group and its order.  The normal-subgroup sum
and the final cyclic correction equation are separate obligations.
-/

namespace Leinster

/-- The cyclic kernel of the Pell core. -/
abbrev CyclicSquarePellV (n : ℕ) :=
  Multiplicative (ZMod (cyclicSquarePellModulus n))

/-- The cyclic complement of order three. -/
abbrev CyclicSquarePellK :=
  Multiplicative (ZMod 3)

/-- Multiplication by the Pell scalar as an additive equivalence. -/
noncomputable def cyclicSquarePellScalarAddEquiv (n : ℕ) :
    ZMod (cyclicSquarePellModulus n) ≃+ ZMod (cyclicSquarePellModulus n) where
  toFun x := (cyclicSquarePellScalarUnit n : ZMod (cyclicSquarePellModulus n)) * x
  invFun x := ((cyclicSquarePellScalarUnit n)⁻¹ : (ZMod (cyclicSquarePellModulus n))ˣ) * x
  left_inv x := by simp [mul_assoc]
  right_inv x := by simp [mul_assoc]
  map_add' x y := by simp [mul_add]

/-- The corresponding multiplicative automorphism of the cyclic kernel. -/
noncomputable def cyclicSquarePellScalarAut (n : ℕ) :
    MulAut (CyclicSquarePellV n) :=
  (cyclicSquarePellScalarAddEquiv n).toMultiplicative

/-- The Pell scalar automorphism has cube one. -/
theorem cyclicSquarePellScalarAut_cube (n : ℕ) :
    cyclicSquarePellScalarAut n ^ 3 = 1 := by
  ext x
  change Multiplicative.ofAdd
    (cyclicSquarePellScalarAddEquiv n
      (cyclicSquarePellScalarAddEquiv n
        (cyclicSquarePellScalarAddEquiv n x.toAdd))) =
    Multiplicative.ofAdd x.toAdd
  congr 1
  have hunit : cyclicSquarePellScalarUnit n ^ 3 = 1 :=
    cyclicSquarePellScalarUnit_cube n
  simp only [cyclicSquarePellScalarAddEquiv]
  rw [← mul_assoc, ← mul_assoc, ← Units.val_mul, ← Units.val_mul]
  rw [show (cyclicSquarePellScalarUnit n :
      ZMod (cyclicSquarePellModulus n)) ^ 3 = 1 by
    simpa using congrArg
      (fun u : (ZMod (cyclicSquarePellModulus n))ˣ =>
        (u : ZMod (cyclicSquarePellModulus n))) hunit]
  simp

/-- The Pell scalar automorphism is nontrivial. -/
theorem cyclicSquarePellScalarAut_ne_one (n : ℕ) :
    cyclicSquarePellScalarAut n ≠ 1 := by
  intro h
  have h' := congrArg
    (fun f : MulAut (CyclicSquarePellV n) =>
      (f (Multiplicative.ofAdd
        (1 : ZMod (cyclicSquarePellModulus n)))).toAdd) h
  have hval :
      (cyclicSquarePellScalarAut n
        (Multiplicative.ofAdd
          (1 : ZMod (cyclicSquarePellModulus n)))).toAdd =
        (cyclicSquarePellRPos n : ZMod (cyclicSquarePellModulus n)) := by
    simp [cyclicSquarePellScalarAut, cyclicSquarePellScalarAddEquiv,
      cyclicSquarePellScalarUnit]
  rw [hval] at h'
  have hcast :
      (cyclicSquarePellRPos n : ZMod (cyclicSquarePellModulus n)) = 1 := by
    simpa using h'
  apply cyclicSquarePellScalarUnit_ne_one n
  apply Units.ext
  exact hcast

/-- The Pell scalar automorphism has exact order three. -/
theorem cyclicSquarePellScalarAut_order (n : ℕ) :
    orderOf (cyclicSquarePellScalarAut n) = 3 := by
  have hdvd : orderOf (cyclicSquarePellScalarAut n) ∣ 3 :=
    orderOf_dvd_of_pow_eq_one (cyclicSquarePellScalarAut_cube n)
  have hne : orderOf (cyclicSquarePellScalarAut n) ≠ 1 := by
    intro h
    exact cyclicSquarePellScalarAut_ne_one n (orderOf_eq_one_iff.mp h)
  rcases (Nat.dvd_prime (by norm_num : Nat.Prime 3)).1 hdvd with h | h
  · exact (hne h).elim
  · exact h

/-- A chosen generator of the cyclic complement. -/
noncomputable def cyclicSquarePellKGenerator : CyclicSquarePellK :=
  Classical.choose (IsCyclic.exists_generator (α := CyclicSquarePellK))

/-- The chosen element generates the complement. -/
theorem cyclicSquarePellKGenerator_generates :
    ∀ x : CyclicSquarePellK,
      x ∈ Subgroup.zpowers cyclicSquarePellKGenerator :=
  Classical.choose_spec (IsCyclic.exists_generator CyclicSquarePellK)

/-- The chosen complement generator has order three. -/
theorem cyclicSquarePellKGenerator_order :
    orderOf cyclicSquarePellKGenerator = 3 := by
  rw [orderOf_eq_card_of_forall_mem_zpowers
    cyclicSquarePellKGenerator_generates]
  norm_num [CyclicSquarePellK]

/-- The scalar automorphism order divides the complement generator order. -/
theorem cyclicSquarePellScalarAut_order_dvd_generator (n : ℕ) :
    orderOf (cyclicSquarePellScalarAut n) ∣
      orderOf cyclicSquarePellKGenerator := by
  rw [cyclicSquarePellKGenerator_order,
    cyclicSquarePellScalarAut_order]
  norm_num

/-- The order-three action defining the Pell semidirect product. -/
noncomputable def cyclicSquarePellAction (n : ℕ) :
    CyclicSquarePellK →* MulAut (CyclicSquarePellV n) :=
  monoidHomOfForallMemZpowers cyclicSquarePellKGenerator_generates
    (g' := cyclicSquarePellScalarAut n)
    (cyclicSquarePellScalarAut_order_dvd_generator n)

/-- The complement generator acts by the Pell scalar automorphism. -/
theorem cyclicSquarePellAction_apply_generator (n : ℕ) :
    cyclicSquarePellAction n cyclicSquarePellKGenerator =
      cyclicSquarePellScalarAut n := by
  exact monoidHomOfForallMemZpowers_apply_gen
    cyclicSquarePellKGenerator_generates
    (cyclicSquarePellScalarAut_order_dvd_generator n)

/-- The nonabelian semidirect-product core associated to a Pell parameter. -/
abbrev CyclicSquarePellCore (n : ℕ) :=
  CyclicSquarePellV n ⋊[cyclicSquarePellAction n] CyclicSquarePellK

/-- The order of the Pell core is three times the square parameter. -/
theorem cyclicSquarePellCore_card (n : ℕ) :
    Fintype.card (CyclicSquarePellCore n) =
      3 * cyclicSquarePellModulus n := by
  simp [CyclicSquarePellCore, CyclicSquarePellV,
    CyclicSquarePellK, Fintype.card_prod]

/-- The Pell core has odd order. -/
theorem cyclicSquarePellCore_odd (n : ℕ) :
    Odd (Fintype.card (CyclicSquarePellCore n)) := by
  rw [cyclicSquarePellCore_card, cyclicSquarePellModulus]
  exact Odd.mul (by norm_num) (Odd.pow (cyclicSquarePellS_odd (n + 1)))

/-- The Pell core is nonabelian. -/
theorem cyclicSquarePellCore_nonabelian (n : ℕ) :
    ∃ x y : CyclicSquarePellCore n, x * y ≠ y * x := by
  by_contra h
  push_neg at h
  have hfix : ∀ v : CyclicSquarePellV n,
      cyclicSquarePellAction n cyclicSquarePellKGenerator v = v := by
    intro v
    have heq :=
      h (SemidirectProduct.inr cyclicSquarePellKGenerator)
        (SemidirectProduct.inl v)
    have hleft := congrArg SemidirectProduct.left heq
    simpa [SemidirectProduct.mul_left] using hleft
  have hAut :
      cyclicSquarePellAction n cyclicSquarePellKGenerator = 1 := by
    ext v
    exact hfix v
  rw [cyclicSquarePellAction_apply_generator] at hAut
  exact cyclicSquarePellScalarAut_ne_one n hAut

end Leinster
