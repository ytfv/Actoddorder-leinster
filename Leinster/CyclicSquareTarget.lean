import Mathlib

/-!
# The cyclic-square correction target

This file isolates a clean arithmetic reduction for a possible
infinitude construction.  If an odd-order group B has

  |B| = r^2 + r + 1,       D(B) = 2 r^2,

and its product with C_(r^2) has split normal subgroups, then the product
is Leinster: the cyclic factor contributes 1+r+r^2.

The file proves the exact arithmetic identity only.  It does NOT
construct B, prove its normal-subgroup sum, or prove normal-subgroup
splitting for the product.
-/

namespace Leinster

/-- The order required of the proposed nonabelian core. -/
def cyclicSquareCoreOrder (r : ℕ) : ℕ := r ^ 2 + r + 1

/-- The proposed normal-subgroup sum of the core. -/
def cyclicSquareCoreNormalSum (r : ℕ) : ℕ := 2 * r ^ 2

/-- The divisor-order sum of the cyclic group of prime-square order. -/
def cyclicSquareCorrectionSum (r : ℕ) : ℕ := 1 + r + r ^ 2

/-- The cyclic-square construction has exactly the Leinster product identity. -/
theorem cyclicSquare_product_leinster_identity (r : ℕ) :
    cyclicSquareCoreNormalSum r * cyclicSquareCorrectionSum r =
      2 * (cyclicSquareCoreOrder r * r ^ 2) := by
  simp [cyclicSquareCoreNormalSum, cyclicSquareCorrectionSum,
    cyclicSquareCoreOrder]
  ring

/-- Any core data with the proposed order and normal-subgroup sum
satisfies the numerical product equation after the cyclic-square
correction factor is included. -/
theorem cyclicSquare_product_data_identity
    (r coreOrder coreNormalSum correctionNormalSum : ℕ)
    (hOrder : coreOrder = cyclicSquareCoreOrder r)
    (hCore : coreNormalSum = cyclicSquareCoreNormalSum r)
    (hCorrection : correctionNormalSum = cyclicSquareCorrectionSum r) :
    coreNormalSum * correctionNormalSum = 2 * (coreOrder * r ^ 2) := by
  rw [hCore, hCorrection, hOrder]
  exact cyclicSquare_product_leinster_identity r

/-- The corresponding abundancy target for the core is
2 r^2 / (r^2+r+1). -/
theorem cyclicSquare_core_abundancy_target (r : ℕ) :
    (cyclicSquareCoreNormalSum r : ℚ) /
      cyclicSquareCoreOrder r =
        2 * (r : ℚ) ^ 2 / ((r : ℚ) ^ 2 + r + 1) := by
  simp [cyclicSquareCoreNormalSum, cyclicSquareCoreOrder]
  norm_num

/-- The correction ratio is the reciprocal factor needed to turn
the proposed core abundancy into 2. -/
theorem cyclicSquare_correction_ratio (r : ℕ) :
    (cyclicSquareCorrectionSum r : ℚ) / (r : ℚ) ^ 2 =
      ((r : ℚ) ^ 2 + r + 1) / (r : ℚ) ^ 2 := by
  simp [cyclicSquareCorrectionSum]
  ring

/-- A strict increase in r strictly increases the target core order. -/
theorem cyclicSquareCoreOrder_strictMono :
    StrictMono cyclicSquareCoreOrder := by
  apply strictMono_nat_of_lt_succ
  intro r
  simp [cyclicSquareCoreOrder, pow_succ]
  nlinarith

end Leinster
