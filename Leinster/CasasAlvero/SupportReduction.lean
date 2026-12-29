import Mathlib

/-!
# Casas–Alvero: the automatic witness at the translated root

These lemmas formalise the elementary support reduction: in centred normal
form, if the coefficient of x^i is zero, then the i-th Hasse derivative
already vanishes at the translated root 0. Thus only indices in the
coefficient support can impose a nonautomatic witness condition.
-/

namespace Leinster.CasasAlvero

open Polynomial

/-- The constant coefficient of the i-th Hasse derivative is the i-th
coefficient of the original polynomial. -/
theorem coeff_zero_hasseDeriv (K : Type*) [Field K]
    (P : Polynomial K) (i : ℕ) :
    (hasseDeriv i P).coeff 0 = P.coeff i := by
  rw [hasseDeriv_coeff]
  simp

/-- If the constant coefficient and the i-th coefficient vanish, then 0
is a common root of P and its i-th Hasse derivative. -/
theorem zero_is_common_hasse_root (K : Type*) [Field K]
    (P : Polynomial K) (i : ℕ)
    (h0 : P.coeff 0 = 0) (hi : P.coeff i = 0) :
    ∃ a : K, eval a P = 0 ∧ eval a (hasseDeriv i P) = 0 := by
  refine ⟨0, ?_, ?_⟩
  · simpa [coeff_zero_eq_eval_zero] using h0
  · rw [← coeff_zero_eq_eval_zero, coeff_zero_hasseDeriv]
    exact hi

end Leinster.CasasAlvero
