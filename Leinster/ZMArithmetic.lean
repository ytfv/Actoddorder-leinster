import Mathlib

set_option maxRecDepth 1000000

/-!
# Arithmetic for the Zassenhaus metacyclic presentation of the core

The core H is ZM(1729, 27, 653), with presentation
a^1729 = b^27 = 1 and b⁻¹ab = a^653.
The ZM normal-subgroup theorem of De Medts--Maróti gives
  δ(H) = ∑_{d | 27} δ(gcd(653^d - 1, 1729)) / d.
The certificates below check the ZM parameters and the four divisor cases.
They do not re-prove that group-theoretic theorem.
-/

namespace Leinster

theorem candidate_zm_coprime_orders :
    Nat.Coprime 1729 27 := by
  norm_num [Nat.Coprime]

theorem candidate_zm_coprime_r_sub_one :
    Nat.Coprime 1729 (653 - 1) := by
  norm_num [Nat.Coprime]

theorem candidate_zm_action_order :
    (653 : ZMod 1729) ^ 27 = 1 := by
  decide

theorem candidate_zm_gcd_one :
    Nat.gcd (653 ^ 1 - 1) 1729 = 1 := by
  norm_num

theorem candidate_zm_gcd_three :
    Nat.gcd (653 ^ 3 - 1) 1729 = 1729 := by
  norm_num

theorem candidate_zm_gcd_nine :
    Nat.gcd (653 ^ 9 - 1) 1729 = 1729 := by
  norm_num

theorem candidate_zm_gcd_twentyseven :
    Nat.gcd (653 ^ 27 - 1) 1729 = 1729 := by
  norm_num

/-- The rational value of the ZM divisor formula for H. -/
theorem candidate_zm_delta_formula :
    (1 : ℚ) + (2240 : ℚ) / 1729 *
      ((1 : ℚ) / 3 + 1 / 9 + 1 / 27) =
        (75803 : ℚ) / 46683 := by
  norm_num

end Leinster


/-!
## Second coprime ZM-core/cyclic-correction certificate

The second search hit has core parameters m=87451, n=27, r=69631.
The action has image of order 3, so the ZM divisor formula has the same
three nontrivial divisor terms as the first example.  The correction is
C_25 × C_2789.  These are arithmetic certificates for the ZM formula and
the product identity; the general ZM normal-subgroup classification is
still supplied by the cited De Medts--Maróti theorem, not reproved here.
-/

theorem second_zm_m_factorization :
    87451 = 7 * 13 * 31 ^ 2 := by
  norm_num

theorem second_zm_coprime_orders :
    Nat.Coprime 87451 27 := by
  norm_num [Nat.Coprime]

theorem second_zm_coprime_r_sub_one :
    Nat.Coprime 87451 (69631 - 1) := by
  norm_num [Nat.Coprime]

theorem second_zm_action_order :
    (69631 : ZMod 87451) ^ 3 = 1 := by
  decide

theorem second_zm_action_order_27 :
    (69631 : ZMod 87451) ^ 27 = 1 := by
  calc
    (69631 : ZMod 87451) ^ 27 =
        ((69631 : ZMod 87451) ^ 3) ^ 9 := by norm_num [pow_mul]
    _ = 1 := by rw [second_zm_action_order]; norm_num

theorem second_zm_gcd_one :
    Nat.gcd (69631 ^ 1 - 1) 87451 = 1 := by
  norm_num

theorem second_zm_gcd_three :
    Nat.gcd (69631 ^ 3 - 1) 87451 = 87451 := by
  norm_num

theorem second_zm_gcd_nine :
    Nat.gcd (69631 ^ 9 - 1) 87451 = 87451 := by
  norm_num

theorem second_zm_gcd_twentyseven :
    Nat.gcd (69631 ^ 27 - 1) 87451 = 87451 := by
  norm_num

theorem second_zm_sigma_value :
    (Nat.divisors 87451).sum id = 111216 := by
  have hfac : 87451 = 7 * (13 * 31 ^ 2) := by norm_num
  rw [hfac, Nat.Coprime.sum_divisors_mul
    (by norm_num : Nat.Coprime 7 (13 * 31 ^ 2))]
  rw [Nat.Coprime.sum_divisors_mul
    (by norm_num : Nat.Coprime 13 (31 ^ 2))]
  norm_num [Nat.divisors_prime_pow
    (by norm_num : Nat.Prime 7) 1,
    Nat.divisors_prime_pow (by norm_num : Nat.Prime 13) 1,
    Nat.divisors_prime_pow (by norm_num : Nat.Prime 31) 2]

/-- The ZM divisor formula gives the exact core normal-subgroup sum. -/
theorem second_zm_delta_formula :
    (1 : ℚ) + (111216 : ℚ) / 87451 *
      ((1 : ℚ) / 3 + 1 / 9 + 1 / 27) =
        (3806985 : ℚ) / 2361177 := by
  norm_num

theorem second_correction_prime : Nat.Prime 2789 := by
  norm_num

theorem second_correction_cyclic_sigma :
    (Nat.divisors 2789).sum id = 2790 := by
  have hp : Nat.Prime 2789 := by norm_num
  norm_num [Nat.divisors_prime_pow hp 1]

theorem second_correction_cyclic_square_sigma :
    (Nat.divisors 25).sum id = 31 := by
  have hp : Nat.Prime 5 := by norm_num
  norm_num [Nat.divisors_prime_pow hp 2]

theorem second_correction_delta :
    (31 : ℚ) / 25 * (2790 : ℚ) / 2789 =
      (86490 : ℚ) / 69725 := by
  norm_num

theorem second_zm_correction_coprime_orders :
    Nat.Coprime (87451 * 27) (25 * 2789) := by
  norm_num [Nat.Coprime]

/-- Exact arithmetic identity for the second odd-order Leinster candidate. -/
theorem second_zm_product_leinster :
    3806985 * 86490 = 2 * (2361177 * 69725) := by
  norm_num
