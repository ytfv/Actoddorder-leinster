import Mathlib

open scoped BigOperators

namespace CasasAlvero.TwoInteriorWitnessWord

variable {K : Type*} [Field K]

/-- The normalized Hasse-derivative value attached to the coefficient sequence
    b_j and a chosen witness w_k. -/
def normalizedWitnessValue (b w : ℕ → K) (k : ℕ) : K :=
  ∑ j ∈ Finset.range (k + 1),
    (Nat.choose k j : K) * b j * w k ^ (k - j)

/-- Vanishing at the chosen witness determines the next normalized
    coefficient by the exact triangular recurrence. -/
theorem coefficient_recurrence (b w : ℕ → K) (k : ℕ)
    (hk : normalizedWitnessValue b w k = 0) :
    b k = -∑ j ∈ Finset.range k,
      (Nat.choose k j : K) * b j * w k ^ (k - j) := by
  unfold normalizedWitnessValue at hk
  rw [Finset.sum_range_succ] at hk
  simp only [Nat.choose_self, Nat.cast_one, Nat.sub_self, pow_zero,
    one_mul, mul_one] at hk
  linear_combination hk

/-- The derivative of degree one fixes the centroid normalization:
    when b_0=1 and its unique witness is 1, b_1=-1. -/
theorem first_coefficient_is_neg_one (b w : ℕ → K)
    (hb0 : b 0 = 1) (hw1 : w 1 = 1)
    (h : normalizedWitnessValue b w 1 = 0) :
    b 1 = -1 := by
  have hr := coefficient_recurrence b w 1 h
  simp [hw1, hb0] at hr
  exact hr

#print axioms coefficient_recurrence
#print axioms first_coefficient_is_neg_one

end CasasAlvero.TwoInteriorWitnessWord
