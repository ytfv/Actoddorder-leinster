import Mathlib

namespace OrderThreeSearch

def sigma (n : ℕ) : ℕ := ∑ d ∈ n.divisors, d

def coreOK (m : ℕ) : Prop :=
  1 < m ∧ Squarefree m ∧ ∀ p ∈ m.primeFactors, p % 3 = 1

instance (m : ℕ) : Decidable (coreOK m) := by
  unfold coreOK
  infer_instance

-- The arithmetic condition is necessary for the proposed construction
-- under the normal-subgroup formula and splitting hypotheses.
def hit (m t n : ℕ) : Prop :=
  coreOK m ∧ 0 < t ∧ 0 < n ∧ n % 2 = 1 ∧ n % 3 ≠ 0 ∧
    sigma n * (2 * 3^t * m + sigma m * (3^t - 1)) =
      n * (4 * 3^t * m)

instance (m t n : ℕ) : Decidable (hit m t n) := by
  unfold hit
  infer_instance

theorem known_hit : hit 1729 3 833 := by
  decide

theorem known_order : 1729 * 3^3 * 833 = 38886939 := by
  decide

-- A bounded search specification. Enumerating all triples is expensive;
-- research/search_order_three.py uses a ratio index instead.
def hits (M T N : ℕ) : Finset (ℕ × ℕ × ℕ) :=
  ((Finset.range (M+1)).product
    ((Finset.range (T+1)).product (Finset.range (N+1)))).filter
      (fun x => hit x.1 x.2.1 x.2.2)

theorem mem_hits (M T N m t n : ℕ) :
    (m,t,n) ∈ hits M T N ↔
      m ≤ M ∧ t ≤ T ∧ n ≤ N ∧ hit m t n := by
  simp [hits, and_assoc]

-- No assertion of infinitude or of a group-theoretic construction here.
end OrderThreeSearch
