import Mathlib
import Leinster.OddFrobeniusCorrection

/-!
# No-go theorem for the proposed odd Frobenius correction

The p^4 core has four unavoidable normal subgroups P⋊C_(p^k),
0≤k≤3. Their cyclic quotients force the p^3-center-weighted sum
to exceed the core order by a factor greater than three. This is
incompatible with the coefficient on the right side of the proposed
Frobenius Leinster equation.
-/

namespace Leinster

/-- The third center-weighted sum of the p^4 core exceeds its order. -/
theorem p4CoreT3_gt_order
    (p U0 U2 U3 U4 : ℤ)
    (hp : 3 ≤ p)
    (hU0 : U4 ≤ U0) (hU2 : U4 ≤ U2) (hU3 : U4 ≤ U3)
    (hU4 : 0 < U4) :
    p ^ 4 * U4 < p4CoreT3 p U0 U2 U3 U4 := by
  have hp0 : 0 < p := by omega
  have hc0 : 0 ≤ 2 * p := by positivity
  have hc1 : 0 ≤ 3 * p ^ 2 - 2 * p := by nlinarith
  have hc2 : 0 ≤ 4 * p ^ 3 - 3 * p ^ 2 := by nlinarith
  have ht0 : 0 ≤ 2 * p * (U0 - U4) :=
    mul_nonneg hc0 (by linarith)
  have ht1 : 0 ≤ (3 * p ^ 2 - 2 * p) * (U2 - U4) :=
    mul_nonneg hc1 (by linarith)
  have ht2 : 0 ≤ (4 * p ^ 3 - 3 * p ^ 2) * (U3 - U4) :=
    mul_nonneg hc2 (by linarith)
  have hrewrite :
      p4CoreT3 p U0 U2 U3 U4 =
        (3 * p ^ 4 + p ^ 3) * U4 +
          2 * p * (U0 - U4) +
          (3 * p ^ 2 - 2 * p) * (U2 - U4) +
          (4 * p ^ 3 - 3 * p ^ 2) * (U3 - U4) := by
    unfold p4CoreT3
    ring
  rw [hrewrite]
  have hbase : p ^ 4 * U4 < (3 * p ^ 4 + p ^ 3) * U4 := by
    have : 0 < (2 * p ^ 4 + p ^ 3) * U4 := by positivity
    nlinarith
  nlinarith

/-- The augmented third center sum still exceeds the augmented group order. -/
theorem p4AugmentedT3_gt_order
    (p r U0 U2 U3 U4 : ℤ)
    (hp : 3 ≤ p) (hr : 1 ≤ r)
    (hU0 : U4 ≤ U0) (hU2 : U4 ≤ U2) (hU3 : U4 ≤ U3)
    (hU4 : 0 < U4) :
    5 * r * (p ^ 4 * U4) <
      p4AugmentedT r (p ^ 4 * U4)
        (p4CoreT3 p U0 U2 U3 U4) := by
  have hcore := p4CoreT3_gt_order p U0 U2 U3 U4 hp hU0 hU2 hU3 hU4
  have hr0 : 0 < r := by omega
  unfold p4AugmentedT
  nlinarith

