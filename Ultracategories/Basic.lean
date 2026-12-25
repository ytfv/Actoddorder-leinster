import Mathlib

/-!
# Elementary retract lemmas for the ultracategory project

This is only the first formalisation foothold. It does not formalise
Grothendieck topoi, points, virtual ultracategories, or Theorems A--C.
-/

namespace Ultracategories

universe u v

/-- A type A is a retract of B when there are maps A → B → A
whose composite is the identity on A. -/
structure TypeRetract (A : Type u) (B : Type v) where
  toFun : A → B
  invFun : B → A
  left_inv : Function.LeftInverse invFun toFun

/-- The forward map of a split retract is injective. -/
theorem TypeRetract.injective {A : Type u} {B : Type v}
    (r : TypeRetract A B) : Function.Injective r.toFun := by
  intro x y hxy
  calc
    x = r.invFun (r.toFun x) := (r.left_inv x).symm
    _ = r.invFun (r.toFun y) := congrArg r.invFun hxy
    _ = y := r.left_inv y

/-- A left inverse is enough to prove injectivity. -/
theorem leftInverse_injective {A : Type u} {B : Type v}
    {f : A → B} {g : B → A}
    (h : Function.LeftInverse g f) : Function.Injective f := by
  intro x y hxy
  calc
    x = g (f x) := (h x).symm
    _ = g (f y) := congrArg g hxy
    _ = y := h y

end Ultracategories
