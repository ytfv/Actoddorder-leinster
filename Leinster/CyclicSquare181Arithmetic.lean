import Leinster.CyclicSquareTarget

/-!
# Arithmetic exclusions for the first nontrivial Pell candidate

These lemmas only exclude the indicated numerical sums. They do not
assert that the list exhausts normal-subgroup sums of groups of order
3 * 181^2. A separate group-theoretic classification is needed.
-/

namespace Leinster

theorem cyclicSquare_313_identity :
    cyclicSquareCoreOrder 313 = 3 * 181 ^ 2 ∧
    cyclicSquareCoreNormalSum 313 = 195938 := by
  norm_num [cyclicSquareCoreOrder, cyclicSquareCoreNormalSum]

/-- The three candidate sums from the cyclic, scalar, and
two-distinct-eigenvalue action patterns (including the possible
normal subgroup of order 3p in the last pattern) miss the target. -/
theorem cyclicSquare_313_arithmetic_exclusions :
    (1 + 181 + 4 * 181 ^ 2 : ℕ) ≠ cyclicSquareCoreNormalSum 313 ∧
    (1 + 181 + 5 * 181 ^ 2 : ℕ) ≠ cyclicSquareCoreNormalSum 313 ∧
    (1 + 5 * 181 + 4 * 181 ^ 2 : ℕ) ≠ cyclicSquareCoreNormalSum 313 := by
  norm_num [cyclicSquareCoreNormalSum]

/-- A conditional exclusion: the classification of possible sums is
an explicit hypothesis, not an assumed theorem. -/
theorem cyclicSquare_313_excluded_of_sum_cases
    (d : ℕ)
    (h : d = 1 + 181 + 4 * 181 ^ 2 ∨
         d = 1 + 181 + 5 * 181 ^ 2 ∨
         d = 1 + 5 * 181 + 4 * 181 ^ 2) :
    d ≠ cyclicSquareCoreNormalSum 313 := by
  rcases cyclicSquare_313_arithmetic_exclusions with ⟨h₁, h₂, h₃⟩
  rcases h with h | h | h
  · simpa only [h] using h₁
  · simpa only [h] using h₂
  · simpa only [h] using h₃

end Leinster
