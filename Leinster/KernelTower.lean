import Mathlib

/-!
# A no-go result for the first fixed-core tower

Fix V = C7 × C13 × C19, with C_(3^t) acting through its quotient C3
by the same three nontrivial scalar characters as in the candidate.
Write H_t = V ⋊ C_(3^t).

The normal-subgroup classification gives
  D(H_t) = 2240 * sigma(3^(t-1)) + |H_t|,
so
  delta(H_t) = 1 + (1120/1729) * (1 - 3^(-t)).

This ratio is strictly increasing in t. Thus the correction factor C_833
can match at most one member of this tower. Merely lengthening the central
kernel of the complement cannot produce an infinite family.
-/

namespace Leinster

private theorem one_le_three_pow (t : ℕ) : (1 : ℚ) ≤ (3 : ℚ) ^ t := by
  induction t with
  | zero => norm_num
  | succ t ih =>
      rw [pow_succ]
      nlinarith

/-- The normal-subgroup-sum ratio predicted by the fixed-core tower. -/
def fixedCoreTowerRatio (t : ℕ) : ℚ :=
  1 + (1120 : ℚ) / 1729 * (1 - 1 / (3 : ℚ) ^ t)

/-- Consecutive terms in the fixed-core tower have strictly increasing ratio. -/
theorem fixedCoreTowerRatio_succ (t : ℕ) :
    fixedCoreTowerRatio t < fixedCoreTowerRatio (t + 1) := by
  unfold fixedCoreTowerRatio
  have hp : (0 : ℚ) < (3 : ℚ) ^ t := by positivity
  have hpowge : (1 : ℚ) ≤ (3 : ℚ) ^ t := one_le_three_pow t
  have hpow : (3 : ℚ) ^ t < (3 : ℚ) ^ (t + 1) := by
    rw [pow_succ]
    nlinarith [hpowge]
  have hinv : 1 / (3 : ℚ) ^ (t + 1) < 1 / (3 : ℚ) ^ t := by
    exact one_div_lt_one_div_of_lt hp hpow
  have hc : (0 : ℚ) < (1120 : ℚ) / 1729 := by norm_num
  have hmul :
      (1120 : ℚ) / 1729 * (1 / (3 : ℚ) ^ (t + 1)) <
        (1120 : ℚ) / 1729 * (1 / (3 : ℚ) ^ t) :=
    mul_lt_mul_of_pos_left hinv hc
  linarith

/-- The ratio is strictly monotone on the natural numbers. -/
theorem fixedCoreTowerRatio_strictMono :
    StrictMono fixedCoreTowerRatio := by
  exact strictMono_nat_of_lt_succ fixedCoreTowerRatio_succ

/-- The fixed correction C_833 can match only the t=3 member of this tower. -/
theorem fixedCoreTowerRatio_eq_at_three_iff (t : ℕ) :
    fixedCoreTowerRatio t = fixedCoreTowerRatio 3 ↔ t = 3 := by
  constructor
  · intro h
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hlt' := fixedCoreTowerRatio_strictMono hlt
      linarith
    · have hgt' := fixedCoreTowerRatio_strictMono hgt
      linarith
  · rintro rfl
    rfl

/-- Exact ratio at the known candidate parameter. -/
theorem fixedCoreTowerRatio_three :
    fixedCoreTowerRatio 3 = (833 : ℚ) / 513 := by
  norm_num [fixedCoreTowerRatio]

/-- The fixed correction factor has the reciprocal ratio needed at t=3. -/
theorem candidate_correction_ratio :
    (1026 : ℚ) / 833 = 2 / fixedCoreTowerRatio 3 := by
  norm_num [fixedCoreTowerRatio]


/-- Numerator of the exact correction abundancy target for the fixed-core tower. -/
def fixedCoreCorrectionNumerator (t : ℕ) : ℕ := 3458 * 3 ^ t

/-- Denominator of the exact correction abundancy target for the fixed-core tower. -/
def fixedCoreCorrectionDenominator (t : ℕ) : ℕ := 2849 * 3 ^ t - 1120

/-- The required correction denominator increases at every tower step. -/
theorem fixedCoreCorrectionDenominator_succ (t : ℕ) :
    fixedCoreCorrectionDenominator t <
      fixedCoreCorrectionDenominator (t + 1) := by
  unfold fixedCoreCorrectionDenominator
  have hp : (3 : ℕ) ^ t < (3 : ℕ) ^ (t + 1) := by
    rw [pow_succ]
    have hpos : 0 < (3 : ℕ) ^ t := by positivity
    nlinarith
  have hmul :
      2849 * (3 : ℕ) ^ t < 2849 * (3 : ℕ) ^ (t + 1) :=
    Nat.mul_lt_mul_of_pos_left hp (by omega)
  have hbase : 1120 ≤ 2849 * (3 : ℕ) ^ t := by
    have hpow : 1 ≤ (3 : ℕ) ^ t := by
      induction t with
      | zero => norm_num
      | succ t ih =>
          rw [pow_succ]
          nlinarith
    nlinarith
  omega

/-- The required correction denominators form a strictly increasing sequence. -/
theorem fixedCoreCorrectionDenominator_strictMono :
    StrictMono fixedCoreCorrectionDenominator :=
  strictMono_nat_of_lt_succ fixedCoreCorrectionDenominator_succ

/--
The correction factor required to turn the fixed-core group into a Leinster
group has this exact rational abundancy. This is the parameterised
Diophantine target; finding odd n with this abundancy remains open.
-/
theorem fixedCoreCorrectionTarget (t : ℕ) :
    2 / fixedCoreTowerRatio t =
      (fixedCoreCorrectionNumerator t : ℚ) /
        fixedCoreCorrectionDenominator t := by
  unfold fixedCoreTowerRatio fixedCoreCorrectionNumerator
    fixedCoreCorrectionDenominator
  have hp : (0 : ℚ) < (3 : ℚ) ^ t := by positivity
  have hpow : (1 : ℚ) ≤ (3 : ℚ) ^ t := one_le_three_pow t
  have hnat : 1120 ≤ 2849 * 3 ^ t := by
    have hq : (1120 : ℚ) ≤ 2849 * (3 : ℚ) ^ t := by nlinarith [hpow]
    exact_mod_cast hq
  have hd : (0 : ℚ) < (2849 : ℚ) * (3 : ℚ) ^ t - 1120 := by
    nlinarith [hpow]
  rw [Nat.cast_sub hnat]
  push_cast
  have hden : (2849 : ℚ) * (3 : ℚ) ^ t - 1120 ≠ 0 := ne_of_gt hd
  have hpowne : (3 : ℚ) ^ t ≠ 0 := ne_of_gt hp
  have hcore :
      1 + (1120 : ℚ) / 1729 * (1 - 1 / (3 : ℚ) ^ t) =
        ((2849 : ℚ) * (3 : ℚ) ^ t - 1120) /
          (1729 * (3 : ℚ) ^ t) := by
    field_simp [hpowne]
    <;> ring_nf
  rw [hcore]
  field_simp [hden, hpowne]
  <;> ring_nf

end Leinster
