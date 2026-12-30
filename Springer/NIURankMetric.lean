import Mathlib

/-! Rational rank-metric consequences of the absence of nonidentity
trace-two elements. These are standalone and do not assume the unresolved
Springer quotient theorem. -/

namespace Springer.NIURankMetric
open Matrix

abbrev S := Matrix.SpecialLinearGroup (Fin 2) ℚ

lemma determinant_entries (g : S) :
    g 0 0 * g 1 1 - g 0 1 * g 1 0 = 1 := by
  simpa only [Matrix.det_fin_two] using g.property

theorem det_sub_identity (g : S) :
    (g.val - 1).det = 2 - g.val.trace := by
  simp [Matrix.det_fin_two, Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  linear_combination determinant_entries g

theorem det_identity_sub (g : S) :
    (1 - g.val).det = 2 - g.val.trace := by
  simp [Matrix.det_fin_two, Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  linear_combination determinant_entries g

/-- A determinant-one rational matrix fixing a nonzero vector has trace two. -/
theorem trace_two_of_fixed_vector (g : S) (v : Fin 2 → ℚ)
    (hv : v ≠ 0) (hfix : g.val *ᵥ v = v) : g.val.trace = 2 := by
  have e0 := congrFun hfix 0
  have e1 := congrFun hfix 1
  simp only [Matrix.mulVec, dotProduct, Fin.sum_univ_two] at e0 e1
  have d := determinant_entries g
  have hx : (g 0 0 + g 1 1 - 2) * v 0 = 0 := by
    linear_combination -(g 1 1 - 1) * e0 + g 0 1 * e1 + v 0 * d
  have hy : (g 0 0 + g 1 1 - 2) * v 1 = 0 := by
    linear_combination g 1 0 * e0 - (g 0 0 - 1) * e1 + v 1 * d
  have hz : g 0 0 + g 1 1 - 2 = 0 := by
    by_cases h0 : v 0 = 0
    · have h1 : v 1 ≠ 0 := by
        intro h1
        apply hv
        funext i
        fin_cases i
        · exact h0
        · exact h1
      exact (mul_eq_zero.mp hy).resolve_right h1
    · exact (mul_eq_zero.mp hx).resolve_right h0
  simp [Matrix.trace, Matrix.diag, Fin.sum_univ_two]
  linarith

/-- Absence of nonidentity trace-two elements implies a free action on
nonzero rational vectors. -/
theorem orbit_injective (H : Subgroup S)
    (hNIU : ∀ g ∈ H, g.val.trace = 2 → g = 1)
    (v : Fin 2 → ℚ) (hv : v ≠ 0) :
    Function.Injective (fun g : H => g.val.val *ᵥ v) := by
  intro a b hab
  change a.val.val *ᵥ v = b.val.val *ᵥ v at hab
  have hfix : (a.val⁻¹ * b.val).val *ᵥ v = v := by
    calc
      _ = (a.val⁻¹).val *ᵥ (b.val.val *ᵥ v) := by
        rw [Matrix.mulVec_mulVec, Matrix.SpecialLinearGroup.coe_mul]
      _ = (a.val⁻¹).val *ᵥ (a.val.val *ᵥ v) :=
        congrArg (fun u : Fin 2 → ℚ => (a.val⁻¹).val *ᵥ u) hab.symm
      _ = v := by
        rw [Matrix.mulVec_mulVec, ← Matrix.SpecialLinearGroup.coe_mul, inv_mul_cancel]
        exact Matrix.one_mulVec v
  have hmem : a.val⁻¹ * b.val ∈ H := H.mul_mem (H.inv_mem a.property) b.property
  have he := hNIU _ hmem (trace_two_of_fixed_vector _ v hv hfix)
  apply Subtype.ext
  have e := congrArg (fun z : S => a.val * z) he
  simpa [← mul_assoc] using e.symm

/-- The determinant of a difference depends only on the trace of the
relative group element. -/
theorem det_difference (a b : S) :
    (a.val - b.val).det = 2 - (a⁻¹ * b).val.trace := by
  have hm : a.val - b.val = a.val * (1 - (a⁻¹ * b).val) := by
    rw [mul_sub, mul_one, ← Matrix.SpecialLinearGroup.coe_mul, mul_inv_cancel_left]
  rw [hm, Matrix.det_mul, a.property, one_mul, det_identity_sub]

/-- Distinct matrices of a NIU subgroup differ by an invertible matrix,
the rank-distance-two separation condition. -/
theorem det_difference_ne_zero (H : Subgroup S)
    (hNIU : ∀ g ∈ H, g.val.trace = 2 → g = 1)
    {a b : S} (ha : a ∈ H) (hb : b ∈ H) (hab : a ≠ b) :
    (a.val - b.val).det ≠ 0 := by
  intro hz
  have ht : (a⁻¹ * b).val.trace = 2 := by
    rw [det_difference] at hz
    linarith
  have he := hNIU _ (H.mul_mem (H.inv_mem ha) hb) ht
  have e := congrArg (fun z : S => a * z) he
  apply hab
  simpa [← mul_assoc] using e.symm

/-- A nonzero determinant on a rational grid of common denominator D
has absolute value at least 1/D². -/
theorem grid_det_lower_bound (X : Matrix (Fin 2) (Fin 2) ℚ)
    (D : ℚ) (hD : D ≠ 0) (a b c d : ℤ)
    (h00 : X 0 0 = (a : ℚ) / D) (h01 : X 0 1 = (b : ℚ) / D)
    (h10 : X 1 0 = (c : ℚ) / D) (h11 : X 1 1 = (d : ℚ) / D)
    (hne : X.det ≠ 0) : 1 / D^2 ≤ |X.det| := by
  let n : ℤ := a*d-b*c
  have hdet : X.det = (n : ℚ) / D^2 := by
    rw [Matrix.det_fin_two, h00, h01, h10, h11]
    dsimp [n]
    push_cast
    field_simp <;> ring
  have hn : n ≠ 0 := by
    intro hz
    rw [hdet, hz] at hne
    simp at hne
  have hN : (1 : ℤ) ≤ |n| := by
    rcases le_or_gt 0 n with h | h
    · rw [abs_of_nonneg h]
      omega
    · rw [abs_of_neg h]
      omega
  have hQ : (1 : ℚ) ≤ |(n : ℚ)| := by exact_mod_cast hN
  rw [hdet, abs_div, abs_of_nonneg (sq_nonneg D)]
  exact div_le_div_of_nonneg_right hQ (sq_nonneg D)

#print axioms grid_det_lower_bound
#print axioms det_sub_identity
#print axioms trace_two_of_fixed_vector
#print axioms orbit_injective
#print axioms det_difference_ne_zero

end Springer.NIURankMetric
