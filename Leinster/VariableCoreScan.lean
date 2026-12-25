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
  set_option maxRecDepth 100000 in
  decide

-- Bounded experiment; the output is recorded in the build log.
#eval scan 2000 3 1000

end Leinster.VariableCoreScan
