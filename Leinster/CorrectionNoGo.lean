import Mathlib

/-!
# Exact-divisibility obstruction for the one-prime correction

If the auxiliary factor t is coprime to every other factor on the right
side of the exact equation, then divisibility forces t to divide 2.
Together with 2 | t, this pins t to 2. The cyclic-p^4 research note applies
this to t = (r+1)/p^4 under its CRT conditions.
-/

namespace Leinster

/--
If t divides 2A and is coprime to A, then t divides 2. If in addition
t is even, then t is exactly 2.
-/
theorem coprime_auxiliary_factor_eq_two
    (t A : ℕ) (hcop : Nat.Coprime t A)
    (hdiv : t ∣ 2 * A) (heven : 2 ∣ t) :
    t = 2 := by
  have hdiv' : t ∣ A * 2 := by
    simpa [Nat.mul_comm] using hdiv
  have ht : t ∣ 2 := hcop.dvd_of_dvd_mul_left hdiv'
  exact Nat.dvd_antisymm ht heven

end Leinster
