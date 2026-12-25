import Mathlib
import Leinster.CyclicNormalSum
import Leinster.Basic
import Leinster.Infinitude
import Leinster.NormalSumProduct

/-!
# The cyclic-square correction target

This file isolates a clean arithmetic reduction for a possible
infinitude construction.  If an odd-order group B has

  |B| = r^2 + r + 1,       D(B) = 2 r^2,

then B × C_(r^2) is Leinster.  The correction group is formally
verified, and coprimality of the two factor orders makes the product
normal-subgroup sum multiplicative.  The file does NOT construct B or
prove that infinitely many such cores exist.
-/

namespace Leinster

noncomputable instance cyclicSquareZModFintype (r : ℕ) :
    Fintype (ZMod (r ^ 2)) := Fintype.ofFinite _

noncomputable instance cyclicSquareMultiplicativeZModFintype (r : ℕ) :
    Fintype (Multiplicative (ZMod (r ^ 2))) := Fintype.ofFinite _

noncomputable section


/-- The order required of the proposed nonabelian core. -/
def cyclicSquareCoreOrder (r : ℕ) : ℕ := r ^ 2 + r + 1

/-- The proposed normal-subgroup sum of the core. -/
def cyclicSquareCoreNormalSum (r : ℕ) : ℕ := 2 * r ^ 2

/-- The divisor-order sum of the cyclic group of prime-square order. -/
def cyclicSquareCorrectionSum (r : ℕ) : ℕ := 1 + r + r ^ 2

/-- The actual cyclic group of prime-square order has correction sum
1+r+r^2, not merely the corresponding formal arithmetic expression. -/
theorem cyclicSquareCorrection_normalSubgroupOrderSum
    (r : ℕ) (hr : Nat.Prime r) :
    normalSubgroupOrderSum (Multiplicative (ZMod (r ^ 2))) =
      cyclicSquareCorrectionSum r := by
  classical
  letI : NeZero (r ^ 2) := ⟨pow_ne_zero 2 hr.ne_zero⟩
  letI : Fintype (ZMod (r ^ 2)) := Fintype.ofFinite _
  letI : Fintype (Multiplicative (ZMod (r ^ 2))) := Fintype.ofFinite _
  rw [normalSubgroupOrderSum_cyclic]
  have hcard : Nat.card (Multiplicative (ZMod (r ^ 2))) = r ^ 2 := by
    rw [Nat.card_eq_fintype_card]
    rw [Fintype.card_congr
      (Multiplicative.toAdd : Multiplicative (ZMod (r ^ 2)) ≃ ZMod (r ^ 2))]
    simp
  rw [hcard]
  simp [cyclicSquareCorrectionSum, Nat.divisors_prime_pow hr 2,
    Finset.sum_range_succ]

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


/--
A core with exactly three normal subgroups (1, K, B) cannot meet the
cyclic-square target once r ≥ 5.  The required middle order would be
m = r^2-r-2, but m would have to divide |B| = r^2+r+1, whose
difference from m is the smaller positive number 2r+3.
-/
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


/--
The target sum of nontrivial proper normal subgroups is more than
two-thirds of the core order for r ≥ 7.  In an odd-order core every
proper subgroup has index at least three, so two proper normal
subgroups cannot supply the required sum.
-/
theorem cyclicSquare_properNormalSum_gt_twoThirds
    (r : ℕ) (hr : 7 ≤ r) :
    2 * cyclicSquareCoreOrder r < 3 * (r ^ 2 - r - 2) := by
  have hmul : 7 * r ≤ r ^ 2 := by
    nlinarith [Nat.mul_le_mul_right r hr]
  have hle : r + 2 ≤ r ^ 2 := by omega
  have hsub : r ^ 2 - r - 2 = r ^ 2 - (r + 2) := by omega
  unfold cyclicSquareCoreOrder
  rw [hsub]
  omega

/--
The cyclic-square correction is automatically coprime to the proposed
core order: any common divisor of r^2 and r^2+r+1 divides 1.
-/
theorem cyclicSquare_core_correction_coprime (r : ℕ) :
    Nat.Coprime (cyclicSquareCoreOrder r) (r ^ 2) := by
  unfold cyclicSquareCoreOrder
  have h : Nat.Coprime r (r + 1) := by
    rw [Nat.coprime_self_add_right]
    exact (Nat.coprime_one_left r).symm
  have hpow : Nat.Coprime (r ^ 2) (r + 1) := Nat.Coprime.pow_left 2 h
  have hsum : Nat.Coprime (r ^ 2 + (r + 1)) (r ^ 2) :=
    (Nat.coprime_self_add_left).2 hpow.symm
  simpa [Nat.add_assoc] using hsum

/-- A group of the proposed core order and the cyclic-square correction
have coprime cardinalities, so the coordinate-splitting theorem applies. -/
theorem cyclicSquare_group_orders_coprime
    (r : ℕ) (G H : Type*) [Group G] [Group H] [Fintype G] [Fintype H]
    (hG : Fintype.card G = cyclicSquareCoreOrder r)
    (hH : Fintype.card H = r ^ 2) :
    Nat.Coprime (Fintype.card G) (Fintype.card H) := by
  rw [hG, hH]
  exact cyclicSquare_core_correction_coprime r


