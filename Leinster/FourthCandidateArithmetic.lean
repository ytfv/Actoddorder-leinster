import Mathlib

/-!
# Fourth odd-order Leinster candidate: exact arithmetic

The proposed core is C_113 × (C_127 ⋊ C_7), with faithful action,
and the cyclic correction has order 3^4 * 11^2 * 19^2.
This file certifies the prime, coprimality, divisor-sum, and final
integer identities. The group-theoretic classification is separate.
-/

namespace Leinster

theorem fourthCandidate_127_prime : Nat.Prime 127 := by norm_num

theorem fourthCandidate_113_prime : Nat.Prime 113 := by norm_num

theorem fourthCandidate_7_dvd_126 : 7 ∣ 127 - 1 := by norm_num

theorem fourthCandidate_correction_factorization :
    3538161 = 3^4 * 11^2 * 19^2 := by norm_num

theorem fourthCandidate_correction_sigma :
    (1 + 3 + 3^2 + 3^3 + 3^4) *
      (1 + 11 + 11^2) * (1 + 19 + 19^2) = 6131433 := by
  norm_num

theorem fourthCandidate_correction_divisor_sum :
    (Nat.divisors 3538161).sum id = 6131433 := by
  decide

theorem fourthCandidate_core_order :
    113 * 127 * 7 = 100457 := by norm_num

theorem fourthCandidate_frobenius_normal_sum :
    (1 + 127 + 7 * 127) = 1017 := by norm_num

theorem fourthCandidate_base_normal_sum :
    (1 + 113) * (1 + 127 + 7 * 127) = 115938 := by norm_num

theorem fourthCandidate_total_order :
    100457 * 3538161 = 355433039577 := by norm_num

theorem fourthCandidate_coprime :
    Nat.Coprime 100457 3538161 := by norm_num [Nat.Coprime]

theorem fourthCandidate_leinster_identity :
    115938 * 6131433 = 2 * (100457 * 3538161) := by norm_num

end Leinster
