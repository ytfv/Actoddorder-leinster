import Mathlib

/-!
# General local geometric-sum congruences

This module isolates elementary congruence facts for
  1 + r + ... + r^e
when r is odd.  These are the local ingredients needed before proving
the global 2-adic restriction on prime exponents.
-/

namespace Leinster

/-- The local geometric sum 1 + r + ... + r^e. -/
def localGeomSum (r e : ℕ) : ℕ :=
  ∑ i ∈ Finset.range (e + 1), r ^ i

/-- Adding one more term to a local geometric sum. -/
theorem localGeomSum_succ (r e : ℕ) :
    localGeomSum r (e + 1) = localGeomSum r e + r ^ (e + 1) := by
  simp [localGeomSum, Finset.sum_range_succ]

/-- Every power of an odd number is odd. -/
theorem odd_pow_mod_two (r n : ℕ) (hr : r % 2 = 1) :
    r ^ n % 2 = 1 := by
  rw [Nat.pow_mod, hr]
  simp

/-- The parity of the geometric sum is the parity of its number of terms. -/
theorem localGeomSum_mod_two (r e : ℕ) (hr : r % 2 = 1) :
    localGeomSum r e % 2 = (e + 1) % 2 := by
  induction e with
  | zero =>
      simp [localGeomSum]
  | succ e ih =>
      rw [localGeomSum_succ, Nat.add_mod, ih,
        odd_pow_mod_two r (e + 1) hr]
      omega

/-- If the base is 1 modulo 4, every power is 1 modulo 4. -/
theorem pow_mod_four_of_mod_four_eq_one
    (r n : ℕ) (hr : r % 4 = 1) :
    r ^ n % 4 = 1 := by
  rw [Nat.pow_mod, hr]
  simp

/-- If r is 1 modulo 4, the local geometric sum is congruent
    to its number of terms modulo 4. -/
theorem localGeomSum_mod_four_of_base
    (r e : ℕ) (hr : r % 4 = 1) :
    localGeomSum r e % 4 = (e + 1) % 4 := by
  induction e with
  | zero =>
      simp [localGeomSum]
  | succ e ih =>
      rw [localGeomSum_succ, Nat.add_mod, ih,
        pow_mod_four_of_mod_four_eq_one r (e + 1) hr]
      omega

/-- The local factor has exactly the residue 2 modulo 4 when
    both its base and exponent are 1 modulo 4. -/
theorem localGeomSum_mod_four_eq_two
    (r e : ℕ)
    (hr : r % 4 = 1)
    (he : e % 4 = 1) :
    localGeomSum r e % 4 = 2 := by
  rw [localGeomSum_mod_four_of_base r e hr]
  omega

/-- For odd r, the local geometric sum is even exactly when e is odd. -/
theorem localGeomSum_even_iff_exponent_odd
    (r e : ℕ) (hr : r % 2 = 1) :
    localGeomSum r e % 2 = 0 ↔ e % 2 = 1 := by
  rw [localGeomSum_mod_two r e hr]
  omega

/-- Powers of a number congruent to 3 modulo 4 alternate between 1 and 3. -/
theorem pow_mod_four_of_base_three
    (r n : ℕ) (hr : r % 4 = 3) :
    r ^ n % 4 = if n % 2 = 0 then 1 else 3 := by
  induction n with
  | zero =>
      simp
  | succ n ih =>
      rw [pow_succ, Nat.mul_mod, hr, ih]
      by_cases h : n % 2 = 0
      · have hn : (n + 1) % 2 = 1 := by omega
        simp [h, hn]
      · have hn : n % 2 = 1 := by omega
        have hn' : (n + 1) % 2 = 0 := by omega
        simp [hn, hn']

/-- If r is 3 modulo 4, an odd-length geometric sum is 0 modulo 4. -/
theorem localGeomSum_mod_four_of_base_three
    (r e : ℕ) (hr : r % 4 = 3) :
    localGeomSum r e % 4 = if e % 2 = 0 then 1 else 0 := by
  induction e with
  | zero =>
      simp [localGeomSum]
  | succ e ih =>
      rw [localGeomSum_succ, Nat.add_mod, ih,
        pow_mod_four_of_base_three r (e + 1) hr]
      by_cases h : e % 2 = 0
      · have he : (e + 1) % 2 = 1 := by omega
        simp [h, he]
      · have he : e % 2 = 1 := by omega
        have he' : (e + 1) % 2 = 0 := by omega
        simp [he, he']

/-- The exact local 2-adic residue test: if r is odd and its
    geometric sum is 2 modulo 4, then both r and e are 1 modulo 4. -/
theorem localGeomSum_mod_four_eq_two_forces_base_exp
    (r e : ℕ)
    (hr : r % 2 = 1)
    (hs : localGeomSum r e % 4 = 2) :
    r % 4 = 1 ∧ e % 4 = 1 := by
  have hs2 : localGeomSum r e % 2 = 0 := by omega
  have he2 : e % 2 = 1 := by
    rw [localGeomSum_mod_two r e hr] at hs2
    omega
  have hr3 : r % 4 ≠ 3 := by
    intro h
    have hsum := localGeomSum_mod_four_of_base_three r e h
    rw [hsum] at hs
    simp [he2] at hs
  have hr4 : r % 4 = 1 := by
    have hlt : r % 4 < 4 := Nat.mod_lt r (by decide)
    omega
  have hsum := localGeomSum_mod_four_of_base r e hr4
  rw [hsum] at hs
  constructor <;> omega

end Leinster
