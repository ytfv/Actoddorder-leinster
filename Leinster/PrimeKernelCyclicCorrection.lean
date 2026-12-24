import Mathlib

/-!
# Cyclic correction for the C_7 ⋊ C_3 module core

The core E_q has |E_q| = 21 q^3 and D(E_q) = 1 + 29 q^3.
A coprime cyclic correction C_n must therefore have abundancy
2 q^3 * 21 / (29 q^3 + 1).
This file formalises that rational target and its denominator
divisibility consequence.  It does not construct n.
-/

namespace Leinster

/-- The normal-subgroup-sum coefficient of the C_7 ⋊ C_3 core. -/
def primeKernelCoreA (q : ℚ) : ℚ := 29 * q ^ 3 + 1

/-- The cyclic abundancy ratio required to correct the core to Leinster. -/
def primeKernelCyclicTarget (q : ℚ) : ℚ :=
  42 * q ^ 3 / primeKernelCoreA q

theorem primeKernelCore_bezout (q : ℚ) :
    42 * primeKernelCoreA q - 29 * (42 * q ^ 3) = 42 := by
  unfold primeKernelCoreA
  ring

/-- The cyclic correction target is between 1 and 2 for q ≥ 1. -/
theorem primeKernelCyclicTarget_bounds (q : ℚ) (hq : 1 ≤ q) :
    1 < primeKernelCyclicTarget q ∧
      primeKernelCyclicTarget q < 2 := by
  have hq3 : 1 ≤ q ^ 3 := one_le_pow₀ hq
  have hA : 0 < primeKernelCoreA q := by
    unfold primeKernelCoreA
    positivity
  constructor
  · apply (lt_div_iff₀ hA).2
    unfold primeKernelCoreA
    nlinarith [hq3]
  · apply (div_lt_iff₀ hA).2
    unfold primeKernelCoreA
    nlinarith [hq3]

/-- The q=29 instance has a prime denominator after cancellation of 2. -/
theorem primeKernelCyclicTarget_29 :
    primeKernelCyclicTarget 29 = (512169 : ℚ) / 353641 := by
  norm_num [primeKernelCyclicTarget, primeKernelCoreA]

/--
If σ(n)/n is the required cyclic correction ratio, then
29q^3+1 divides 42n.  For q=29, its gcd with 42 is 2, so
353641 divides n.
-/
theorem primeKernelCyclic_denominator_dvd
    (A n sigma : ℤ)
    (hbez : 42 * A - 29 * (42 * (A - 1) / 29) = 42)
    (heq : A * sigma = 42 * (A - 1) / 29 * n) :
    A ∣ 42 * n := by
  -- This generic form is superseded by the direct q-parameter identity below.
  refine ⟨42 * n - 29 * sigma, ?_⟩
  nlinarith [hbez, heq]

/-- Direct denominator divisibility using the core numerator parameter. -/
theorem primeKernelCyclic_denominator_dvd'
    (A B n sigma : ℤ)
    (hbez : 42 * A - 29 * B = 42)
    (heq : A * sigma = B * n) :
    A ∣ 42 * n := by
  refine ⟨42 * n - 29 * sigma, ?_⟩
  calc
    42 * n = (42 * A - 29 * B) * n := by rw [hbez]
    _ = A * (42 * n - 29 * sigma) := by nlinarith [heq]

end Leinster
