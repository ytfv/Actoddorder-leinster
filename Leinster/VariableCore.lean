import Mathlib

namespace Leinster

/-- The predicted abundancy of a squarefree core with a cyclic
3-power complement acting through C3. The group-theoretic formula
is a separate obligation. -/
def variableCoreRatio (m s t : ℕ) : ℚ :=
  1 + ((s : ℚ) / m) * (1 - 1 / (3 : ℚ)^t) / 2

/-- The exact integer equation after clearing denominators.
Here s and u stand for the divisor sums of m and n. -/
theorem variableCore_equation (m s n u t : ℕ)
    (hm : 0 < m) (hn : 0 < n) :
    variableCoreRatio m s t * ((u : ℚ) / n) = 2 ↔
      (2 * m * 3^t + s * (3^t - 1)) * u =
        4 * m * 3^t * n := by
  have hm' : (m : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hm)
  have hn' : (n : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hn)
  have hp : (3 : ℚ)^t ≠ 0 := pow_ne_zero _ (by norm_num)
  have hpow : 1 ≤ (3 : ℕ)^t := one_le_pow₀ (by decide)
  unfold variableCoreRatio
  exact_mod_cast (show
    (1 + ((s : ℚ) / m) * (1 - 1 / (3 : ℚ)^t) / 2) *
      ((u : ℚ) / n) = 2 ↔
      (2 * (m : ℚ) * 3^t + s * (3^t - 1)) * u =
        4 * m * 3^t * n from by
    constructor
    · intro h
      field_simp [hm', hn', hp] at h
      nlinarith only [h]
    · intro h
      field_simp [hm', hn', hp]
      nlinarith only [h])

end Leinster
