import Mathlib

/-!
# The C_31 ⋊ C_5 core and a 3-power ZM correction

This file records the exact rational equation arising from the proposed
five-dimensional module core.  It does NOT formalise the group construction
or solve the inverse abundancy equation.
-/

namespace Leinster

/-- The normal-subgroup sum coefficient of the proposed core. -/
def primeThreeCoreA (q : ℚ) : ℚ := 187 * q ^ 5 + 1

/-- The numerator left after subtracting 1 from the required correction ratio. -/
def primeThreeCoreB (q : ℚ) : ℚ := 123 * q ^ 5 - 1

/-- The geometric sum 1 + 3 + ... + 3^(t-1). -/
def primeThreeGeom (t : ℕ) : ℚ :=
  ∑ i ∈ Finset.range t, (3 : ℚ) ^ i

/-- Exact abundancy ratio required of the cyclic kernel of the ZM correction. -/
def primeThreeCorrectionTarget (q : ℚ) (t : ℕ) : ℚ :=
  (3 : ℚ) ^ t / primeThreeGeom t *
    (primeThreeCoreB q / primeThreeCoreA q)

/-- The constant Bezout identity behind the denominator divisibility condition. -/
theorem primeThreeCore_bezout (q : ℚ) :
    123 * primeThreeCoreA q - 187 * primeThreeCoreB q = 310 := by
  unfold primeThreeCoreA primeThreeCoreB
  ring

/-- At t=1 the correction target has a particularly simple form. -/
theorem primeThreeCorrectionTarget_one (q : ℚ) :
    primeThreeCorrectionTarget q 1 =
      3 * primeThreeCoreB q / primeThreeCoreA q := by
  norm_num [primeThreeCorrectionTarget, primeThreeGeom]
  <;> ring

/-- The t=1 target is strictly between 1 and 2 for q ≥ 1. -/
theorem primeThreeCorrectionTarget_one_bounds
    (q : ℚ) (hq : 1 ≤ q) :
    1 < primeThreeCorrectionTarget q 1 ∧
      primeThreeCorrectionTarget q 1 < 2 := by
  have hq5 : 1 ≤ q ^ 5 := one_le_pow₀ hq
  have hA : 0 < primeThreeCoreA q := by
    unfold primeThreeCoreA
    positivity
  rw [primeThreeCorrectionTarget_one]
  constructor
  · apply (lt_div_iff₀ hA).2
    unfold primeThreeCoreB primeThreeCoreA
    nlinarith [hq5]
  · apply (div_lt_iff₀ hA).2
    unfold primeThreeCoreB primeThreeCoreA
    nlinarith [hq5]

/--
If σ(m)/m is the required correction ratio, then the core denominator
A=187q^5+1 must divide 310·3^t·m.  The subsequent congruence calculation
in the research note shows that for the selected q progression the gcd
with 310·3^t is exactly 6, so A/6 must divide m.
-/
theorem primeThree_denominator_dvd
    (A B m sigma geom : ℤ) (t : ℕ)
    (hbez : 123 * A - 187 * B = 310)
    (heq : geom * A * sigma = (3 : ℤ) ^ t * m * B) :
    A ∣ 310 * (3 : ℤ) ^ t * m := by
  refine ⟨123 * (3 : ℤ) ^ t * m - 187 * geom * sigma, ?_⟩
  calc
    310 * (3 : ℤ) ^ t * m =
        (123 * A - 187 * B) * (3 : ℤ) ^ t * m := by rw [hbez]
    _ = A * (123 * (3 : ℤ) ^ t * m - 187 * geom * sigma) := by
      nlinarith [heq]

end Leinster
