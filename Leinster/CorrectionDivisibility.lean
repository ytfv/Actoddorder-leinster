import Mathlib

/-!
# Denominator divisibility for exact abundancy equations

If a reduced rational target a/b is realised as sigma(n)/n, then
its denominator b must divide n.  This is the key exact reduction
used by the bounded correction searches: write n = b*k and reduce
the search to sigma(b*k) = a*k.
-/

namespace Leinster

/-- A reduced exact abundancy equation forces its denominator to divide
the integer being tested. -/
theorem denominator_dvd_of_exact_abundancy
    {a b n s : ℕ} (hab : Nat.Coprime a b)
    (heq : b * s = a * n) : b ∣ n := by
  have hdiv : b ∣ a * n := ⟨s, heq.symm⟩
  apply hab.symm.dvd_of_dvd_mul_right
  simpa [Nat.mul_comm] using hdiv

/-- The correction search can restrict to multiples of the reduced
denominator without losing any exact solutions. -/
theorem exact_abundancy_has_denominator_multiple
    {a b n s : ℕ} (hab : Nat.Coprime a b)
    (heq : b * s = a * n) :
    ∃ k : ℕ, n = b * k := by
  rcases denominator_dvd_of_exact_abundancy hab heq with ⟨k, hk⟩
  exact ⟨k, hk⟩

end Leinster
