import Mathlib

namespace Leinster

/-- A sum of a multiple of q and one cannot be another multiple of q. -/
theorem multiple_plus_one_ne (q a b : ℕ) (hq : 1 < q) :
    q * a + 1 ≠ q * b := by
  intro h
  have hm := congrArg (fun x : ℕ => x % q) h
  have h1 : 1 % q = 1 := Nat.mod_eq_of_lt hq
  simp [Nat.add_mod, Nat.mul_mod_right, h1] at hm

/-- An order sum of the form 1 + q*a cannot equal twice q times c. -/
theorem normal_sum_obstruction (q a c : ℕ) (hq : 1 < q) :
    1 + q * a ≠ 2 * (q * c) := by
  intro h
  apply multiple_plus_one_ne q a (2 * c) hq
  calc
    q * a + 1 = 1 + q * a := by omega
    _ = 2 * (q * c) := h
    _ = q * (2 * c) := by ring

end Leinster
