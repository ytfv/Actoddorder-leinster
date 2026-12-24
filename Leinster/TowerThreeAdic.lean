import Leinster.FiniteCorrectionSearch
import Mathlib

namespace Leinster

/-- At every positive tower level the denominator is prime to 3. -/
theorem fixedCoreDenominator_coprime_three (t : ℕ) :
    Nat.Coprime 3 (fixedCoreCorrectionDenominator (t + 1)) := by
  apply (Nat.Prime.coprime_iff_not_dvd (by decide : Nat.Prime 3)).2
  unfold fixedCoreCorrectionDenominator
  rw [pow_succ]
  have hp : 0 < 3 ^ t := by positivity
  omega

/-- Any correction at level t+1 must have a divisor sum divisible by 3^(t+1).
This is a necessary condition, not a construction of a correction. -/
theorem correctionMatches_three_pow_dvd (t n : ℕ)
    (h : correctionMatches (t + 1) n) :
    3 ^ (t + 1) ∣ correctionSigma n := by
  have hc : Nat.Coprime (3 ^ (t + 1))
      (fixedCoreCorrectionDenominator (t + 1)) :=
    (fixedCoreDenominator_coprime_three t).pow_left _
  have hd : 3 ^ (t + 1) ∣
      correctionSigma n * fixedCoreCorrectionDenominator (t + 1) := by
    rw [h.2.2.2]
    unfold fixedCoreCorrectionNumerator
    exact ⟨n * 3458, by ring⟩
  exact hc.dvd_of_dvd_mul_right hd

end Leinster