/--
Conditional group-level version of the cyclic-square construction.
If a core has the target order and normal-subgroup sum, and a second
factor has the cyclic-square order-sum, then their coprime direct product
is Leinster.  The remaining construction problem is entirely in the
existence of such cores.
-/
theorem cyclicSquare_product_is_leinster
    (r : ℕ) (G H : Type*) [Group G] [Group H] [Fintype G] [Fintype H]
    (hG : Fintype.card G = cyclicSquareCoreOrder r)
    (hH : Fintype.card H = r ^ 2)
    (hDG : normalSubgroupOrderSum G = cyclicSquareCoreNormalSum r)
    (hDH : normalSubgroupOrderSum H = cyclicSquareCorrectionSum r) :
    IsLeinster (G × H) := by
  have hcop := cyclicSquare_group_orders_coprime r G H hG hH
  unfold IsLeinster
  rw [normalSubgroupOrderSum_mul_of_coprime_card hcop]
  rw [hDG, hDH, Fintype.card_prod, hG, hH]
  simp [cyclicSquareCoreNormalSum, cyclicSquareCorrectionSum,
    cyclicSquareCoreOrder]
  ring

/-- With a prime r, the actual cyclic correction C_(r^2) completes
any core satisfying the two exact target equations. -/
theorem cyclicSquare_product_with_cyclic_correction_isLeinster
    (r : ℕ) (hr : Nat.Prime r)
    (G : Type*) [Group G] [Fintype G]
    (hG : Fintype.card G = cyclicSquareCoreOrder r)
    (hDG : normalSubgroupOrderSum G = cyclicSquareCoreNormalSum r) :
    IsLeinster (G × Multiplicative (ZMod (r ^ 2))) := by
  letI : NeZero (r ^ 2) := ⟨pow_ne_zero 2 hr.ne_zero⟩
  letI : Fintype (ZMod (r ^ 2)) := Fintype.ofFinite _
  letI : Fintype (Multiplicative (ZMod (r ^ 2))) := Fintype.ofFinite _
  have hH : Fintype.card (Multiplicative (ZMod (r ^ 2))) = r ^ 2 := by
    rw [Fintype.card_congr
      (Multiplicative.toAdd : Multiplicative (ZMod (r ^ 2)) ≃ ZMod (r ^ 2))]
    simp
  exact cyclicSquare_product_is_leinster r G
    (Multiplicative (ZMod (r ^ 2))) hG hH hDG
    (cyclicSquareCorrection_normalSubgroupOrderSum r hr)

/-- For odd prime r, the cyclic-square construction preserves odd order. -/
theorem cyclicSquare_product_with_cyclic_correction_isOddOrderLeinster
    (r : ℕ) (hr : Nat.Prime r) (hrOdd : Odd r)
    (G : Type*) [Group G] [Fintype G]
    (hG : Fintype.card G = cyclicSquareCoreOrder r)
    (hDG : normalSubgroupOrderSum G = cyclicSquareCoreNormalSum r) :
    IsOddOrderLeinster (G × Multiplicative (ZMod (r ^ 2))) := by
  letI : NeZero (r ^ 2) := ⟨pow_ne_zero 2 hr.ne_zero⟩
  letI : Fintype (ZMod (r ^ 2)) := Fintype.ofFinite _
  letI : Fintype (Multiplicative (ZMod (r ^ 2))) := Fintype.ofFinite _
  refine ⟨cyclicSquare_product_with_cyclic_correction_isLeinster
    r hr G hG hDG, ?_⟩
  rw [Fintype.card_prod, hG]
  have hcard : Fintype.card (Multiplicative (ZMod (r ^ 2))) = r ^ 2 := by
    rw [Fintype.card_congr
      (Multiplicative.toAdd : Multiplicative (ZMod (r ^ 2)) ≃ ZMod (r ^ 2))]
    simp
  rw [hcard]
  have hr2 : Odd (r ^ 2) := by
    rcases hrOdd with ⟨k, hk⟩
    rw [hk]
    refine ⟨2 * k ^ 2 + 2 * k, ?_⟩
    ring
  have hcore : Odd (r ^ 2 + r + 1) := by
    rcases hrOdd with ⟨k, hk⟩
    rw [hk]
    refine ⟨2 * k ^ 2 + 3 * k + 1, ?_⟩
    ring
  exact hcore.mul hr2

/-- A nonabelian core of the required type yields a witness for the
canonical odd-order nonabelian Leinster predicate. -/
theorem cyclicSquare_product_hasOddOrderNonabelianLeinster
    (r : ℕ) (hr : Nat.Prime r) (hrOdd : Odd r)
    (G : Type*) [Group G] [Fintype G]
    (hG : Fintype.card G = cyclicSquareCoreOrder r)
    (hDG : normalSubgroupOrderSum G = cyclicSquareCoreNormalSum r)
    (hnonab : ∃ x y : G, x * y ≠ y * x) :
    HasOddOrderNonabelianLeinster
      (Fintype.card (G × Multiplicative (ZMod (r ^ 2)))) := by
  letI : NeZero (r ^ 2) := ⟨pow_ne_zero 2 hr.ne_zero⟩
  letI : Fintype (ZMod (r ^ 2)) := Fintype.ofFinite _
  apply hasOddOrderNonabelianLeinster_of_group
  · exact cyclicSquare_product_with_cyclic_correction_isOddOrderLeinster
      r hr hrOdd G hG hDG
  · rcases hnonab with ⟨x, y, hxy⟩
    exact ⟨(x, 1), (y, 1), by simpa using hxy⟩

end

end Leinster
