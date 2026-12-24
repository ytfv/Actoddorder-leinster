import Leinster.CyclicSquare181Arithmetic

/-!
# Corrected arithmetic obstruction

The action of C3 on F_p^2 can have two distinct nontrivial
eigenvalues. This adds the sum 1 + 2*p + 4*p^2 to the three
patterns in the earlier arithmetic file.

The group-theoretic exhaustiveness statement is not formalized here.
-/

namespace Leinster

theorem cyclicSquare_181_fourth_exclusion :
    (1 + 2 * 181 + 4 * 181 ^ 2 : ℕ) ≠ cyclicSquareCoreNormalSum 313 := by
  norm_num [cyclicSquareCoreNormalSum]

theorem cyclicSquare_313_excluded_of_four_sum_cases
    (d : ℕ)
    (h : d = 1 + 181 + 4 * 181 ^ 2 ∨
         d = 1 + 181 + 5 * 181 ^ 2 ∨
         d = 1 + 2 * 181 + 4 * 181 ^ 2 ∨
         d = 1 + 5 * 181 + 4 * 181 ^ 2) :
    d ≠ cyclicSquareCoreNormalSum 313 := by
  rcases cyclicSquare_313_arithmetic_exclusions with ⟨h₁, h₂, h₃⟩
  rcases h with h | h | h | h
  · simpa only [h] using h₁
  · simpa only [h] using h₂
  · simpa only [h] using cyclicSquare_181_fourth_exclusion
  · simpa only [h] using h₃

end Leinster
