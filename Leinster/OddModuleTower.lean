import Mathlib

/-!
# Arithmetic forced by the odd-module extension

Conditional on the representation and normal-subgroup classification in
research/odd-module-infinitude.md, the extension over F_q^3 has ratio
(29 q^3 + 1)/(21 q^3). A cyclic correction must therefore have ratio
42 q^3/(29 q^3 + 1). This file formalises the exact rational identity and
the monotonicity of that target. It does not assert that a cyclic correction
exists for any q, let alone infinitely many q.
-/

namespace Leinster

/-- Predicted normal-subgroup-order ratio of the F_q^3 extension. -/
def oddModuleExtensionRatio (q : ℕ) : ℚ :=
  (29 * (q : ℚ) ^ 3 + 1) / (21 * (q : ℚ) ^ 3)

/-- The exact cyclic correction ratio required by the Leinster equation. -/
def oddModuleCorrectionRatio (q : ℕ) : ℚ :=
  2 / oddModuleExtensionRatio q

/-- The correction equation in a denominator-cleared form. -/
theorem oddModuleCorrectionRatio_eq (q : ℕ) (hq : 0 < q) :
    oddModuleCorrectionRatio q =
      42 * (q : ℚ) ^ 3 / (29 * (q : ℚ) ^ 3 + 1) := by
  have hqQ : (q : ℚ) ≠ 0 := by
    exact_mod_cast (Nat.ne_of_gt hq)
  unfold oddModuleCorrectionRatio oddModuleExtensionRatio
  have hden : 29 * (q : ℚ) ^ 3 + 1 ≠ 0 := by positivity
  field_simp
  <;> ring

/-- The q=29 target is an explicit reduced rational. -/
theorem oddModuleCorrectionRatio_29 :
    oddModuleCorrectionRatio 29 = (512169 : ℚ) / 353641 := by
  norm_num [oddModuleCorrectionRatio, oddModuleExtensionRatio]

/-- The correction target strictly increases with the field-size parameter. -/
theorem oddModuleCorrectionRatio_strictMono :
    StrictMono (fun q : ℕ => oddModuleCorrectionRatio q) := by
  intro q r hqr
  change oddModuleCorrectionRatio q < oddModuleCorrectionRatio r
  by_cases hq : q = 0
  · subst q
    have hr : 0 < r := by omega
    rw [oddModuleCorrectionRatio_eq r hr]
    norm_num [oddModuleCorrectionRatio, oddModuleExtensionRatio]
    positivity
  · have hqpos : 0 < q := Nat.pos_of_ne_zero hq
    have hrpos : 0 < r := by omega
    rw [oddModuleCorrectionRatio_eq q hqpos,
      oddModuleCorrectionRatio_eq r hrpos]
    have hxy : (q : ℚ) < (r : ℚ) := by exact_mod_cast hqr
    have hcube : (q : ℚ) ^ 3 < (r : ℚ) ^ 3 := by
      have hfactor : 0 <
          (r : ℚ) ^ 2 + (r : ℚ) * (q : ℚ) + (q : ℚ) ^ 2 := by
        positivity
      have hdiff : (0 : ℚ) < (r : ℚ) - (q : ℚ) := sub_pos.mpr hxy
      nlinarith [mul_pos hdiff hfactor]
    have hqden : (0 : ℚ) < 29 * (q : ℚ) ^ 3 + 1 := by positivity
    have hrden : (0 : ℚ) < 29 * (r : ℚ) ^ 3 + 1 := by positivity
    apply (div_lt_div_iff₀ hqden hrden).2
    nlinarith [hcube]

/-- A fixed correction group can match at most one field-size parameter. -/
theorem oddModuleCorrectionRatio_eq_iff (q r : ℕ) :
    oddModuleCorrectionRatio q = oddModuleCorrectionRatio r ↔ q = r := by
  constructor
  · intro h
    exact oddModuleCorrectionRatio_strictMono.injective h
  · rintro rfl
    rfl

end Leinster
