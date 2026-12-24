import Mathlib
import Leinster.Basic
import Leinster.CoprimeNormalSum

/-!
# The cyclic-square correction target

This file isolates a clean arithmetic reduction for a possible
infinitude construction. If an odd-order group B has
  |B| = r^2 + r + 1, D(B) = 2 r^2,
and its product with C_(r^2) has split normal subgroups, then the product
is Leinster. The file proves the exact arithmetic identity only.
-/

namespace Leinster

def cyclicSquareCoreOrder (r : ℕ) : ℕ := r ^ 2 + r + 1
def cyclicSquareCoreNormalSum (r : ℕ) : ℕ := 2 * r ^ 2
def cyclicSquareCorrectionSum (r : ℕ) : ℕ := 1 + r + r ^ 2

theorem cyclicSquare_product_leinster_identity (r : ℕ) :
    cyclicSquareCoreNormalSum r * cyclicSquareCorrectionSum r =
      2 * (cyclicSquareCoreOrder r * r ^ 2) := by
  simp [cyclicSquareCoreNormalSum, cyclicSquareCorrectionSum,
    cyclicSquareCoreOrder]
  ring

theorem cyclicSquare_product_data_identity
    (r coreOrder coreNormalSum correctionNormalSum : ℕ)
    (hOrder : coreOrder = cyclicSquareCoreOrder r)
    (hCore : coreNormalSum = cyclicSquareCoreNormalSum r)
    (hCorrection : correctionNormalSum = cyclicSquareCorrectionSum r) :
    coreNormalSum * correctionNormalSum = 2 * (coreOrder * r ^ 2) := by
  rw [hCore, hCorrection, hOrder]
  exact cyclicSquare_product_leinster_identity r

theorem cyclicSquare_core_abundancy_target (r : ℕ) :
    (cyclicSquareCoreNormalSum r : ℚ) /
      cyclicSquareCoreOrder r =
        2 * (r : ℚ) ^ 2 / ((r : ℚ) ^ 2 + r + 1) := by
  simp [cyclicSquareCoreNormalSum, cyclicSquareCoreOrder]

theorem cyclicSquare_correction_ratio (r : ℕ) :
    (cyclicSquareCorrectionSum r : ℚ) / (r : ℚ) ^ 2 =
      ((r : ℚ) ^ 2 + r + 1) / (r : ℚ) ^ 2 := by
  simp [cyclicSquareCorrectionSum]
  ring

theorem cyclicSquareCoreOrder_strictMono :
    StrictMono cyclicSquareCoreOrder := by
  apply strictMono_nat_of_lt_succ
  intro r
  simp [cyclicSquareCoreOrder, pow_succ]
  nlinarith

theorem cyclicSquare_three_normal_subgroup_obstruction
    (r m : ℕ) (hr : 5 ≤ r)
    (hsum : 1 + m + cyclicSquareCoreOrder r = 2 * r ^ 2)
    (hdiv : m ∣ cyclicSquareCoreOrder r) : False := by
  have hmul : 5 * r ≤ r ^ 2 := by
    nlinarith [Nat.mul_le_mul_right r hr]
  have hmval : m = r ^ 2 - r - 2 := by
    simp [cyclicSquareCoreOrder] at hsum
    have hle : r + 2 ≤ r ^ 2 := by omega
    omega
  have hmpos : 0 < m := by rw [hmval]; omega
  have hlarge : 3 * r + 5 < r ^ 2 := by nlinarith
  have hdiff : 2 * r + 3 < m := by
    rw [hmval]
    omega
  have hN : cyclicSquareCoreOrder r = m + (2 * r + 3) := by
    rw [hmval]
    simp [cyclicSquareCoreOrder]
    omega
  rcases hdiv with ⟨k, hk⟩
  have hkpos : 0 < k := by
    by_contra h
    have hk0 : k = 0 := by omega
    subst k
    simp [cyclicSquareCoreOrder] at hk
  have hkne : k ≠ 1 := by
    intro hk1
    subst k
    rw [hN] at hk
    omega
  have hkge : 2 ≤ k := by omega
  have hmul2 : 2 * m ≤ m * k := by
    simpa [Nat.mul_comm] using Nat.mul_le_mul_left m hkge
  have hNlt : cyclicSquareCoreOrder r < 2 * m := by
    rw [hN]
    omega
  rw [hk] at hNlt
  omega

/-- The cyclic-square correction is automatically coprime to the proposed core order. -/
theorem cyclicSquare_core_correction_coprime (r : ℕ) :
    Nat.Coprime (cyclicSquareCoreOrder r) (r ^ 2) := by
  unfold cyclicSquareCoreOrder
  have h : Nat.Coprime r (r + 1) := by
    rw [Nat.coprime_self_add_right]
    exact (Nat.coprime_one_left r).symm
  have hpow : Nat.Coprime (r ^ 2) (r + 1) :=
    Nat.Coprime.pow_left 2 h
  have hsum : Nat.Coprime (r ^ 2 + (r + 1)) (r ^ 2) :=
    (Nat.coprime_self_add_left).2 hpow.symm
  simpa [Nat.add_assoc] using hsum

theorem cyclicSquare_group_orders_coprime
    (r : ℕ) (G H : Type*) [Group G] [Group H] [Fintype G] [Fintype H]
    (hG : Fintype.card G = cyclicSquareCoreOrder r)
    (hH : Fintype.card H = r ^ 2) :
    Nat.Coprime (Fintype.card G) (Fintype.card H) := by
  rw [hG, hH]
  exact cyclicSquare_core_correction_coprime r

theorem cyclicSquare_product_is_leinster
    (r : ℕ) (G H : Type*) [Group G] [Group H] [Fintype G] [Fintype H]
    (hG : Fintype.card G = cyclicSquareCoreOrder r)
    (hH : Fintype.card H = r ^ 2)
    (hDG : normalSubgroupOrderSum G = cyclicSquareCoreNormalSum r)
    (hDH : normalSubgroupOrderSum H = cyclicSquareCorrectionSum r) :
    IsLeinster (G × H) := by
  unfold IsLeinster
  rw [normalSubgroupOrderSum_coprime_product
    (cyclicSquare_group_orders_coprime r G H hG hH)]
  rw [Fintype.card_prod, hDG, hDH, hG, hH]
  simp [cyclicSquareCoreNormalSum, cyclicSquareCorrectionSum,
    cyclicSquareCoreOrder]
  ring

end Leinster
