import Mathlib

/-!
# Prime-divisor residue obstruction for cyclic-square cores

A proposed core B has |B| = r^2+r+1 and D(B)=2r^2.
For a prime p dividing |B|, let S_p be the sum of orders of the
normal subgroups whose orders are coprime to p.  Every other normal
subgroup has order divisible by p, so S_p ≡ 2r^2 (mod p).

If S_p=1, then p divides 2r^2-1.  Together with
p | (r^2+r+1), this forces p=7.  The exact identities are
  2(r^2+r+1) - (2r^2-1) = 2r+3,
  4(r^2+r+1) - (2r+3)(2r-1) = 7.

This file proves the arithmetic implication only.
-/

namespace Leinster

/--
If a prime divides both r^2+r+1 and 2r^2-1, it must be 7.
-/
theorem cyclicSquare_prime_dvd_seven
    (r p : ℕ) (hp : p.Prime) (hr : 1 ≤ r)
    (hN : p ∣ r ^ 2 + r + 1)
    (hR : p ∣ 2 * r ^ 2 - 1) :
    p = 7 := by
  have hNint : (p : ℤ) ∣ (r : ℤ) ^ 2 + r + 1 := by
    exact_mod_cast hN
  have hRint : (p : ℤ) ∣ 2 * (r : ℤ) ^ 2 - 1 := by
    have hrpos : 1 ≤ 2 * r ^ 2 := by nlinarith
    exact_mod_cast hR
  have hlin : (p : ℤ) ∣ 2 * (r : ℤ) + 3 := by
    have hsub :
        (p : ℤ) ∣
          2 * ((r : ℤ) ^ 2 + r + 1) - (2 * (r : ℤ) ^ 2 - 1) :=
      dvd_sub (dvd_mul_of_dvd_right hNint 2) hRint
    convert hsub using 1 <;> ring
  have h7int : (p : ℤ) ∣ 7 := by
    have hsub :
        (p : ℤ) ∣
          4 * ((r : ℤ) ^ 2 + r + 1) -
            ((2 * (r : ℤ) + 3) * (2 * (r : ℤ) - 1)) :=
      dvd_sub (dvd_mul_of_dvd_right hNint 4)
        (dvd_mul_of_dvd_left hlin (2 * (r : ℤ) - 1))
    convert hsub using 1 <;> ring
  have h7 : p ∣ 7 := by
    exact_mod_cast h7int
  have hp_le : p ≤ 7 := Nat.le_of_dvd (by norm_num) h7
  interval_cases p <;> norm_num at *

/--
If the sum of p-coprime normal subgroup orders is 1, then p=7.
This is the arithmetic form of the obstruction used in the research note.
-/
theorem cyclicSquare_pprime_sum_one_forces_seven
    (r p S : ℕ) (hp : p.Prime) (hr : 1 ≤ r)
    (hN : p ∣ r ^ 2 + r + 1)
    (hS : S = 1)
    (hcong : p ∣ 2 * r ^ 2 - S) :
    p = 7 := by
  have hR : p ∣ 2 * r ^ 2 - 1 := by simpa [hS] using hcong
  exact cyclicSquare_prime_dvd_seven r p hp hr hN hR

end Leinster
