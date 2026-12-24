import Mathlib

/-!
# Exact local divisor-sum factors for the theta-lifting investigation

This module formalises the arithmetic target, not a theta-lift theorem.
For a prime power p^e, sigma(p^e)/p^e is the finite geometric sum
1 + p⁻¹ + ... + p⁻ᵉ.  The calibration identity below is the exact
Euler-factor identity for the Frobenius-group target (p,q)=(7,127).

A genuine automorphic argument must still construct a theta/Eisenstein
coefficient whose local factors equal these factors.  No such identification
is assumed here.
-/

namespace Leinster

/-- The rational local factor sigma(p^e) / p^e. -/
def sigmaRatioPrimePower (p e : ℕ) : ℚ :=
  (∑ i ∈ Finset.range (e + 1), (p : ℚ) ^ i) / (p : ℚ) ^ e

/-- The four local factors in the exact (7,127) calibration. -/
theorem theta_lift_local_factor_calibration :
    sigmaRatioPrimePower 3 4 *
      sigmaRatioPrimePower 11 2 *
      sigmaRatioPrimePower 19 2 *
      sigmaRatioPrimePower 113 1 =
        (2 * 7 * 127 : ℚ) / (1 + 127 + 7 * 127) := by
  norm_num [sigmaRatioPrimePower]

end Leinster
