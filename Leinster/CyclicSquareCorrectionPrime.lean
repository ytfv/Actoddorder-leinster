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


/-- In a correction group of order r^2*u with the target abundancy,
a maximal normal subgroup has prime index at least r. -/
theorem prime_index_ge_square_ratio_parameter
    {r u p m : ℕ}
    (hr : 0 < r) (hu : 0 < u)
    (hp : Nat.Prime p)
    (hindex : p * m = r ^ 2 * u)
    (hm : m + 1 ≤ u * (r + 1)) :
    r ≤ p := by
  by_contra hnot
  have hpbound : p ≤ r - 1 := by omega
  have hmul :
      p * (m + 1) ≤ (r - 1) * (u * (r + 1)) :=
    Nat.mul_le_mul hpbound hm
  have heq : p * (m + 1) = r ^ 2 * u + p := by
    rw [Nat.mul_add, hindex]
    simp
  have hrsub : r - 1 + 1 = r :=
    Nat.sub_add_cancel (by omega)
  have hp0 : 0 < p := hp.pos
  have hstrict :
      (r - 1) * (u * (r + 1)) < r ^ 2 * u + p := by
    nlinarith [hrsub, hp0, hu]
  omega

end Leinster
