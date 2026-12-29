import Mathlib

/-!
# The exact three-root Hasse obstruction

The companion note proves that a nontrivial characteristic-zero
Casas--Alvero polynomial cannot have exactly three distinct roots.
This file checks the rational arithmetic in the order-(n-2) Hasse
derivative evaluations after centering and affine normalization.
-/

namespace CasasAlvero.ThreeRoot

/-- The second elementary-symmetric contribution from m equal entries. -/
def chooseTwoR (m : ℚ) : ℚ := m * (m - 1) / 2

/-- The second elementary symmetric function of m copies of x
and n copies of y. -/
def twoGroupE2 (m n x y : ℚ) : ℚ :=
  chooseTwoR m * x ^ 2 + chooseTwoR n * y ^ 2 + m * n * x * y

/-- The order-(n-2) Hasse value at the centroid root, for multiplicities
a,b,c at 0,1,-b/c. -/
def centroidValue (b c : ℚ) : ℚ :=
  -b * (b + c) / (2 * c)

/-- The order-(n-2) Hasse value at the root 1. -/
def endpointOneValue (a b c : ℚ) : ℚ :=
  a * (a - 1) / 2
    + (c - 1) * (b + c) ^ 2 / (2 * c)
    + a * (b + c)

/-- The order-(n-2) Hasse value at the root -b/c. -/
def endpointBetaValue (a b c : ℚ) : ℚ :=
  a * (a - 1) * b ^ 2 / (2 * c ^ 2)
    + b * (b - 1) * (b + c) ^ 2 / (2 * c ^ 2)
    + a * b ^ 2 * (b + c) / c ^ 2

/-- At the centroid, the other roots occur with differences -1
and b/c, with multiplicities b and c. -/
theorem centroid_formula (b c : ℚ) (hc : c ≠ 0) :
    twoGroupE2 b c (-1) (b / c) = centroidValue b c := by
  unfold twoGroupE2 chooseTwoR centroidValue
  field_simp [hc]
  <;> ring

/-- At 1, the other-root differences are 1 and (b+c)/c. -/
theorem endpoint_one_formula (a b c : ℚ) (hc : c ≠ 0) :
    twoGroupE2 a c 1 ((b + c) / c) = endpointOneValue a b c := by
  unfold twoGroupE2 chooseTwoR endpointOneValue
  field_simp [hc]
  <;> ring

/-- At -b/c, the other-root differences are -b/c
and -(b+c)/c. -/
theorem endpoint_beta_formula (a b c : ℚ) (hc : c ≠ 0) :
    twoGroupE2 a b (-b / c) (-(b + c) / c) = endpointBetaValue a b c := by
  unfold twoGroupE2 chooseTwoR endpointBetaValue
  field_simp [hc]
  <;> ring

theorem centroid_negative (b c : ℚ) (hb : 0 < b) (hc : 0 < c) :
    centroidValue b c < 0 := by
  unfold centroidValue
  positivity

theorem endpoint_one_positive (a b c : ℚ)
    (ha : 1 ≤ a) (hb : 0 < b) (hc : 1 ≤ c) :
    0 < endpointOneValue a b c := by
  unfold endpointOneValue
  have ha0 : 0 ≤ a - 1 := by linarith
  have hc0 : 0 ≤ c - 1 := by linarith
  positivity

theorem endpoint_beta_positive (a b c : ℚ)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 0 < c) :
    0 < endpointBetaValue a b c := by
  unfold endpointBetaValue
  have ha0 : 0 ≤ a - 1 := by linarith
  have hb0 : 0 ≤ b - 1 := by linarith
  positivity

/-- For positive integer multiplicities, all three order-(n-2)
Hasse evaluations are nonzero. -/
theorem all_three_values_nonzero (a b c : ℚ)
    (ha : 1 ≤ a) (hb : 1 ≤ b) (hc : 1 ≤ c) :
    centroidValue b c ≠ 0 ∧
      endpointOneValue a b c ≠ 0 ∧
      endpointBetaValue a b c ≠ 0 := by
  have hbpos : 0 < b := by linarith
  have hcpos : 0 < c := by linarith
  constructor
  · exact ne_of_lt (centroid_negative b c hbpos hcpos)
  constructor
  · exact ne_of_gt (endpoint_one_positive a b c ha hbpos hc)
  · exact ne_of_gt (endpoint_beta_positive a b c ha hb hcpos)

#print axioms centroid_formula
#print axioms endpoint_one_formula
#print axioms endpoint_beta_formula
#print axioms all_three_values_nonzero

end CasasAlvero.ThreeRoot
