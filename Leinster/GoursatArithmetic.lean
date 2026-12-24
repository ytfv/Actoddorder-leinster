import Mathlib

/-!
# Arithmetic kernel for the central-quotient Goursat argument

For a normal subgroup of H × C_n, Goursat produces a common quotient T.
The structural argument in research/candidate-proof.md places T inside the
center of a normal quotient of H.  If those centers are 3-groups, then
|T| is a power of 3.  On the cyclic side, |T| divides 833 = 7^2 * 17.
This file isolates and proves the coprime-order contradiction used at the
last step.  It does not pretend to formalise Goursat or the center bound.
-/

namespace Leinster

/-- A divisor of a prime-power and of a coprime integer must be one. -/
theorem divisor_of_prime_power_and_coprime_eq_one
    (p n k d : ℕ) (hcop : Nat.Coprime p n)
    (hpow : d ∣ p ^ k) (hn : d ∣ n) : d = 1 := by
  have hcop' : Nat.Coprime (p ^ k) n := hcop.pow_left k
  have hdg : d ∣ Nat.gcd (p ^ k) n := Nat.dvd_gcd hpow hn
  have hg : Nat.gcd (p ^ k) n = 1 := hcop'.gcd_eq_one
  exact Nat.dvd_one.mp (by simpa [hg] using hdg)

/-- The candidate Goursat quotient has trivial order. -/
theorem candidate_common_quotient_order_one
    (d k : ℕ) (hpow : d ∣ 3 ^ k) (h833 : d ∣ 833) : d = 1 := by
  exact divisor_of_prime_power_and_coprime_eq_one
    3 833 k d (by norm_num [Nat.Coprime]) hpow h833

/-- The prime divisors of the two candidate factor orders meet only at 7. -/
theorem candidate_order_gcd :
    Nat.gcd (7 * 13 * 19 * 27) 833 = 7 := by
  norm_num

/-- The only common prime between the candidate factors is not 3. -/
theorem candidate_three_coprime_correction :
    Nat.Coprime 3 833 := by
  norm_num [Nat.Coprime]

/--
An element whose powers at two coprime exponents are both trivial is
itself trivial. This is the elementwise form of the common-quotient
obstruction used with the 3-primary center and the 833-factor.
-/
theorem eq_one_of_pow_eq_one_coprime
    {G : Type*} [Group G] (x : G) (m n : ℕ)
    (hcop : Nat.Coprime m n)
    (hm : x ^ m = 1) (hn : x ^ n = 1) : x = 1 := by
  have horder_m : orderOf x ∣ m := orderOf_dvd_of_pow_eq_one hm
  have horder_n : orderOf x ∣ n := orderOf_dvd_of_pow_eq_one hn
  have hdiv : orderOf x ∣ Nat.gcd m n := Nat.dvd_gcd horder_m horder_n
  have hgcd : Nat.gcd m n = 1 := hcop.gcd_eq_one
  have horder_one : orderOf x = 1 :=
    Nat.dvd_one.mp (by simpa [hgcd] using hdiv)
  exact orderOf_eq_one_iff.mp horder_one


/--
If every element is killed by a power of 3 and by 833, then the group
is trivial. This is the elementwise bridge from the central 3-primary
Goursat quotient to the cyclic correction factor C_833.
-/
theorem subsingleton_of_three_power_and_833_exponents
    (T : Type*) [Group T] (k : ℕ)
    (h3 : ∀ x : T, x ^ (3 ^ k) = 1)
    (h833 : ∀ x : T, x ^ 833 = 1) :
    ∀ x y : T, x = y := by
  intro x y
  have hcop : Nat.Coprime (3 ^ k) 833 :=
    (by norm_num [Nat.Coprime] : Nat.Coprime 3 833).pow_left k
  have hx3 : x ^ (3 ^ k) = 1 := h3 x
  have hx833 : x ^ 833 = 1 := h833 x
  have hx : x = 1 :=
    eq_one_of_pow_eq_one_coprime x (3 ^ k) 833
      hcop hx3 hx833
  calc
    x = 1 := hx
    _ = y := by
      symm
      have hy3 : y ^ (3 ^ k) = 1 := h3 y
      have hy833 : y ^ 833 = 1 := h833 y
      exact eq_one_of_pow_eq_one_coprime y (3 ^ k) 833
        hcop hy3 hy833


end Leinster
