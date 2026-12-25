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
    intro p hp hdiv
    have hfac : 1729 = 7 * 13 * 19 := by norm_num
    rw [hfac] at hdiv
    rcases hp.dvd_mul.mp hdiv with h7 | h1319
    · rcases (Nat.dvd_prime (by norm_num : Nat.Prime 7)).1 h7 with h1 | h7
      · omega
      · rw [h7]
        norm_num
    · rcases hp.dvd_mul.mp h1319 with h13 | h19
      · rcases (Nat.dvd_prime (by norm_num : Nat.Prime 13)).1 h13 with h1 | h13
        · omega
        · rw [h13]
          norm_num
      · rcases (Nat.dvd_prime (by norm_num : Nat.Prime 19)).1 h19 with h1 | h19
        · omega
        · rw [h19]
          norm_num
  · norm_num [sig, Nat.divisors]

end Leinster.VariableCoreScan
