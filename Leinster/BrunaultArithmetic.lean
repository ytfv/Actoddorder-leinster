import Mathlib

set_option maxRecDepth 1000000

/-!
# Brunault's odd-order Leinster example: exact arithmetic

Write the known example as
  (C_113 × (C_127 ⋊ C_7)) × C_(3^4 * 11^2 * 19^2).
The action of C_7 on C_127 is faithful. This file certifies the
prime, coprimality, divisor-sum, and final integer identities.
The normal-subgroup classification of the Frobenius factor is separate.
-/

namespace Leinster

theorem brunault_127_prime : Nat.Prime 127 := by norm_num

theorem brunault_113_prime : Nat.Prime 113 := by norm_num

theorem brunault_7_dvd_126 : 7 ∣ 127 - 1 := by norm_num

theorem brunault_correction_factorization :
    3538161 = 3^4 * 11^2 * 19^2 := by norm_num

theorem brunault_correction_sigma :
    (1 + 3 + 3^2 + 3^3 + 3^4) *
      (1 + 11 + 11^2) * (1 + 19 + 19^2) = 6131433 := by
  norm_num

private theorem divisorSum_mul_of_coprime {m n : ℕ}
    (h : Nat.Coprime m n) :
    (Nat.divisors (m * n)).sum id =
      (Nat.divisors m).sum id * (Nat.divisors n).sum id := by
  rw [Nat.Coprime.divisors_mul h]
  rw [Finset.sum_map]
  change (∑ x ∈ (m.divisors ×ˢ n.divisors).attach,
    (↑x).1 * (↑x).2) = _
  rw [Finset.sum_attach]
  simp [Finset.sum_product, Finset.mul_sum, Finset.sum_mul]

theorem brunault_correction_divisor_sum :
    (Nat.divisors 3538161).sum id = 6131433 := by
  have hcop₁ : Nat.Coprime (3 ^ 4) (11 ^ 2 * 19 ^ 2) := by
    norm_num [Nat.Coprime]
  have hcop₂ : Nat.Coprime (11 ^ 2) (19 ^ 2) := by
    norm_num [Nat.Coprime]
  rw [show 3538161 = 3 ^ 4 * (11 ^ 2 * 19 ^ 2) by norm_num]
  rw [divisorSum_mul_of_coprime hcop₁]
  rw [divisorSum_mul_of_coprime hcop₂]
  simp [Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 3),
    Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 11),
    Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 19)]

theorem brunault_core_order :
    113 * 127 * 7 = 100457 := by norm_num

theorem brunault_frobenius_normal_sum :
    (1 + 127 + 7 * 127) = 1017 := by norm_num

theorem brunault_base_normal_sum :
    (1 + 113) * (1 + 127 + 7 * 127) = 115938 := by norm_num

theorem brunault_total_order :
    100457 * 3538161 = 355433039577 := by norm_num

theorem brunault_coprime :
    Nat.Coprime 100457 3538161 := by norm_num [Nat.Coprime]

theorem brunault_leinster_identity :
    115938 * 6131433 = 2 * (100457 * 3538161) := by norm_num

end Leinster
