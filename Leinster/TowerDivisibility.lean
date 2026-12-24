import Leinster.FiniteCorrectionSearch
import Mathlib

namespace Leinster

/-- At every positive tower level the correction divisor sum is
itself divisible by three. -/
theorem correctionSigma_divisible_three (t n : ℕ)
    (h : correctionMatches (t + 1) n) :
    3 ∣ correctionSigma n := by
  have he := h.2.2.2
  have hp : 0 < 3 ^ t := by positivity
  have hd : fixedCoreCorrectionDenominator (t + 1) % 3 = 2 := by
    unfold fixedCoreCorrectionDenominator
    rw [pow_succ]
    omega
  have hu : fixedCoreCorrectionNumerator (t + 1) % 3 = 0 := by
    unfold fixedCoreCorrectionNumerator
    rw [pow_succ]
    omega
  have hm := congrArg (fun x : ℕ => x % 3) he
  rw [Nat.mul_mod (correctionSigma n), hd,
      Nat.mul_mod n, hu] at hm
  omega

end Leinster
