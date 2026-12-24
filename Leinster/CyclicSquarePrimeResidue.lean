import Mathlib

/-!
# Prime-divisor residue obstruction for cyclic-square cores

A proposed core B has |B| = r^2+r+1 and D(B)=2r^2.
For a prime p dividing |B|, let S_p be the sum of orders of the
normal subgroups whose orders are coprime to p.  Every other normal
subgroup has order divisible by p, so S_p ≡ 2r^2 (mod p).

If S_p=1, then p divides 2r^2-1.  Together with
p | (r^2+r+1), this forces p=7.  Hence every prime divisor p≠7
of a cyclic-square core order must have a nontrivial normal
p'-subgroup.

This file proves the arithmetic implication only; the group-theoretic
definition of S_p is left to the core classification.
-/

namespace Leinster

/--
If a prime divides both r^2+r+1 and 2r^2-1, it must be 7.
The proof uses the identities
  2(r^2+r+1) - (2r^2-1) = 2r+3,
  4(r^2+r+1) - (2r+3)(2r-1) = 7.
-/
theorem cyclicSquare_prime_dvd_seven
    (r p : ℕ) (hp : p.Prime) (hr : 1 ≤ r)
    (hN : p ∣ r ^ 2 + r + 1)
    (hR : p ∣ 2 * r ^ 2 - 1) :
    p = 7 := by
  have h2N : p ∣ 2 * (r ^ 2 + r + 1) :=
    dvd_mul_of_dvd_right hN 2
  have hlin : p ∣ 2 * r + 3 := by
    have hsub :
        p ∣ 2 * (r ^ 2 + r + 1) - (2 * r ^ 2 - 1) :=
      Nat.dvd_sub' h2N hR (by omega)
    have heq :
        2 * (r ^ 2 + r + 1) - (2 * r ^ 2 - 1) = 2 * r + 3 := by
      ring
    simpa [heq] using hsub
  have h4N : p ∣ 4 * (r ^ 2 + r + 1) :=
    dvd_mul_of_dvd_right hN 4
  have hprod : p ∣ (2 * r + 3) * (2 * r - 1) :=
    dvd_mul_of_dvd_left hlin (2 * r - 1)
  have h7 : p ∣ 7 := by
    have hsub :
        p ∣ 4 * (r ^ 2 + r + 1) - ((2 * r + 3) * (2 * r - 1)) :=
      Nat.dvd_sub' h4N hprod (by nlinarith [hr])
    have heq :
        4 * (r ^ 2 + r + 1) - ((2 * r + 3) * (2 * r - 1)) = 7 := by
      ring
    simpa [heq] using hsub
  exact Nat.Prime.eq_of_dvd_of_prime hp (by norm_num) h7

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
