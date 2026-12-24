import Mathlib
import Leinster.CyclicSquareTarget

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
      have ihr : 0 < (cyclicSquarePellPair n).1 := by
        simpa [cyclicSquarePellR] using ih.1
      have ihs : 0 < (cyclicSquarePellPair n).2 := by
        simpa [cyclicSquarePellS] using ih.2
      simp only [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
      constructor <;> nlinarith [ihr, ihs]

/-- The Pell invariant is preserved by the recurrence. -/
theorem cyclicSquarePell_identity (n : ℕ) :
    cyclicSquarePellR n ^ 2 + cyclicSquarePellR n + 1 =
      3 * cyclicSquarePellS n ^ 2 := by
  induction n with
  | zero => norm_num [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
  | succ n ih =>
      have ih' :
          (cyclicSquarePellPair n).1 ^ 2 + (cyclicSquarePellPair n).1 + 1 =
            3 * (cyclicSquarePellPair n).2 ^ 2 := by
        simpa [cyclicSquarePellR, cyclicSquarePellS] using ih
      simp only [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
      nlinarith [ih']

/-- The first coordinate is always odd. -/
theorem cyclicSquarePellR_odd (n : ℕ) :
    Odd (cyclicSquarePellR n) := by
  induction n with
  | zero => norm_num [cyclicSquarePellR, cyclicSquarePellPair, Odd]
  | succ n ih =>
      rcases ih with ⟨k, hk⟩
      have hk' : (cyclicSquarePellPair n).1 = 2 * k + 1 := by
        simpa [cyclicSquarePellR] using hk
      refine ⟨97 * k + 84 * cyclicSquarePellS n + 72, ?_⟩
      simp only [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
      rw [hk']
      ring

/-- The second coordinate is also always odd. -/
theorem cyclicSquarePellS_odd (n : ℕ) :
    Odd (cyclicSquarePellS n) := by
  induction n with
  | zero => norm_num [cyclicSquarePellS, cyclicSquarePellPair, Odd]
  | succ n ih =>
      rcases ih with ⟨k, hk⟩
      have hk' : (cyclicSquarePellPair n).2 = 2 * k + 1 := by
        simpa [cyclicSquarePellS] using hk
      refine ⟨28 * cyclicSquarePellR n + 97 * k + 62, ?_⟩
      simp only [cyclicSquarePellS, cyclicSquarePellR, cyclicSquarePellPair]
      rw [hk']
      ring

/-- Both coordinates are congruent to one modulo three. -/
theorem cyclicSquarePellPair_mod_three (n : ℕ) :
    cyclicSquarePellR n % 3 = 1 ∧ cyclicSquarePellS n % 3 = 1 := by
  induction n with
  | zero =>
      norm_num [cyclicSquarePellR, cyclicSquarePellS, cyclicSquarePellPair]
  | succ n ih =>
      have ihr : (cyclicSquarePellPair n).1 % 3 = 1 := by
        simpa [cyclicSquarePellR] using ih.1
      have ihs : (cyclicSquarePellPair n).2 % 3 = 1 := by
        simpa [cyclicSquarePellS] using ih.2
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
  have hr : 0 < (cyclicSquarePellPair n).1 := by
    simpa [cyclicSquarePellR] using hp.1
  have hs : 0 < (cyclicSquarePellPair n).2 := by
    simpa [cyclicSquarePellS] using hp.2
  simp only [cyclicSquarePellR, cyclicSquarePellPair]
  nlinarith [hr, hs]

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
        Odd (cyclicSquarePellS n) ∧
        cyclicSquarePellR n % 3 = 1 ∧
        cyclicSquarePellR n ^ 2 + cyclicSquarePellR n + 1 =
          3 * cyclicSquarePellS n ^ 2 := by
  refine ⟨cyclicSquarePellR_strictMono, ?_⟩
  intro n
  exact ⟨cyclicSquarePellR_odd n,
    cyclicSquarePellS_odd n,
    cyclicSquarePellR_mod_three n,
    cyclicSquarePell_identity n⟩


/--
The Pell identity makes the proposed core order exactly three times a
square.  This is the arithmetic bridge from the recurrence to the
cyclic-square normal-sum target.
-/
theorem cyclicSquarePell_core_order_eq (n : ℕ) :
    cyclicSquareCoreOrder (cyclicSquarePellR n) =
      3 * (cyclicSquarePellS n) ^ 2 := by
  simpa [cyclicSquareCoreOrder] using cyclicSquarePell_identity n

/-- The proposed core orders along the Pell sequence are strictly increasing. -/
theorem cyclicSquarePell_core_orders_strictMono :
    StrictMono (fun n =>
      cyclicSquareCoreOrder (cyclicSquarePellR n)) :=
  cyclicSquareCoreOrder_strictMono.comp cyclicSquarePellR_strictMono

/-- The proposed core orders along the Pell sequence are unbounded. -/
theorem cyclicSquarePell_core_orders_unbounded (M : ℕ) :
    ∃ n, M < cyclicSquareCoreOrder (cyclicSquarePellR n) := by
  have hstrict := cyclicSquarePell_core_orders_strictMono
  have hzero :
      cyclicSquareCoreOrder (cyclicSquarePellR 0) = 3 := by
    norm_num [cyclicSquareCoreOrder, cyclicSquarePellR, cyclicSquarePellPair]
  have hlower : ∀ n,
      n ≤ cyclicSquareCoreOrder (cyclicSquarePellR n) := by
    intro n
    induction n with
    | zero => omega
    | succ n ih =>
        have hstep := hstrict (Nat.lt_succ_self n)
        exact le_trans (Nat.succ_le_succ ih) (Nat.succ_le_of_lt hstep)
  exact ⟨M + 1, by have := hlower (M + 1); omega⟩


end Leinster
