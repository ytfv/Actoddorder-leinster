import Leinster.CyclicSquareTarget

/-!
# General arithmetic obstruction for prime-square cores

If r^2+r+1 = 3*p^2 and p >= 7, none of the four proposed
normal-subgroup sums for nonabelian groups of order 3*p^2
can equal 2*r^2. The group-theoretic classification is a
separate hypothesis, not proved in this file.
-/

namespace Leinster

theorem cyclicSquare_four_cases_too_small
    (p r : ℕ) (hp : 7 ≤ p)
    (h : r ^ 2 + r + 1 = 3 * p ^ 2) :
    1 + p + 4 * p ^ 2 < 2 * r ^ 2 ∧
    1 + p + 5 * p ^ 2 < 2 * r ^ 2 ∧
    1 + 2 * p + 4 * p ^ 2 < 2 * r ^ 2 ∧
    1 + 5 * p + 4 * p ^ 2 < 2 * r ^ 2 := by
  have hr : r < 2 * p := by
    by_contra hn
    have hh : 2 * p ≤ r := by omega
    nlinarith
  have hp' : 5 * p + 3 < p ^ 2 := by
    nlinarith
  have hmax : 1 + 5 * p + 4 * p ^ 2 ≤ 1 + p + 5 * p ^ 2 := by
    nlinarith
  have hbig : 1 + p + 5 * p ^ 2 < 2 * r ^ 2 := by
    nlinarith
  constructor
  · nlinarith
  constructor
  · exact hbig
  constructor
  · nlinarith
  · exact lt_of_le_of_lt hmax hbig

theorem cyclicSquare_excluded_of_four_cases
    (p r d : ℕ) (hp : 7 ≤ p)
    (h : r ^ 2 + r + 1 = 3 * p ^ 2)
    (hd : d = 1 + p + 4 * p ^ 2 ∨
          d = 1 + p + 5 * p ^ 2 ∨
          d = 1 + 2 * p + 4 * p ^ 2 ∨
          d = 1 + 5 * p + 4 * p ^ 2) :
    d ≠ cyclicSquareCoreNormalSum r := by
  obtain ⟨h1, h2, h3, h4⟩ := cyclicSquare_four_cases_too_small p r hp h
  unfold cyclicSquareCoreNormalSum
  rcases hd with hd | hd | hd | hd <;> omega

end Leinster
