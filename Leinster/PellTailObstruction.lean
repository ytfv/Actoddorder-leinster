import Leinster.PellPrimeSquareExclusion

namespace Leinster

/-- The second Pell coordinate also grows strictly. -/
theorem cyclicSquarePellS_succ_lt (n : ℕ) :
    cyclicSquarePellS n < cyclicSquarePellS (n + 1) := by
  change (cyclicSquarePellPair n).2 <
    56 * (cyclicSquarePellPair n).1 +
      97 * (cyclicSquarePellPair n).2 + 28
  omega

theorem cyclicSquarePellS_strictMono : StrictMono cyclicSquarePellS :=
  strictMono_nat_of_lt_succ cyclicSquarePellS_succ_lt

/-- The initial nontrivial Pell candidate has second coordinate 181. -/
theorem cyclicSquarePellS_one : cyclicSquarePellS 1 = 181 := by
  norm_num [cyclicSquarePellS, cyclicSquarePellPair]

theorem cyclicSquarePellS_tail (n : ℕ) (hn : 1 ≤ n) :
    181 ≤ cyclicSquarePellS n := by
  rw [← cyclicSquarePellS_one]
  exact cyclicSquarePellS_strictMono.monotone hn

/-- The four proposed normal-sum cases are excluded on the entire
nontrivial Pell tail, not just for a bounded list of candidates.
This does not assert that these cases classify all groups. -/
theorem pell_tail_excluded_of_four_cases (n d : ℕ) (hn : 1 ≤ n)
    (hd : d = 1 + cyclicSquarePellS n + 4 * (cyclicSquarePellS n)^2 ∨
          d = 1 + cyclicSquarePellS n + 5 * (cyclicSquarePellS n)^2 ∨
          d = 1 + 2 * cyclicSquarePellS n + 4 * (cyclicSquarePellS n)^2 ∨
          d = 1 + 5 * cyclicSquarePellS n + 4 * (cyclicSquarePellS n)^2) :
    d ≠ cyclicSquareCoreNormalSum (cyclicSquarePellR n) := by
  have hs := cyclicSquarePellS_tail n hn
  exact pell_excluded_of_four_cases n d (by omega) hd

end Leinster