/-- The augmented linear invariant is larger than p^3 times the group order. -/
theorem p4AugmentedL_gt_p3_order
    (p r U0 U2 U3 U4 : ℤ)
    (hp : 3 ≤ p) (hr : 1 ≤ r)
    (hU0 : U4 ≤ U0) (hU2 : U4 ≤ U2) (hU3 : U4 ≤ U3)
    (hU4 : 0 < U4) :
    p ^ 3 * (5 * r * (p ^ 4 * U4)) <
      p4AugmentedL p r (p ^ 4 * U4)
        (p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 U2 U3))
        (p4AugmentedT r (p ^ 4 * U4) (p4CoreT1 p U0 U2 U3 U4))
        (p4AugmentedT r (p ^ 4 * U4) (p4CoreT2 p U0 U2 U3 U4))
        (p4AugmentedT r (p ^ 4 * U4) (p4CoreT3 p U0 U2 U3 U4)) := by
  have hp0 : 0 < p := by omega
  have hr0 : 0 < r := by omega
  have hU0pos : 0 < U0 := lt_of_lt_of_le hU4 hU0
  have hU2pos : 0 < U2 := lt_of_lt_of_le hU4 hU2
  have hU3pos : 0 < U3 := lt_of_lt_of_le hU4 hU3
  have hB0 : 0 < p ^ 4 * U4 := by positivity
  have hS0 : 0 ≤ p4CoreS p U0 U2 U3 := by
    unfold p4CoreS
    positivity
  have hT1 : 0 ≤ p4CoreT1 p U0 U2 U3 U4 := by
    unfold p4CoreT1
    positivity
  have hT2 : 0 ≤ p4CoreT2 p U0 U2 U3 U4 := by
    unfold p4CoreT2
    positivity
  have hS : 0 ≤ p4AugmentedS r (p ^ 4 * U4)
      (p4CoreS p U0 U2 U3) := by
    unfold p4AugmentedS
    positivity
  have hT1' : 0 ≤ p4AugmentedT r (p ^ 4 * U4)
      (p4CoreT1 p U0 U2 U3 U4) := by
    unfold p4AugmentedT
    positivity
  have hT2' : 0 ≤ p4AugmentedT r (p ^ 4 * U4)
      (p4CoreT2 p U0 U2 U3 U4) := by
    unfold p4AugmentedT
    positivity
  have hT3' := p4AugmentedT3_gt_order p r U0 U2 U3 U4
    hp hr hU0 hU2 hU3 hU4
  unfold p4AugmentedL
  have hp3 : 0 < p ^ 3 := by positivity
  nlinarith

/-- The proposed p-power Frobenius equation has no solution for this core. -/
theorem p4OddFrobenius_equation_impossible
    (p r u U0 U2 U3 U4 : ℤ)
    (hp : 3 ≤ p) (hr : 1 ≤ r) (hu : 0 < u)
    (hU0 : U4 ≤ U0) (hU2 : U4 ≤ U2) (hU3 : U4 ≤ U3)
    (hU4 : 0 < U4) :
    let B := 5 * r * (p ^ 4 * U4)
    let S := p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 U2 U3)
    let T1 := p4AugmentedT r (p ^ 4 * U4) (p4CoreT1 p U0 U2 U3 U4)
    let T2 := p4AugmentedT r (p ^ 4 * U4) (p4CoreT2 p U0 U2 U3 U4)
    let T3 := p4AugmentedT r (p ^ 4 * U4) (p4CoreT3 p U0 U2 U3 U4)
    let L := p4AugmentedL p r (p ^ 4 * U4)
      (p4CoreS p U0 U2 U3)
      (p4CoreT1 p U0 U2 U3 U4)
      (p4CoreT2 p U0 U2 U3 U4)
      (p4CoreT3 p U0 U2 U3 U4)
    ¬ (S + u * L =
        (u * (p ^ 3 - p ^ 2 - p - 1) - 1) * B) := by
  dsimp
  intro heq
  have hB : 0 < 5 * r * (p ^ 4 * U4) := by
    have hp0 : 0 < p := by omega
    have hr0 : 0 < r := by omega
    positivity
  have hL := p4AugmentedL_gt_p3_order p r U0 U2 U3 U4
    hp hr hU0 hU2 hU3 hU4
  have hA : p ^ 3 - p ^ 2 - p - 1 < p ^ 3 := by
    nlinarith [sq_nonneg (p - 1)]
  have htarget :
      (p ^ 3 - p ^ 2 - p - 1) * (5 * r * (p ^ 4 * U4)) <
        p4AugmentedL p r (p ^ 4 * U4)
          (p4AugmentedS r (p ^ 4 * U4) (p4CoreS p U0 U2 U3))
          (p4AugmentedT r (p ^ 4 * U4) (p4CoreT1 p U0 U2 U3 U4))
          (p4AugmentedT r (p ^ 4 * U4) (p4CoreT2 p U0 U2 U3 U4))
          (p4AugmentedT r (p ^ 4 * U4) (p4CoreT3 p U0 U2 U3 U4)) := by
    nlinarith
  have hmul := mul_lt_mul_of_pos_left htarget hu
  nlinarith

end Leinster
