import Mathlib

/-!
# Pell family for the cyclic-square target

The equation r^2 + r + 1 = 3 s^2 has infinitely many positive odd
solutions with r ≡ 1 (mod 3). These parameters make the proposed
cyclic-square core order r^2+r+1 equal to three times a square.
-/

namespace Leinster

/-- A Pell-type recurrence preserving r^2+r+1 = 3s^2. -/
def cyclicSquarePellPair : ℕ → ℕ × ℕ
  | 0 => (1, 1)
  | n + 1 =>
      (97 * (cyclicSquarePellPair n).1 +
          168 * (cyclicSquarePellPair n).2 + 48,
       56 * (cyclicSquarePellPair n).1 +
          97 * (cyclicSquarePellPair n).2 + 28)

/-- First coordinate of the Pell family. -/
def cyclicSquarePellR (n : ℕ) : ℕ :=
  (cyclicSquarePellPair n).1

/-- Second coordinate of the Pell family. -/
def cyclicSquarePellS (n : ℕ) : ℕ :=
  (cyclicSquarePellPair n).2

/-- Both Pell coordinates are positive. -/
theorem cyclicSquarePellPair_pos (n : ℕ) :
    0 < cyclicSquarePellR n ∧ 0 < cyclicSquarePellS n := by
  induction n with
  | zero => norm_num [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
  | succ n ih =>
      simp only [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
      constructor <;> nlinarith [ih.1, ih.2]

/-- The Pell invariant is preserved by the recurrence. -/
theorem cyclicSquarePell_identity (n : ℕ) :
    cyclicSquarePellR n ^ 2 + cyclicSquarePellR n + 1 =
      3 * cyclicSquarePellS n ^ 2 := by
  induction n with
  | zero => norm_num [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
  | succ n ih =>
      simp only [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
      nlinarith [ih]

/-- The first coordinate is always odd. -/
theorem cyclicSquarePellR_odd (n : ℕ) :
    Odd (cyclicSquarePellR n) := by
  induction n with
  | zero => norm_num [cyclicSquarePellR, cyclicSquarePellPair, Odd]
  | succ n ih =>
      rcases ih with ⟨k, hk⟩
      refine ⟨97 * k + 84 * cyclicSquarePellS n + 72, ?_⟩
      simp only [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
      rw [hk]
      ring

/-- Both coordinates are congruent to one modulo three. -/
theorem cyclicSquarePellPair_mod_three (n : ℕ) :
    cyclicSquarePellR n % 3 = 1 ∧ cyclicSquarePellS n % 3 = 1 := by
  induction n with
  | zero =>
      norm_num [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
  | succ n ih =>
      simp only [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
      constructor <;> omega

/-- The candidate parameter r is always 1 modulo three. -/
theorem cyclicSquarePellR_mod_three (n : ℕ) :
    cyclicSquarePellR n % 3 = 1 :=
  (cyclicSquarePellPair_mod_three n).1

/-- Consecutive candidate parameters are strictly increasing. -/
theorem cyclicSquarePellR_succ_lt (n : ℕ) :
    cyclicSquarePellR n < cyclicSquarePellR (n + 1) := by
  have hp := cyclicSquarePellPair_pos n
  simp only [cyclicSquarePellR, cyclicSquarePellPair]
  nlinarith [hp.1, hp.2]

/-- The candidate parameters form a strictly increasing sequence. -/
theorem cyclicSquarePellR_strictMono :
    StrictMono cyclicSquarePellR :=
  strictMono_nat_of_lt_succ cyclicSquarePellR_succ_lt

/--
Infinitely many distinct odd r satisfy r^2+r+1=3s^2.
This supplies an infinite sequence of possible cyclic-square core orders;
it does not yet establish the required normal-subgroup sum.
-/
theorem cyclicSquarePell_candidates :
    StrictMono cyclicSquarePellR ∧
      ∀ n, Odd (cyclicSquarePellR n) ∧
        cyclicSquarePellR n % 3 = 1 ∧
        cyclicSquarePellR n ^ 2 + cyclicSquarePellR n + 1 =
          3 * cyclicSquarePellS n ^ 2 := by
  refine ⟨cyclicSquarePellR_strictMono, ?_⟩
  intro n
  exact ⟨cyclicSquarePellR_odd n,
    cyclicSquarePellR_mod_three n,
    cyclicSquarePell_identity n⟩

end Leinster
