import Mathlib

/-!
# Arithmetic side of the common-C3 Goursat obstruction

Both proposed odd-module cores have normal quotient C3. Any proposed
correction factor with a quotient C3 therefore produces two distinct
normal graph subgroups in the direct product, each of index three.
The group-theoretic counting argument is recorded in
research/odd-module-zm-goursat-no-go.md; this file formalises the strict
abundancy inequalities that make those two graphs fatal.
-/

namespace Leinster

/-- Normal-subgroup abundancy ratio of the C7⋊C3 odd-module core. -/
def oddModuleCoreRatio (q : ℚ) : ℚ :=
  (29 * q ^ 3 + 1) / (21 * q ^ 3)

/-- Normal-subgroup abundancy ratio of the C31⋊C3 cube core. -/
def cubeCoreRatio (q : ℚ) : ℚ :=
  (125 * q ^ 3 + 1) / (93 * q ^ 3)

/-- The C7⋊C3 module core has ratio strictly larger than 4/3. -/
theorem oddModuleCoreRatio_gt_four_thirds
    (q : ℚ) (hq : 0 < q) :
    4 / 3 < oddModuleCoreRatio q := by
  have hx : (0 : ℚ) < q ^ 3 := by positivity
  have hden : (0 : ℚ) < 21 * q ^ 3 := by positivity
  unfold oddModuleCoreRatio
  apply (lt_div_iff₀ hden).2
  nlinarith [hx]

/-- The C31⋊C3 cube core also has ratio strictly larger than 4/3. -/
theorem cubeCoreRatio_gt_four_thirds
    (q : ℚ) (hq : 0 < q) :
    4 / 3 < cubeCoreRatio q := by
  have hx : (0 : ℚ) < q ^ 3 := by positivity
  have hden : (0 : ℚ) < 93 * q ^ 3 := by positivity
  unfold cubeCoreRatio
  apply (lt_div_iff₀ hden).2
  nlinarith [hx]

/--
The lower bound contributed by the product-normal subgroups and the
two common-C3 graph subgroups is already strictly larger than two.
-/
theorem oddModule_goursat_lower_bound_gt_two
    (q correctionRatio : ℚ)
    (hq : 0 < q) (hcorr : 1 ≤ correctionRatio) :
    oddModuleCoreRatio q * correctionRatio + 2 / 3 > 2 := by
  have hcore := oddModuleCoreRatio_gt_four_thirds q hq
  have hcorepos : 0 < oddModuleCoreRatio q := by positivity
  have hmul := mul_le_mul_of_nonneg_left hcorr (le_of_lt hcorepos)
  nlinarith

/-- The same common-C3 obstruction applies to the C31 cube core. -/
theorem cubeCore_goursat_lower_bound_gt_two
    (q correctionRatio : ℚ)
    (hq : 0 < q) (hcorr : 1 ≤ correctionRatio) :
    cubeCoreRatio q * correctionRatio + 2 / 3 > 2 := by
  have hcore := cubeCoreRatio_gt_four_thirds q hq
  have hcorepos : 0 < cubeCoreRatio q := by positivity
  have hmul := mul_le_mul_of_nonneg_left hcorr (le_of_lt hcorepos)
  nlinarith

end Leinster
