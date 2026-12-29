import Mathlib

/-!
# Bounded search over varying squarefree cores

Arithmetic screen only. For m whose prime factors are all 1 mod 3
(repeated prime powers allowed), the proposed core has order m * 3^t
and proposed normal sum m * 3^t + sigma(m) * sigma(3^(t-1)).
The correction C_n requires gcd(n,3)=1 for the splitting argument.
Passing the screen does not certify the group-theoretic formula.
-/
namespace Leinster.VariableCoreScan

def sig (n : ℕ) : ℕ := n.divisors.sum id

def eligibleCore (m : ℕ) : Prop :=
  1 < m ∧ ∀ p ∈ m.primeFactors, p % 3 = 1

instance (m : ℕ) : Decidable (eligibleCore m) := by
  unfold eligibleCore
  infer_instance

def coreMatches (m t n : ℕ) : Prop :=
  eligibleCore m ∧ 0 < t ∧ 0 < n ∧ Odd n ∧ Nat.Coprime n 3 ∧
  (m * 3^t + sig m * sig (3^(t-1))) * sig n =
    2 * (m * 3^t * n)

instance (m t n : ℕ) : Decidable (coreMatches m t n) := by
  unfold coreMatches
  infer_instance

private theorem sig_mul_of_coprime {m n : ℕ}
    (h : Nat.Coprime m n) :
    sig (m * n) = sig m * sig n := by
  unfold sig
  rw [Nat.Coprime.divisors_mul h]
  rw [Finset.sum_map]
  change (∑ x ∈ (m.divisors ×ˢ n.divisors).attach,
    (↑x).1 * (↑x).2) = _
  rw [Finset.sum_attach]
  simp [Finset.sum_product, Finset.mul_sum, Finset.sum_mul]

/-- Exhaustive over the specified finite box, not an infinitude proof. -/
def scan (M T N : ℕ) : List (ℕ × ℕ × ℕ) :=
  ((List.range (M+1)).filter eligibleCore).flatMap fun m =>
    ((List.range T).map (· + 1)).flatMap fun t =>
      ((List.range (N+1)).filter fun n => coreMatches m t n).map
        fun n => (m,t,n)

/-- The existing candidate lies in the arithmetic search space. -/
theorem known_match : coreMatches 1729 3 833 := by
  unfold coreMatches
  constructor
  · refine ⟨by norm_num, ?_⟩
    intro p hp
    rw [Nat.primeFactors_eq_to_filter_divisors_prime] at hp
    rcases Finset.mem_filter.mp hp with ⟨hmem, hprime⟩
    have hdiv : p ∣ 1729 := (Nat.mem_divisors.mp hmem).1
    have hfac : 1729 = 7 * (13 * 19) := by norm_num
    rw [hfac] at hdiv
    rcases hprime.dvd_mul.mp hdiv with h7 | h1319
    · rcases (Nat.dvd_prime (by norm_num : Nat.Prime 7)).1 h7 with h1 | h7
      · exact (hprime.ne_one h1).elim
      · rw [h7]
        norm_num
    · rcases hprime.dvd_mul.mp h1319 with h13 | h19
      · rcases (Nat.dvd_prime (by norm_num : Nat.Prime 13)).1 h13 with h1 | h13
        · exact (hprime.ne_one h1).elim
        · rw [h13]
          norm_num
      · rcases (Nat.dvd_prime (by norm_num : Nat.Prime 19)).1 h19 with h1 | h19
        · exact (hprime.ne_one h1).elim
        · rw [h19]
          norm_num
  · have hsig1729 : sig 1729 = 2240 := by
      rw [show 1729 = 7 * (13 * 19) by norm_num]
      rw [sig_mul_of_coprime (by norm_num [Nat.Coprime] : Nat.Coprime 7 (13 * 19))]
      rw [sig_mul_of_coprime (by norm_num [Nat.Coprime] : Nat.Coprime 13 19)]
      norm_num [sig,
        Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 7),
        Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 13),
        Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 19)]
    have hsig9 : sig 9 = 13 := by
      norm_num [sig, Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 3)]
    have hsig833 : sig 833 = 1026 := by
      rw [show 833 = 7 ^ 2 * 17 by norm_num]
      rw [sig_mul_of_coprime (by norm_num [Nat.Coprime] : Nat.Coprime (7 ^ 2) 17)]
      simp [sig,
        Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 7),
        Nat.sum_divisors_prime_pow (by norm_num : Nat.Prime 17)]
    norm_num [hsig1729, hsig9, hsig833]

end Leinster.VariableCoreScan
