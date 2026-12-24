import Mathlib

/-!
# Exact correction arithmetic for order-three ZM kernels

For a ZM triple (m, 3^t, r) in which r has exact order three modulo m,
the normal-subgroup formula gives
  δ(ZM(m,3^t,r)) = 1 + δ(m) * (1 - 3^(-t)) / 2.
The odd-module core from the research notes requires correction ratio
  42 q^3 / (29 q^3 + 1).
This file formalises the resulting exact target for δ(m). It rules out
t = 2 using δ(m) ≥ 8/7 for nontrivial m whose prime divisors are all
1 modulo 3, and rules out all t ≥ 3 using only δ(m) ≥ 1.

The t = 1 case remains open here.
-/

namespace Leinster

/-- The required abundancy ratio of the ZM kernel m. -/
def oddZMKernelTarget (q : ℚ) (t : ℕ) : ℚ :=
  (2 / (1 - 1 / (3 : ℚ) ^ t)) *
    (42 * q ^ 3 / (29 * q ^ 3 + 1) - 1)

/-- Closed form of the only remaining candidate, t = 1. -/
theorem oddZMKernelTarget_one (q : ℚ)
    (hden : 29 * q ^ 3 + 1 ≠ 0) :
    oddZMKernelTarget q 1 =
      3 * (13 * q ^ 3 - 1) / (29 * q ^ 3 + 1) := by
  have hden' : 1 + q ^ 3 * 29 ≠ 0 := by nlinarith [hden]
  unfold oddZMKernelTarget
  norm_num
  field_simp [hden, hden']
  <;> ring

/-- For q ≥ 1, the t = 1 target is strictly between 1 and 39/29. -/
theorem oddZMKernelTarget_one_bounds (q : ℚ) (hq : 1 ≤ q) :
    1 < oddZMKernelTarget q 1 ∧
      oddZMKernelTarget q 1 < 39 / 29 := by
  have hden : (0 : ℚ) < 29 * q ^ 3 + 1 := by positivity
  rw [oddZMKernelTarget_one q (ne_of_gt hden)]
  have hx : 1 ≤ q ^ 3 := one_le_pow₀ hq 3
  constructor
  · apply (lt_div_iff₀ hden).2
    nlinarith [hx]
  · apply (div_lt_iff₀ hden).2
    nlinarith [hx]

/-- The t = 2 target is always strictly below 8/7. -/
theorem oddZMKernelTarget_two_lt_eight_sevenths
    (q : ℚ) (hq : 0 < q) :
    oddZMKernelTarget q 2 < 8 / 7 := by
  have hx : 0 < q ^ 3 := by positivity
  have hden : (0 : ℚ) < 29 * q ^ 3 + 1 := by positivity
  have hformula :
      oddZMKernelTarget q 2 =
        (9 / 4) * (13 * q ^ 3 - 1) / (29 * q ^ 3 + 1) := by
    unfold oddZMKernelTarget
    norm_num
    field_simp [ne_of_gt hden]
    <;> ring
  rw [hformula]
  apply (div_lt_iff₀ hden).2
  nlinarith [hx]

/-- For every t ≥ 3, the required kernel abundancy is strictly below 1. -/
private theorem three_pow_ge_27 (t : ℕ) (ht : 3 ≤ t) :
    (27 : ℚ) ≤ (3 : ℚ) ^ t := by
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le ht
  rw [hk, pow_add]
  have hkge : (1 : ℚ) ≤ (3 : ℚ) ^ k :=
    one_le_pow₀ (by norm_num : (1 : ℚ) ≤ 3) k
  norm_num
  nlinarith [hkge]

theorem oddZMKernelTarget_three_le_lt_one
    (q : ℚ) (t : ℕ) (hq : 1 ≤ q) (ht : 3 ≤ t) :
    oddZMKernelTarget q t < 1 := by
  have hx : (1 : ℚ) ≤ q ^ 3 := one_le_pow₀ hq 3
  have ha : (27 : ℚ) ≤ (3 : ℚ) ^ t := three_pow_ge_27 t ht
  have hpowpos : (0 : ℚ) < (3 : ℚ) ^ t := by positivity
  have hden₁ : (0 : ℚ) < (3 : ℚ) ^ t - 1 := by nlinarith [ha]
  have hden₂ : (0 : ℚ) < 29 * q ^ 3 + 1 := by positivity
  have hformula :
      oddZMKernelTarget q t =
        (2 * (3 : ℚ) ^ t * (13 * q ^ 3 - 1)) /
          (((3 : ℚ) ^ t - 1) * (29 * q ^ 3 + 1)) := by
    unfold oddZMKernelTarget
    field_simp [ne_of_gt hpowpos, ne_of_gt hden₁, ne_of_gt hden₂]
    <;> ring
  rw [hformula]
  apply (div_lt_iff₀ (mul_pos hden₁ hden₂)).2
  have hcoeff : 0 ≤ 3 * (3 : ℚ) ^ t - 29 := by nlinarith [ha]
  have hprod : 0 ≤ (3 * (3 : ℚ) ^ t - 29) * q ^ 3 :=
    mul_nonneg hcoeff (le_of_lt (by positivity))
  nlinarith [hprod, ha, hx]

/--
If every prime divisor of m is 1 modulo 3 and m > 1, then m has a
prime divisor at least 7, so its abundancy ratio is at least 8/7.
This arithmetic consequence is supplied as a hypothesis here; the
prime-factorisation proof is a separate formalisation task.
-/
theorem oddZM_t2_no_solution
    (q kernelRatio : ℚ)
    (hq : 0 < q)
    (hlower : 8 / 7 ≤ kernelRatio)
    (heq : kernelRatio = oddZMKernelTarget q 2) :
    False := by
  rw [heq] at hlower
  exact (not_le_of_gt (oddZMKernelTarget_two_lt_eight_sevenths q hq)) hlower

/-- Every nontrivial kernel has abundancy ratio at least one. -/
theorem oddZM_t_ge_three_no_solution
    (q kernelRatio : ℚ) (t : ℕ)
    (hq : 1 ≤ q) (ht : 3 ≤ t)
    (hlower : 1 ≤ kernelRatio)
    (heq : kernelRatio = oddZMKernelTarget q t) :
    False := by
  rw [heq] at hlower
  exact (not_le_of_gt (oddZMKernelTarget_three_le_lt_one q t hq ht)) hlower

end Leinster
