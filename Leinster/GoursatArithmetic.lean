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
  have hgcd : Nat.gcd m n = 1 := by
    change Nat.gcd m n = 1 at hcop
    exact hcop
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
    (by norm_num : Nat.Coprime 3 833).pow_left k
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


/--
If a finite group's cardinality divides a power of three, then every
element is annihilated by that same power. This is the element-order
consequence of Lagrange's theorem needed to turn a 3-primary centre
bound into the exponent hypothesis in the Goursat kernel argument.
-/
theorem pow_three_eq_one_of_card_dvd
    (T : Type*) [Group T] [Fintype T] (k : ℕ)
    (hcard : Fintype.card T ∣ 3 ^ k) :
    ∀ x : T, x ^ (3 ^ k) = 1 := by
  intro x
  apply orderOf_dvd_iff_pow_eq_one.mp
  exact dvd_trans (orderOf_dvd_card (x := x)) hcard

/--
A finite group whose order divides a power of three and also divides
833 is trivial. This packages Lagrange with the coprime-order
contradiction, without assuming a separate exponent bound.
-/
theorem subsingleton_of_card_dvd_three_power_and_833
    (T : Type*) [Group T] [Fintype T] (k : ℕ)
    (hcard : Fintype.card T ∣ 3 ^ k)
    (h833 : Fintype.card T ∣ 833) :
    Subsingleton T := by
  have h3 := pow_three_eq_one_of_card_dvd T k hcard
  have hpow833 : ∀ x : T, x ^ 833 = 1 := by
    intro x
    apply orderOf_dvd_iff_pow_eq_one.mp
    exact dvd_trans (orderOf_dvd_card (x := x)) h833
  exact ⟨fun x y => subsingleton_of_three_power_and_833_exponents
    T k h3 hpow833 x y⟩

/--
An element lying in a subgroup whose cardinality divides a power of
three is killed by that power. This version is useful when the
3-primary bound is known only for the center subgroup, not for the
whole quotient group.
-/
theorem pow_three_eq_one_of_mem_subgroup_card_dvd
    {G : Type*} [Group G] (S : Subgroup G) (x : G) (hx : x ∈ S)
    (k : ℕ) (hcard : Nat.card S ∣ 3 ^ k) :
    x ^ (3 ^ k) = 1 := by
  apply orderOf_dvd_iff_pow_eq_one.mp
  exact dvd_trans (S.orderOf_dvd_natCard hx) hcard


/--
If a prime (or any positive modulus) divides the group order while the
normal-subgroup order sum is nonzero modulo that modulus, the Leinster
identity is impossible. This is the final arithmetic step in the
scalar-action congruence obstruction; the family-specific congruence
for the normal-subgroup sum must still be proved separately.
-/
theorem not_leinster_of_normal_sum_nonzero_mod
    (p n D : ℕ) (hp : p ∣ n) (hD : D % p ≠ 0) :
    D ≠ 2 * n := by
  have hdiv : p ∣ 2 * n := by
    simpa [Nat.mul_comm] using (dvd_mul_of_dvd_right hp 2)
  have hzero : (2 * n) % p = 0 := Nat.mod_eq_zero_of_dvd hdiv
  intro h
  rw [h, hzero] at hD
  exact hD rfl

/--
A useful form for scalar-action counts: if the normal-subgroup sum is
congruent to a nonzero power of two modulo a divisor of the group order,
the group cannot be Leinster.
-/
theorem not_leinster_of_two_pow_normal_sum_mod
    (p n D d : ℕ) (hp : p ∣ n)
    (hD : D % p = (2 ^ d) % p)
    (hpow : (2 ^ d) % p ≠ 0) :
    D ≠ 2 * n := by
  apply not_leinster_of_normal_sum_nonzero_mod p n D hp
  rw [hD]
  exact hpow

end Leinster
