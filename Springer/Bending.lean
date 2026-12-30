import Mathlib

/-! The elementary trace variation step in bending centralizer amalgams.
This does not assert that the requisite splitting exists. -/

namespace Springer.Bending
open Matrix Polynomial

/-- The nonzero leading coefficient survives clearing the denominator. -/
lemma quartic_ne_zero (a b c s : ℂ) (ha : a ≠ 0) :
    (C a * X^4 + C (c-s) * X^2 + C b : ℂ[X]) ≠ 0 := by
  intro he
  have hc := congrArg (fun p : ℂ[X] => p.coeff 4) he
  apply ha
  simpa [Polynomial.coeff_add, Polynomial.coeff_C_mul,
    Polynomial.coeff_X_pow, Polynomial.coeff_C, sub_mul, Polynomial.coeff_sub] using hc

/-- A nonconstant trace Laurent polynomial cannot take only two prescribed
values at all nonzero complex parameters. -/
theorem trace_variation (a b c s t : ℂ) (ha : a ≠ 0) :
    ∃ z : ℂ, z ≠ 0 ∧
      c + a*z^2 + b/z^2 ≠ s ∧ c + a*z^2 + b/z^2 ≠ t := by
  by_contra! h
  let p : ℂ[X] := C a * X^4 + C (c-s) * X^2 + C b
  let q : ℂ[X] := C a * X^4 + C (c-t) * X^2 + C b
  let P : ℂ[X] := X * p * q
  have hp : p ≠ 0 := quartic_ne_zero a b c s ha
  have hq : q ≠ 0 := quartic_ne_zero a b c t ha
  have hP : P ≠ 0 := mul_ne_zero (mul_ne_zero X_ne_zero hp) hq
  have roots : ∀ z : ℂ, P.IsRoot z := by
    intro z
    by_cases hz : z = 0
    · simp [P, Polynomial.IsRoot, hz]
    · by_cases hs : c + a*z^2 + b/z^2 = s
      · have zz : z^2 ≠ 0 := pow_ne_zero 2 hz
        have e := hs
        field_simp [zz] at e
        have he : a*z^4+(c-s)*z^2+b = 0 := by
          linear_combination e
        have ep : p.eval z = 0 := by simpa [p] using he
        simp [P, Polynomial.IsRoot, ep]
      · have ht := h z hz hs
        have zz : z^2 ≠ 0 := pow_ne_zero 2 hz
        have e := ht
        field_simp [zz] at e
        have he : a*z^4+(c-t)*z^2+b = 0 := by
          linear_combination e
        have eq : q.eval z = 0 := by simpa [q] using he
        simp [P, Polynomial.IsRoot, eq]
  apply hP
  apply Polynomial.eq_zero_of_infinite_isRoot
  exact Set.infinite_univ.mono (fun z _ => roots z)

noncomputable def bend (z : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![z, 0; 0, z⁻¹]

/-- Exact coefficient of the two-letter bending word. -/
lemma bend_trace (A B : Matrix (Fin 2) (Fin 2) ℂ) (z : ℂ) (hz : z ≠ 0) :
    (A * bend z * B * bend z⁻¹).trace =
      A 0 0 * B 0 0 + A 1 1 * B 1 1 +
      A 1 0 * B 0 1 * z^2 + (A 0 1 * B 1 0) / z^2 := by
  simp [bend, Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two]
  field_simp
  ring

/-- For a two-letter normal form with nonzero mixing coefficient, varying
the diagonal bending parameter avoids any two prescribed trace values. -/
theorem two_letter_variation (A B : Matrix (Fin 2) (Fin 2) ℂ)
    (s t : ℂ) (hA : A 1 0 ≠ 0) (hB : B 0 1 ≠ 0) :
    ∃ z : ℂ, z ≠ 0 ∧ (A * bend z * B * bend z⁻¹).trace ≠ s ∧
      (A * bend z * B * bend z⁻¹).trace ≠ t := by
  obtain ⟨z, hz, hs, ht⟩ := trace_variation
    (A 1 0 * B 0 1) (A 0 1 * B 1 0)
    (A 0 0 * B 0 0 + A 1 1 * B 1 1) s t (mul_ne_zero hA hB)
  refine ⟨z, hz, ?_, ?_⟩
  · rw [bend_trace A B z hz]
    exact hs
  · rw [bend_trace A B z hz]
    exact ht

#print axioms two_letter_variation
end Springer.Bending
