import Mathlib

/-! Arithmetic reduction for cyclic corrections. No infinitude claim. -/
namespace Leinster.CorrectionReduction

/-- The denominator of a reduced abundancy ratio divides the correction. -/
theorem denominator_dvd (a b n s : ℕ) (hc : Nat.Coprime b a)
    (h : b * s = a * n) : b ∣ n := by
  have hd : b ∣ a * n := ⟨s, h.symm⟩
  exact hc.dvd_of_dvd_mul_left hd

/-- The correction is a multiple of the reduced denominator. -/
theorem correction_multiple (a b n : ℕ) (hc : Nat.Coprime b a)
    (h : b * n.divisors.sum id = a * n) :
    ∃ k : ℕ, n = b * k ∧ n.divisors.sum id = a * k ∨ b = 0 := by
  obtain ⟨k, hk⟩ := denominator_dvd a b n _ hc h
  refine ⟨k, ?_⟩
  by_cases hb : b = 0
  · exact Or.inr hb
  · left
    refine ⟨hk, ?_⟩
    apply Nat.eq_of_mul_eq_mul_left (Nat.pos_of_ne_zero hb)
    calc
      b * n.divisors.sum id = a * n := h
      _ = b * (a * k) := by rw [hk]; ring

end Leinster.CorrectionReduction
