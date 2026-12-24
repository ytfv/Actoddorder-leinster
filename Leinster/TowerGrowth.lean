import Leinster.TowerThreeAdic
import Mathlib

namespace Leinster

/-- A correction at a positive level must grow at least exponentially
with the level. This rules out a bounded set of correction factors. -/
theorem correctionMatches_growth (t n : ℕ)
    (h : correctionMatches (t + 1) n) :
    3 ^ (t + 1) < 2 * n := by
  have hd := correctionMatches_three_pow_dvd t n h
  have hn : 0 < n := h.1
  have hs : 0 < correctionSigma n := by
    by_contra hs
    have he := h.2.2.2
    have hp : 0 < 3 ^ (t + 1) := by positivity
    have hz : correctionSigma n = 0 := by omega
    rw [hz, zero_mul] at he
    unfold fixedCoreCorrectionNumerator at he
    have : 0 < n * (3458 * 3 ^ (t + 1)) := by positivity
    omega
  have hle : 3 ^ (t + 1) ≤ correctionSigma n :=
    Nat.le_of_dvd hs hd
  have he := h.2.2.2
  unfold fixedCoreCorrectionDenominator fixedCoreCorrectionNumerator at he
  have hp : 3 ≤ 3 ^ (t + 1) := by
    rw [pow_succ]
    have : 0 < 3 ^ t := by positivity
    omega
  have hsub : 1120 ≤ 2849 * 3 ^ (t + 1) := by omega
  have hsub' := Nat.sub_add_cancel hsub
  by_contra hbad
  have hbad' : 2 * n ≤ 3 ^ (t + 1) := by omega
  -- The required ratio is strictly less than two.
  have hden : 3458 * 3 ^ (t + 1) <
      2 * (2849 * 3 ^ (t + 1) - 1120) := by omega
  have hdenpos : 0 < 2849 * 3 ^ (t + 1) - 1120 := by omega
  have h1 := Nat.mul_le_mul_right (2849 * 3 ^ (t + 1) - 1120) hle
  have h2 := Nat.mul_le_mul_right (2849 * 3 ^ (t + 1) - 1120) hbad'
  have h3 := Nat.mul_lt_mul_of_pos_left hden hn
  nlinarith

end Leinster
