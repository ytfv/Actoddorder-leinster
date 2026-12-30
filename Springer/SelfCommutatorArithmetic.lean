import Mathlib

/-!
# Equal-trace rational commutator obstruction: elementary arithmetic reduction

The final theorem takes the rational-point classification of the curve 37b3
as an explicit hypothesis. No elliptic-curve rank theorem is assumed as an
axiom or claimed formalized by this file.
-/

namespace Springer.SelfCommutatorArithmetic

/-- The affine equation of the minimal curve 37b3. -/
def curve37b3 (X Y : ℚ) : Prop :=
  Y ^ 2 + Y = X ^ 3 + X ^ 2 - 3 * X + 1

/-- Discriminant obtained from the Fricke equation when all three traces agree. -/
theorem equal_trace_discriminant (t z : ℚ)
    (h : z ^ 2 - t ^ 2 * z + 2 * t ^ 2 - t - 2 = 0) :
    (2 * z - t ^ 2) ^ 2 =
      t ^ 4 - 8 * t ^ 2 + 4 * t + 8 := by
  linear_combination 4 * h

/-- Away from t=2, the discriminant equation gives an affine point on 37b3. -/
theorem discriminant_curve_point (t w : ℚ)
    (ht : t ≠ 2)
    (h : w ^ 2 = t ^ 4 - 8 * t ^ 2 + 4 * t + 8) :
    curve37b3 ((t - 2)⁻¹ + 1) ((w * ((t - 2)⁻¹) ^ 2 - 1) / 2) := by
  let u : ℚ := (t - 2)⁻¹
  have h0 : t - 2 ≠ 0 := sub_ne_zero.mpr ht
  have hv : (w * u ^ 2) ^ 2 = 4 * u ^ 3 + 16 * u ^ 2 + 8 * u + 1 := by
    calc
      (w * u ^ 2) ^ 2 = (t ^ 4 - 8 * t ^ 2 + 4 * t + 8) * u ^ 4 := by
        rw [mul_pow, h]
        ring
      _ = 4 * u ^ 3 + 16 * u ^ 2 + 8 * u + 1 := by
        dsimp [u]
        field_simp [h0] <;> ring
  unfold curve37b3
  change ((w * u ^ 2 - 1) / 2) ^ 2 + ((w * u ^ 2 - 1) / 2) =
    (u + 1) ^ 3 + (u + 1) ^ 2 - 3 * (u + 1) + 1
  linear_combination hv / 4

/-- The resulting affine point is distinct from both known affine points,
whose X-coordinate is 1. -/
theorem curve_point_x_ne_one (t : ℚ) (ht : t ≠ 2) :
    (t - 2)⁻¹ + 1 ≠ 1 := by
  intro h
  have hz : (t - 2)⁻¹ = 0 := by linarith
  exact (inv_ne_zero (sub_ne_zero.mpr ht)) hz

/-- Conditional only on the external rational-point classification of 37b3,
the equal-trace Fricke equation forces t=2. -/
theorem equal_trace_obstruction
    (hpoints : ∀ X Y : ℚ, curve37b3 X Y →
      (X = 1 ∧ Y = 0) ∨ (X = 1 ∧ Y = -1))
    (t z : ℚ)
    (h : z ^ 2 - t ^ 2 * z + 2 * t ^ 2 - t - 2 = 0) :
    t = 2 := by
  by_contra ht
  have hp := discriminant_curve_point t (2 * z - t ^ 2) ht
    (equal_trace_discriminant t z h)
  have hx := hpoints _ _ hp
  exact curve_point_x_ne_one t ht (hx.elim And.left And.left)

#print axioms equal_trace_discriminant
#print axioms discriminant_curve_point
#print axioms curve_point_x_ne_one
#print axioms equal_trace_obstruction

end Springer.SelfCommutatorArithmetic
