import Leinster.TowerDivisibility

namespace Leinster

/-- The full tower power divides the correction divisor sum. -/
theorem correctionSigma_pow_three_dvd (t n : ℕ)
    (h : correctionMatches (t + 1) n) :
    3 ^ (t + 1) ∣ correctionSigma n := by
  have hd : ¬ 3 ∣ fixedCoreCorrectionDenominator (t + 1) := by
    have hp : 0 < 3 ^ t := by positivity
    unfold fixedCoreCorrectionDenominator
    rw [pow_succ]
    omega
  have hc : Nat.Coprime (3 ^ (t + 1))
      (fixedCoreCorrectionDenominator (t + 1)) :=
    ((by decide : Nat.Prime 3).coprime_iff_not_dvd.mpr hd).pow_left _
  have hv : 3 ^ (t + 1) ∣ correctionSigma n *
      fixedCoreCorrectionDenominator (t + 1) := by
    rw [h.2.2.2]
    unfold fixedCoreCorrectionNumerator
    exact dvd_mul_of_dvd_right (dvd_mul_left _ _) _
  exact hc.dvd_of_dvd_mul_right hv

end Leinster
