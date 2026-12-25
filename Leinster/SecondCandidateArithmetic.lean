import Mathlib

/-!
# Arithmetic certificate for a second order-three tower candidate

This file certifies the exact integer and scalar arithmetic for
m = 87451 = 7 * 13 * 31^2, t = 3, n = 69725.
It does NOT assert the normal-subgroup classification or the existence
of a Leinster group with these parameters.
-/

set_option maxRecDepth 200000
set_option maxHeartbeats 2000000

namespace Leinster.SecondCandidateArithmetic

theorem kernel_factorisation : 87451 = 7 * 13 * 31^2 := by norm_num

theorem correction_factorisation : 69725 = 5^2 * 2789 := by norm_num

theorem kernel_sigma :
    (Nat.divisors 87451).sum id = 111216 := by
  have hdiv : Nat.divisors 87451 =
      ({1, 7, 13, 31, 91, 217, 403, 961, 2821, 6727, 12493, 87451} : Finset ℕ) := by
    decide
  rw [hdiv]
  norm_num

theorem correction_sigma :
    (Nat.divisors 69725).sum id = 86490 := by
  have hdiv : Nat.divisors 69725 =
      ({1, 5, 25, 2789, 13945, 69725} : Finset ℕ) := by
    decide
  rw [hdiv]
  norm_num

theorem central_kernel_sigma :
    (Nat.divisors 9).sum id = 13 := by
  have hdiv : Nat.divisors 9 = ({1, 3, 9} : Finset ℕ) := by decide
  rw [hdiv]
  norm_num

/-- The proposed scalar is a nontrivial cube root of unity modulo 87451. -/
theorem scalar_cube :
    (69631 : ZMod 87451)^3 = 1 := by
  decide

theorem scalar_ne_one :
    (69631 : ZMod 87451) ≠ 1 := by
  decide

theorem scalar_minus_one_coprime :
    Nat.Coprime 69630 87451 := by
  norm_num [Nat.Coprime]

/-- The proposed semidirect-product core has this order. -/
theorem core_order :
    87451 * 27 = 2361177 := by
  norm_num

/-- Conditional arithmetic for the proposed core normal-subgroup sum:
    |H| + sigma(m) * sigma(9). -/
theorem core_normal_sum_arithmetic :
    2361177 + 111216 * 13 = 3806985 := by
  norm_num

/-- Exact correction identity, conditional on the normal-sum formula. -/
theorem second_candidate_leinster_arithmetic :
    3806985 * 86490 = 2 * (2361177 * 69725) := by
  norm_num

/-- Cross-multiplied form of the tower-correction equation. -/
theorem second_candidate_correction_equation :
    (2 * 87451 * 3^3 + 111216 * (3^3 - 1)) * 86490 =
      4 * 87451 * 3^3 * 69725 := by
  norm_num

end Leinster.SecondCandidateArithmetic
