import Mathlib

/-!
# Denominator support for the coprime-prime ZM correction equation

The exact abundance equation for the proposed correction is
  S_t * (29 q^3 + 1) * σ(m) = p^t * m * (13 q^3 - 1).
The elementary identity 13(29q^3+1)-29(13q^3-1)=42 forces
  29 q^3 + 1 ∣ 42 p^t m.
This is the Lean kernel of the denominator-support obstruction in
research/coprime-prime-zm-denominator-obstruction.md.
-/

namespace Leinster

/-- The denominator appearing in the odd-module correction ratio. -/
def oddModuleCorrectionDenominator (q : ℤ) : ℤ :=
  29 * q ^ 3 + 1

/-- The numerator appearing in the odd-module correction ratio. -/
def oddModuleCorrectionNumerator (q : ℤ) : ℤ :=
  13 * q ^ 3 - 1

/-- The fixed Bézout identity between the correction numerator and denominator. -/
theorem oddModuleCorrection_bezout (q : ℤ) :
    13 * oddModuleCorrectionDenominator q -
        29 * oddModuleCorrectionNumerator q = 42 := by
  simp [oddModuleCorrectionDenominator, oddModuleCorrectionNumerator]
  ring

/--
Clearing the exact ZM correction abundance equation forces the
denominator 29q^3+1 to divide 42 p^t m.  Here S is
1+p+...+p^(t-1), sigma is σ(m), and all quantities are integers.
-/
theorem oddModuleZM_denominator_dvd
    (q pPow m S sigma : ℤ)
    (hEq :
      S * oddModuleCorrectionDenominator q * sigma =
        pPow * m * oddModuleCorrectionNumerator q) :
    oddModuleCorrectionDenominator q ∣ 42 * pPow * m := by
  have hBez := oddModuleCorrection_bezout q
  have hEq' :
      oddModuleCorrectionNumerator q * pPow * m =
        S * oddModuleCorrectionDenominator q * sigma := by
    calc
      oddModuleCorrectionNumerator q * pPow * m =
          pPow * m * oddModuleCorrectionNumerator q := by ring
      _ = S * oddModuleCorrectionDenominator q * sigma := hEq.symm
  refine ⟨13 * pPow * m - 29 * S * sigma, ?_⟩
  calc
    42 * pPow * m =
        (13 * oddModuleCorrectionDenominator q -
          29 * oddModuleCorrectionNumerator q) * pPow * m := by
            rw [hBez]
    _ = 13 * oddModuleCorrectionDenominator q * pPow * m -
          29 * oddModuleCorrectionNumerator q * pPow * m := by ring
    _ = 13 * oddModuleCorrectionDenominator q * pPow * m -
          29 * (oddModuleCorrectionNumerator q * pPow * m) := by ring
    _ = 13 * oddModuleCorrectionDenominator q * pPow * m -
          29 * (S * oddModuleCorrectionDenominator q * sigma) := by
            rw [hEq']
    _ = oddModuleCorrectionDenominator q *
          (13 * pPow * m - 29 * S * sigma) := by ring

end Leinster
