import Mathlib

/-!
# Arithmetic obstruction for a square-order correction factor

If a group of order r^2 has normal-subgroup order sum 1+r+r^2,
then the maximal proper normal subgroup has order at most r.
When its quotient has prime order p, the index equation forces p=r.
The group-theoretic application for odd-order groups uses the
Feit--Thompson odd-order theorem; the elementary arithmetic step is
formalized here.
-/

namespace Leinster

/-- If a prime index p divides a square order r^2 and the corresponding
subgroup has order at most r, then r itself is prime. -/
theorem prime_of_square_index_bound
    {r p m : ℕ}
    (hr : 0 < r)
    (hp : Nat.Prime p)
    (hindex : p * m = r ^ 2)
    (hm : m ≤ r) :
    Nat.Prime r := by
  have hdiv : p ∣ r ^ 2 := ⟨m, hindex.symm⟩
  have hpr : p ∣ r := hp.dvd_of_dvd_pow hdiv
  have hp_le_r : p ≤ r := Nat.le_of_dvd hr hpr
  have hmul : r * r ≤ p * r := by
    calc
      r * r = p * m := by nlinarith [hindex]
      _ ≤ p * r := Nat.mul_le_mul_left p hm
  have hr_le_p : r ≤ p := by
    by_contra h
    have hlt : p < r := by omega
    have hstrict : p * r < r * r :=
      Nat.mul_lt_mul_of_pos_right hlt hr
    omega
  have hEq : r = p := Nat.le_antisymm hr_le_p hp_le_r
  simpa [hEq] using hp

end Leinster
