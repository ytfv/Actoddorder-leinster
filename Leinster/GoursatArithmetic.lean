import Mathlib

/-!
# The local Goursat obstruction at the shared prime 7

In the candidate direct product, the only possible common quotient has order
dividing 7.  Conjugation by the complement acts on the C_7-coordinate by 2.
Normality forces the induced map to a Goursat quotient to be invariant under
this action.  This lemma formalises the resulting elementary obstruction.
-/

namespace Leinster

/-- An additive homomorphism out of C_7 fixed by doubling is trivial. -/
theorem zmod7_addHom_fixed_by_double_is_zero
    {A : Type*} [AddGroup A] (f : ZMod 7 →+ A)
    (h : ∀ x : ZMod 7, f ((2 : ZMod 7) * x) = f x) :
    ∀ x, f x = 0 := by
  intro x
  have hx : f (x + x) = f x := by
    calc
      f (x + x) = f ((2 : ZMod 7) * x) := by congr 1 <;> ring
      _ = f x := h x
  rw [map_add] at hx
  have hx' : f x + f x = f x + 0 := by simpa using hx
  exact add_left_cancel hx'

/-- The candidate factors have exactly one common prime factor. -/
theorem candidate_order_gcd :
    Nat.gcd (7 * 13 * 19 * 27) 833 = 7 := by
  norm_num

end Leinster
