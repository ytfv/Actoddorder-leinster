import Mathlib

namespace Leinster.TowerSearch

/-- Exact integer cross-multiplication for a cyclic correction to the fixed core. -/
def matches (t n : ℕ) : Bool :=
  decide (0 < n ∧ n % 2 = 1 ∧
    (2849 * 3^t - 1120) * n.divisors.sum id = 3458 * 3^t * n)

/-- Enumerate correction orders up to a given bound. -/
def search (t bound : ℕ) : List ℕ :=
  (List.range (bound + 1)).filter (matches t)

theorem matches_iff (t n : ℕ) :
    matches t n = true ↔
      0 < n ∧ n % 2 = 1 ∧
      (2849 * 3^t - 1120) * n.divisors.sum id = 3458 * 3^t * n := by
  simp [matches]

theorem mem_search_iff (t bound n : ℕ) :
    n ∈ search t bound ↔ n ≤ bound ∧
      0 < n ∧ n % 2 = 1 ∧
      (2849 * 3^t - 1120) * n.divisors.sum id = 3458 * 3^t * n := by
  simp [search, matches_iff, List.mem_filter, List.mem_range]

/-- A check on the known candidate, not a group classification theorem. -/
theorem known_candidate : matches 3 833 = true := by
  native_decide

end Leinster.TowerSearch
