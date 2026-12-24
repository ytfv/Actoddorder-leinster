import Leinster.KernelTower
import Leinster.FiniteCorrectionSearch
import Mathlib

namespace Leinster

/-- A prime correction would have to be less than five, since the
required abundancy is strictly greater than 6/5. -/
theorem fixedCoreCorrection_prime_bound (t n : ℕ)
    (hn : Nat.Prime n) (h : correctionMatches t n) : n < 5 := by
  have hs : correctionSigma n = 1 + n := by
    simp [correctionSigma, Nat.divisors_prime hn]
  have he := h.2.2.2
  rw [hs] at he
  have hp : 0 < 3 ^ t := by positivity
  have hp' : 1120 ≤ 2849 * 3 ^ t := by omega
  unfold fixedCoreCorrectionDenominator fixedCoreCorrectionNumerator at he
  have he' : (1 + n) * (2849 * 3 ^ t - 1120) =
      n * (3458 * 3 ^ t) := he
  have hd : 2849 * 3 ^ t - 1120 + 1120 = 2849 * 3 ^ t :=
    Nat.sub_add_cancel hp'
  by_contra hnot
  have hn5 : 5 ≤ n := by omega
  have hd' := congrArg (fun x : ℕ => n * x) hd
  nlinarith [Nat.mul_le_mul_right (3 ^ t) hn5]

/-- The fixed-core tower admits no prime correction satisfying the
oddness and coprimality conditions. -/
theorem fixedCoreCorrection_not_prime (t n : ℕ)
    (h : correctionMatches t n) : ¬ Nat.Prime n := by
  intro hn
  have hlt := fixedCoreCorrection_prime_bound t n hn h
  have hodd := h.2.1
  have hthree := h.2.2.1
  have htwo := hn.two_le
  omega

end Leinster
