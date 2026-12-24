import Mathlib
import Leinster.Basic
import Leinster.NormalSumProduct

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

/-- The target core order is odd whenever the correction prime is odd. -/
theorem cyclicSquareCoreOrder_odd {r : ℕ} (hr : Odd r) :
    Odd (cyclicSquareCoreOrder r) := by
  rcases hr with ⟨k, hk⟩
  refine ⟨2 * k ^ 2 + 3 * k + 1, ?_⟩
  rw [cyclicSquareCoreOrder, hk]
  ring

/--
Every proper divisor of an odd number is at most one third of it.
The quotient is an odd integer greater than one, hence at least three.
-/
theorem proper_odd_divisor_le_third
    {N d : ℕ} (hN : Odd N) (hd : d ∣ N) (hproper : d < N) :
    3 * d ≤ N := by
  rcases hd with ⟨k, hk⟩
  have hkpos : 0 < k := by
    by_contra h
    have hk0 : k = 0 := by omega
    rw [hk0] at hk
    simp at hk
    rcases hN with ⟨j, hj⟩
    omega
  have hkne1 : k ≠ 1 := by
    intro h
    subst k
    simp at hk
    omega
  have hkne2 : k ≠ 2 := by
    intro h
    subst k
    rcases hN with ⟨j, hj⟩
    omega
  have hkge3 : 3 ≤ k := by omega
  have hmul := Nat.mul_le_mul_left d hkge3
  calc
    3 * d = d * 3 := by omega
    _ ≤ d * k := hmul
    _ = N := hk.symm

/--
A core with exactly four normal subgroups cannot meet the cyclic-square
target for odd r≥7.  Its two nontrivial proper normal subgroups would
have orders a,b dividing the odd core order, so each is at most |B|/3.
Their sum is then too small to reach the required proper-normal sum.
-/
theorem cyclicSquare_four_normal_subgroup_obstruction
    (r a b : ℕ) (hr : 7 ≤ r) (hrodd : Odd r)
    (haDiv : a ∣ cyclicSquareCoreOrder r)
    (haProper : a < cyclicSquareCoreOrder r)
    (hbDiv : b ∣ cyclicSquareCoreOrder r)
    (hbProper : b < cyclicSquareCoreOrder r)
    (hsum : 1 + a + b + cyclicSquareCoreOrder r = 2 * r ^ 2) :
    False := by
  have hNodd : Odd (cyclicSquareCoreOrder r) :=
    cyclicSquareCoreOrder_odd hrodd
  have ha3 := proper_odd_divisor_le_third hNodd haDiv haProper
  have hb3 := proper_odd_divisor_le_third hNodd hbDiv hbProper
  have hsum' : a + b = r ^ 2 - r - 2 := by
    simp [cyclicSquareCoreOrder] at hsum
    omega
  have hr2 : 7 * r ≤ r ^ 2 := by
    have h := Nat.mul_le_mul_left r hr
    nlinarith
  have hquad : 0 < r ^ 2 - 5 * r - 8 := by omega
  have hbound : 3 * (a + b) ≤ 2 * cyclicSquareCoreOrder r := by
    nlinarith
  have hstrict : 2 * cyclicSquareCoreOrder r < 3 * (a + b) := by
    rw [hsum']
    simp [cyclicSquareCoreOrder]
    omega
  exact (Nat.not_lt_of_ge hbound) hstrict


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
    cyclicSquareCoreOrder, Fintype.card_prod]
  ring

/--
A squarefree order-three ZM core has even normal-subgroup sum factor
a and odd kernel order factor b. Its abundancy correction cannot be a
single cyclic prime square: the exact equation has 2-adic valuation
one on the left and at least two on the right. This is uniform in the
complement exponent.
-/
theorem orderThreeZM_cyclicSquare_correction_impossible
    (t a b r : ℕ) (ha : 2 ∣ a) (hb : Odd b) (hr : Odd r)
    (heq :
      (r ^ 2 + r + 1) *
          (2 * 3 ^ t * b + (3 ^ t - 1) * a) =
        4 * 3 ^ t * b * r ^ 2) :
    False := by
  rcases ha with ⟨a₀, ha₀⟩
  rcases hb with ⟨b₀, hb₀⟩
  rcases hr with ⟨r₀, hr₀⟩
  have h3 : Odd (3 ^ t) := (by norm_num : Odd 3).pow
  rcases h3 with ⟨k, hk⟩
  let d : ℕ := 3 ^ t * b + k * a
  have hd : Odd d := by
    refine ⟨2 * k * b₀ + k + b₀ + k * a₀, ?_⟩
    dsimp [d]
    rw [hb₀, ha₀, hk]
    ring
  have hX : Odd (r ^ 2 + r + 1) := by
    refine ⟨2 * r₀ ^ 2 + 3 * r₀ + 1, ?_⟩
    rw [hr₀]
    ring
  have hcoeff :
      2 * 3 ^ t * b + (3 ^ t - 1) * a = 2 * d := by
    dsimp [d]
    rw [hk, ha₀]
    ring
  have hmul :
      2 * ((r ^ 2 + r + 1) * d) =
        2 * (2 * 3 ^ t * b * r ^ 2) := by
    calc
      2 * ((r ^ 2 + r + 1) * d) =
          (r ^ 2 + r + 1) * (2 * d) := by ring
      _ = 4 * 3 ^ t * b * r ^ 2 := by rw [← hcoeff]; exact heq
      _ = 2 * (2 * 3 ^ t * b * r ^ 2) := by ring
  have hcancel :
      (r ^ 2 + r + 1) * d = 2 * 3 ^ t * b * r ^ 2 :=
    Nat.eq_of_mul_eq_mul_left (by omega) hmul
  have hprodOdd : Odd ((r ^ 2 + r + 1) * d) := hX.mul hd
  have hprodEven : Even ((r ^ 2 + r + 1) * d) :=
    ⟨3 ^ t * b * r ^ 2, by simpa [two_mul, mul_assoc, mul_left_comm, mul_comm] using hcancel⟩
  exact (Nat.not_even_iff_odd.mpr hprodOdd) hprodEven

end Leinster
