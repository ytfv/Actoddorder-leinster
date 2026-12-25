import Mathlib

/-!
Arithmetic reduction for the order-three action family.
For m squarefree with all prime factors 1 mod 3, the proposed group
H(m,t) has delta = 1 + (sigma(m)/m) * (1 - 3^(-t))/2.
This file concerns the arithmetic only, not the group-theoretic formula.
-/
namespace Leinster

def towerRatio (m s t : ℕ) : ℚ :=
  1 + (s : ℚ) / m * (1 - 1 / (3 : ℚ)^t) / 2

theorem tower_correction_equation (m s t n u : ℕ)
    (hm : 0 < m) (hn : 0 < n) :
    towerRatio m s t * ((u : ℚ) / n) = 2 ↔
      (2 * m * 3^t + s * (3^t - 1)) * u = 4 * m * 3^t * n := by
  have hp : 1 ≤ (3 : ℕ)^t := Nat.one_le_pow _ _ (by decide)
  have hm' : (m : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hm)
  have hn' : (n : ℚ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hn)
  have ht' : (3 : ℚ)^t ≠ 0 := by positivity
  unfold towerRatio
  constructor
  · intro h
    have h' : ((2 * (m : ℚ) * 3^t + (s : ℚ) * (3^t - 1)) * u) =
        4 * m * 3^t * n := by
      field_simp [hm', hn', ht'] at h
      nlinarith only [h]
    exact_mod_cast h'
  · intro h
    have h' : ((2 * (m : ℚ) * 3^t + (s : ℚ) * (3^t - 1)) * u) =
        4 * m * 3^t * n := by
      exact_mod_cast h
    field_simp [hm', hn', ht']
    nlinarith only [h']

/-- The existing candidate solves the reduced integer equation. -/
theorem tower_candidate_integer :
    (2 * 1729 * 3^3 + 2240 * (3^3 - 1)) * 1026 =
      4 * 1729 * 3^3 * 833 := by norm_num

end Leinster
