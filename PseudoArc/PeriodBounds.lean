import Mathlib

/-!
# Period-window arithmetic for the sawtooth argument

These lemmas isolate the numerical consequences of
  0 < δ, δ P² ≤ 1/1000.
They do not assert that the geometric period blocks or tent intervals in
the sawtooth construction satisfy the hypotheses; that identification is
part of the still-missing construction-specific bridge.
-/

namespace PseudoArc

/-- The original window contains at least the real-valued lower bound
100 P - 2 for the number of complete period blocks, once the usual
two-endpoint loss is accounted for. -/
theorem original_period_window_bound
    (δ : ℝ) (P : ℕ)
    (hδ : 0 < δ)
    (hP : 1 ≤ P)
    (hsmall : δ * (P : ℝ)^2 ≤ (1 : ℝ) / 1000) :
    (100 : ℝ) * P - 2 ≤ 1 / (10 * δ * P) := by
  have hden : 0 < 10 * δ * (P : ℝ) := by positivity
  apply (le_div_iff₀ hden).2
  nlinarith [hsmall]

/-- Doubling the period changes δ P² by a factor of four, but the
resulting bound is still strong enough for the wider-period estimate. -/
theorem doubled_period_small
    (δ : ℝ) (P : ℕ)
    (hsmall : δ * (P : ℝ)^2 ≤ (1 : ℝ) / 1000) :
    δ * ((2 * P : ℕ) : ℝ)^2 ≤ (1 : ℝ) / 250 := by
  norm_num
  nlinarith [hsmall]

/-- After doubling, the number of complete blocks still has the
25 Pbar - 2 lower bound. -/
theorem doubled_period_window_bound
    (δ : ℝ) (Pbar : ℕ)
    (hδ : 0 < δ)
    (hP : 1 ≤ Pbar)
    (hsmall : δ * (Pbar : ℝ)^2 ≤ (1 : ℝ) / 250) :
    (25 : ℝ) * Pbar - 2 ≤ 1 / (10 * δ * Pbar) := by
  have hden : 0 < 10 * δ * (Pbar : ℝ) := by positivity
  apply (le_div_iff₀ hden).2
  nlinarith [hsmall]

/-- Original-period axis-overlap margin: the proposed estimate
96 P - 2 is strictly larger than 2 τ whenever 1 ≤ τ ≤ P. -/
theorem original_axis_overlap_margin
    (P : ℕ) (τ : ℝ)
    (hP : 1 ≤ P)
    (hτ₁ : 1 ≤ τ)
    (hτ₂ : τ ≤ P) :
    2 * τ < 96 * P - 2 := by
  have hP' : (1 : ℝ) ≤ P := by exact_mod_cast hP
  have hτ₂' : τ ≤ (P : ℝ) := hτ₂
  nlinarith

/-- Doubled-period axis-overlap margin, with Pbar ≥ 2. -/
theorem doubled_axis_overlap_margin
    (Pbar : ℕ) (τ : ℝ)
    (hP : 2 ≤ Pbar)
    (hτ₁ : 1 ≤ τ)
    (hτ₂ : τ ≤ Pbar) :
    2 * τ < 21 * Pbar - 2 := by
  have hP' : (2 : ℝ) ≤ Pbar := by exact_mod_cast hP
  have hτ₂' : τ ≤ (Pbar : ℝ) := hτ₂
  nlinarith

end PseudoArc
