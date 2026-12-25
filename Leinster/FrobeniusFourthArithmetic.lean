import Mathlib

/-!
# Arithmetic certificate for the fourth Frobenius Leinster example

The group-level argument is recorded in research/fourth-frobenius-leinster-example.md.
This file certifies the exact cyclic divisor sum and the final integer identity.
-/ 

namespace Leinster

theorem fourth_frobenius_action_scalar_order_seven :
    (2 : ZMod 127) ^ 7 = 1 := by
  norm_num

theorem fourth_frobenius_action_scalar_ne_one :
    (2 : ZMod 127) ≠ 1 := by
  norm_num

theorem fourth_frobenius_kernel_prime : Nat.Prime 127 := by
  norm_num

theorem fourth_frobenius_complement_prime : Nat.Prime 7 := by
  norm_num

theorem fourth_frobenius_correction_factorization :
    399812193 = 3 ^ 4 * 11 ^ 2 * 19 ^ 2 * 113 := by
  norm_num

theorem fourth_frobenius_correction_prime_113 : Nat.Prime 113 := by
  norm_num

theorem fourth_frobenius_coprime_core_correction :
    Nat.Coprime 889 399812193 := by
  norm_num [Nat.Coprime]

theorem fourth_frobenius_divisors :
    Nat.divisors 399812193 =
      ({1, 3, 9, 11, 19, 27, 33, 57, 81, 99, 113, 121, 171, 209, 297, 339, 361, 363, 513, 627, 891, 1017, 1083, 1089, 1243, 1539, 1881, 2147, 2299, 3051, 3249, 3267, 3729, 3971, 5643, 6441, 6897, 9153, 9747, 9801, 11187, 11913, 13673, 16929, 19323, 20691, 23617, 29241, 33561, 35739, 40793, 41019, 43681, 57969, 62073, 70851, 100683, 107217, 122379, 123057, 131043, 173907, 186219, 212553, 259787, 321651, 367137, 369171, 393129, 448723, 637659, 779361, 1101411, 1107513, 1179387, 1346169, 1912977, 2338083, 3304233, 3538161, 4038507, 4935953, 7014249, 12115521, 14807859, 21042747, 36346563, 44423577, 133270731, 399812193} : Finset ℕ) := by
  decide

theorem fourth_frobenius_correction_sigma :
    (Nat.divisors 399812193).sum id = 698983362 := by
  rw [fourth_frobenius_divisors]
  norm_num

theorem fourth_frobenius_core_normal_sum :
    1 + 127 + 889 = 1017 := by
  norm_num

theorem fourth_frobenius_product_leinster :
    1017 * 698983362 = 2 * (889 * 399812193) := by
  norm_num

theorem fourth_frobenius_group_order :
    889 * 399812193 = 355433039577 := by
  norm_num

theorem fourth_frobenius_group_order_factorization :
    355433039577 =
      3 ^ 4 * 7 * 11 ^ 2 * 19 ^ 2 * 113 * 127 := by
  norm_num

end Leinster
