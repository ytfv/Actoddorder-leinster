import Mathlib

/-!
# Arithmetic certificate for a second parameter set

This file records exact integer identities for the parameters
m = 87451, t = 3, n = 69725 and scalar r = 69631.
The arithmetic is unconditional. The group-theoretic interpretation
still requires the corresponding semidirect-product and normal-subgroup
classification proofs.
-/

namespace Leinster.SecondCandidateArithmetic

/-- The kernel and correction prime factors are prime. -/
theorem prime_factors_certificate :
    Nat.Prime 5 ∧ Nat.Prime 7 ∧ Nat.Prime 13 ∧ Nat.Prime 31 ∧ Nat.Prime 2789 := by
  norm_num

/-- The kernel parameter has only prime divisors congruent to one mod three. -/
theorem kernel_factorisation : 87451 = 7 * 13 * 31 ^ 2 := by norm_num

theorem correction_factorisation : 69725 = 5 ^ 2 * 2789 := by norm_num

theorem kernel_primes_are_one_mod_three :
    7 % 3 = 1 ∧ 13 % 3 = 1 ∧ 31 % 3 = 1 := by norm_num

/-- The scalar defines an element of order three modulo the kernel parameter. -/
theorem scalar_cube :
    69631 ^ 3 % 87451 = 1 := by norm_num

theorem scalar_coprime :
    Nat.Coprime 69631 87451 := by norm_num [Nat.Coprime]

theorem scalar_fixed_point_free_gcd :
    Nat.gcd (69631 - 1) 87451 = 1 := by norm_num

/-- Divisor sum of m, by its prime-power factorisation. -/
theorem kernel_sigma_arithmetic :
    (1 + 7) * (1 + 13) * (1 + 31 + 31 ^ 2) = 111216 := by norm_num

/-- Divisor sum of n, by its prime-power factorisation. -/
theorem correction_sigma_arithmetic :
    (1 + 5 + 5 ^ 2) * (1 + 2789) = 86490 := by norm_num

/-- Conditional core normal-subgroup sum: sigma(9m) + 27m. -/
theorem core_normal_sum_arithmetic :
    13 * 111216 + 27 * 87451 = 3806985 := by norm_num

/-- Exact correction identity for the proposed direct product. -/
theorem leinster_identity_arithmetic :
    3806985 * 86490 = 2 * (27 * 87451) * 69725 := by norm_num

/-- The proposed product order. -/
theorem product_order_arithmetic :
    27 * 87451 * 69725 = 164633066325 := by norm_num

theorem oddness_and_coprime_exponent :
    Odd 87451 ∧ Odd 27 ∧ Odd 69725 ∧ Nat.Coprime 27 69725 := by
  norm_num [Nat.Coprime, Odd]

end Leinster.SecondCandidateArithmetic
