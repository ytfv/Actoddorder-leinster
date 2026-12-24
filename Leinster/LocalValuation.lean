import Mathlib
import Leinster.ThetaArithmetic

/-!
# Exact local-factor calibration and valuation interface

This file formalises the local geometric-sum decomposition at the known
Frobenius calibration (p,q) = (7,127).  It is deliberately a concrete,
fully checked arithmetic module: it does not assert a parametrised family
or an infinitude theorem.
-/

namespace Leinster

/-- The geometric sum 1 + r + ... + r^e. -/
def localSigma (r e : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (e + 1), r ^ i

/-- The denominator 1 + q + p*q at the calibration point. -/
def calibrationB : ℕ := 1 + 127 + 7 * 127

/-- The auxiliary quotient v in u = B*v. -/
def calibrationV : ℕ := 3 ^ 2 * 11 ^ 2 * 19 ^ 2

/-- The corresponding integer u. -/
def calibrationU : ℕ := 3 ^ 4 * 11 ^ 2 * 19 ^ 2 * 113

theorem localSigma_three_four :
    localSigma 3 4 = 121 := by
  norm_num [localSigma]

theorem localSigma_eleven_two :
    localSigma 11 2 = 133 := by
  norm_num [localSigma]

theorem localSigma_nineteen_two :
    localSigma 19 2 = 381 := by
  norm_num [localSigma]

theorem localSigma_113_one :
    localSigma 113 1 = 114 := by
  norm_num [localSigma]

theorem calibrationB_factorisation :
    calibrationB = 3 ^ 2 * 113 := by
  norm_num [calibrationB]

theorem calibration_denominator_divides_u :
    calibrationB ∣ calibrationU := by
  norm_num [calibrationB, calibrationU]

theorem calibration_u_eq_b_mul_v :
    calibrationU = calibrationB * calibrationV := by
  norm_num [calibrationB, calibrationU, calibrationV]

/-- The product of the four local divisor sums. -/
theorem calibration_local_sigma_product :
    localSigma 3 4 * localSigma 11 2 *
      localSigma 19 2 * localSigma 113 1 =
        2 * 7 * 127 * calibrationV := by
  norm_num [localSigma, calibrationV]

/-- The exact transformed equation sigma(B*v) = 2*p*q*v,
    expressed as the product of the local geometric sums. -/
theorem calibration_transformed_equation :
    localSigma 3 4 * localSigma 11 2 *
      localSigma 19 2 * localSigma 113 1 =
        2 * 7 * 127 * calibrationV := by
  exact calibration_local_sigma_product

/-- The original cross-multiplied equation at the calibration point. -/
theorem calibration_frobenius_equation :
    calibrationB *
      (localSigma 3 4 * localSigma 11 2 *
        localSigma 19 2 * localSigma 113 1) =
      2 * 7 * 127 * calibrationU := by
  rw [calibration_local_sigma_product, calibration_u_eq_b_mul_v]
  ring

theorem calibration_p_q_coprime :
    Nat.Coprime calibrationU (7 * 127) := by
  norm_num [calibrationU, Nat.Coprime]

theorem calibration_p_divides_q_sub_one :
    7 ∣ 127 - 1 := by
  norm_num

/-- The p-adic factor 7 occurs in the 11^2 local geometric sum. -/
theorem calibration_p_local_factor :
    localSigma 11 2 = 7 * 19 := by
  norm_num [localSigma]

/-- The q-adic factor 127 occurs in the 19^2 local geometric sum. -/
theorem calibration_q_local_factor :
    localSigma 19 2 = 3 * 127 := by
  norm_num [localSigma]

/-- The unique even local geometric sum is the factor from 113^1. -/
theorem calibration_unique_even_local_factor :
    localSigma 3 4 % 2 = 1 ∧
    localSigma 11 2 % 2 = 1 ∧
    localSigma 19 2 % 2 = 1 ∧
    localSigma 113 1 % 2 = 0 := by
  norm_num [localSigma]

/-- The order-three congruence responsible for the p-factor. -/
theorem calibration_order_three_mod_seven :
    11 ^ 3 % 7 = 1 ∧ 11 % 7 ≠ 1 := by
  norm_num

/-- The order-three congruence responsible for the q-factor. -/
theorem calibration_order_three_mod_127 :
    19 ^ 3 % 127 = 1 ∧ 19 % 127 ≠ 1 := by
  norm_num

end Leinster
