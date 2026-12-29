import Mathlib

/-!
# Casas–Alvero: the equal-two-witness algebraic reduction

For the assignment (theta_a, theta_b, theta_c) = (1, lambda, lambda),
the second witness equation has the binomial form
  K * lambda^a + L = 0.
The coefficient identities below are the ones obtained from the
three-step Hasse-derivative recurrence.  This file formalises the
sign calculation showing K > 0 and L < 0 in every degree.
-/

namespace Leinster.CasasAlvero

/-- In the equal-two-witness assignment, the binomial coefficients in the
second witness equation have opposite signs.  The hypotheses record the
standard binomial identities
  B*p = A*U, C*q = A*V, C*r = B*W, V*S = U*W,
together with the elementary bounds W >= 2, r >= 4, S >= 2. -/
theorem equalWitnessCoefficientSigns
    (A B C p q r U V W S : ℚ)
    (hA : 0 < A) (hB : 0 < B) (hU : 0 < U)
    (hW : 2 ≤ W) (hr : 4 ≤ r) (hS : 2 ≤ S)
    (hBp : B * p = A * U)
    (hCq : C * q = A * V)
    (hCr : C * r = B * W)
    (hVS : V * S = U * W) :
    0 < 1 - B + C * (r - 1) ∧
      -A + B * p + C * (q - r * p) < 0 := by
  have hrpos : 0 < r := by linarith
  have hKfactor : 0 < W * (r - 1) - r := by
    have hnonneg : 0 ≤ (W - 2) * (r - 4) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith [hnonneg]
  have hKmul :
      (1 - B + C * (r - 1)) * r =
        r + B * (W * (r - 1) - r) := by
    calc
      (1 - B + C * (r - 1)) * r
          = r - B * r + (C * r) * (r - 1) := by ring
      _ = r - B * r + (B * W) * (r - 1) := by rw [hCr]
      _ = r + B * (W * (r - 1) - r) := by ring
  have hKmulpos :
      0 < (1 - B + C * (r - 1)) * r := by
    rw [hKmul]
    exact add_pos hrpos (mul_pos hB hKfactor)
  have hKpos : 0 < 1 - B + C * (r - 1) := by
    nlinarith

  have hSpos : 0 < S := by linarith
  have hWS : S ≤ W * (S - 1) := by
    have hnonneg : 0 ≤ (W - 2) * (S - 1) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith [hnonneg]
  have hmul :
      U * S ≤ (U * W - V) * S := by
    have hmul' : U * S ≤ U * (W * (S - 1)) :=
      mul_le_mul_of_nonneg_left hWS (le_of_lt hU)
    nlinarith [hmul', hVS]
  have hbound : U ≤ U * W - V := by
    by_contra h
    have hlt : U * W - V < U := lt_of_not_ge h
    have hlt' : (U * W - V) * S < U * S :=
      mul_lt_mul_of_pos_right hlt hSpos
    linarith

  have hLidentity :
      -A + B * p + C * (q - r * p) =
        A * (U - 1 - (U * W - V)) := by
    calc
      -A + B * p + C * (q - r * p)
          = -A + B * p + C * q - C * r * p := by ring
      _ = -A + B * p + A * V - (B * W) * p := by
        rw [hCq, hCr]
      _ = -A + B * p + A * V - (B * p) * W := by ring
      _ = -A + A * U + A * V - A * U * W := by rw [hBp]
      _ = A * (U - 1 - (U * W - V)) := by ring
  have hLfactor : U - 1 - (U * W - V) < 0 := by linarith
  have hLneg : -A + B * p + C * (q - r * p) < 0 := by
    rw [hLidentity]
    exact mul_neg_of_pos_of_neg hA hLfactor
  exact ⟨hKpos, hLneg⟩

/-- A nonzero common witness ratio in the equal-two-witness assignment
must have positive rational a-th power. -/
theorem equalWitnessRatio_power_positive
    (K L lambdaPower : ℚ)
    (hK : 0 < K) (hL : L < 0)
    (hEquation : K * lambdaPower + L = 0) :
    0 < lambdaPower := by
  have hEq : lambdaPower = -L / K := by
    field_simp [ne_of_gt hK]
    linarith
  rw [hEq]
  exact div_pos (neg_pos.mpr hL) hK

end Leinster.CasasAlvero
