import Mathlib

/-!
# Exact arithmetic for the cube-core correction route

The group-theoretic construction is documented in
`research/cube-core-correction.md`.  This file isolates the exact
integer/rational identities used by its correction equation.  It does
not assert the semidirect-product normal-subgroup classification or the
existence of a correction integer.
-/

namespace Leinster

/-- The order of the proposed module extension E_q = (F_q^3) ⋊ (C_31 ⋊ C_3). -/
def cubeCoreOrder (q : ℚ) : ℚ := 93 * q ^ 3

/-- The proposed normal-subgroup order sum of the cube-core extension. -/
def cubeCoreNormalSum (q : ℚ) : ℚ := 1 + 125 * q ^ 3

/-- The correction abundancy forced by the Leinster equation. -/
def cubeCoreCorrectionTarget (q : ℚ) : ℚ :=
  186 * q ^ 3 / (125 * q ^ 3 + 1)

/-- The cubic normal-subgroup sum factors over the rationals. -/
theorem cubeCoreNormalSum_factorization (q : ℚ) :
    cubeCoreNormalSum q =
      (5 * q + 1) * (25 * q ^ 2 - 5 * q + 1) := by
  unfold cubeCoreNormalSum
  ring

/-- The exact product Leinster equation is equivalent to the stated
rational abundancy equation. -/
theorem cubeCoreCorrectionEquation_iff
    (q n sigma : ℚ) (hq : 0 < q) (hn : n ≠ 0) :
    cubeCoreNormalSum q * sigma =
        2 * cubeCoreOrder q * n
      ↔ sigma / n = cubeCoreCorrectionTarget q := by
  have hden : 125 * q ^ 3 + 1 ≠ 0 := by positivity
  have horder : cubeCoreOrder q ≠ 0 := by
    unfold cubeCoreOrder
    positivity
  constructor
  · intro h
    unfold cubeCoreCorrectionTarget
    field_simp [hn, hden]
    unfold cubeCoreNormalSum cubeCoreOrder at h
    nlinarith [h]
  · intro h
    unfold cubeCoreCorrectionTarget at h
    field_simp [hn, hden] at h
    unfold cubeCoreNormalSum cubeCoreOrder
    nlinarith [h]

/-- The reduced target has the expected factor 2 before cancellation. -/
theorem cubeCoreTarget_numerator (q : ℚ) :
    2 * cubeCoreOrder q = 186 * q ^ 3 := by
  unfold cubeCoreOrder
  ring

end Leinster


namespace Leinster

/-- The denominator polynomial splits into the two natural factors. -/
theorem cubeCoreDenominator_factorization (q : ℕ) :
    125 * q ^ 3 + 1 =
      (5 * q + 1) * (25 * q ^ 2 - 5 * q + 1) := by
  ring

/-- The cube-core correction ratio is always strictly below its limit 186/125. -/
theorem cubeCoreCorrectionTarget_lt_limit (q : ℕ) :
    cubeCoreCorrectionTarget q < (186 : ℚ) / 125 := by
  unfold cubeCoreCorrectionTarget
  have hq : (0 : ℚ) ≤ (q : ℚ) ^ 3 := by positivity
  have hden : (0 : ℚ) < 125 * (q : ℚ) ^ 3 + 1 := by positivity
  apply (div_lt_div_iff₀ hden (by norm_num : (0 : ℚ) < 125)).2
  nlinarith [hq]

/-- For positive q, the correction target is positive. -/
theorem cubeCoreCorrectionTarget_pos {q : ℕ} (hq : 0 < q) :
    0 < cubeCoreCorrectionTarget q := by
  unfold cubeCoreCorrectionTarget
  positivity


end Leinster
