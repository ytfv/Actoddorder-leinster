import Mathlib

/-!
# Arithmetic certificate for the C_(p^4) two-configuration block

Conditional group-theoretic construction described in
research/cyclic-p4-lattice.md. The two predicted normal-subgroup sums are
recorded here as exact natural-number expressions. This file proves their
parity and that they exceed the common group order; it does not itself prove
the representation-theoretic normal-subgroup classification.
-/

namespace Leinster

/-- Odd powers preserve oddness modulo two. -/
theorem odd_pow_mod_two (n k : ℕ) (hn : n % 2 = 1) :
    n ^ k % 2 = 1 := by
  induction k with
  | zero => simp
  | succ k ih =>
      rw [pow_succ, Nat.mul_mod]
      simp [hn, ih]

/-- Positive powers of an even number are even. -/
theorem even_pow_mod_two (n k : ℕ) (hn : n % 2 = 0) (hk : 0 < k) :
    n ^ k % 2 = 0 := by
  cases k with
  | zero => omega
  | succ k =>
      rw [pow_succ, Nat.mul_mod]
      simp [hn]

/-- Common order of the two semidirect-product configurations. -/
def cyclicP4BlockOrder (p q : ℕ) : ℕ :=
  p ^ 4 * q ^ (p + 1)

/--
Predicted normal-subgroup-order sum when the high block is one faithful
irreducible module of dimension p.
-/
def cyclicP4BlockSumA (p q : ℕ) : ℕ :=
  (1 + q) * (1 + q ^ p) +
    (p + p ^ 2 + p ^ 3) * (1 + q) * q ^ p +
    p ^ 4 * q ^ (p + 1)

/--
Predicted normal-subgroup-order sum when the high block is p distinct
one-dimensional modules of conductor p^3.
-/
def cyclicP4BlockSumB (p q : ℕ) : ℕ :=
  (1 + p) * (1 + q) ^ (p + 1) +
    (p ^ 2 + p ^ 3) * (1 + q) * q ^ p +
    p ^ 4 * q ^ (p + 1)

/-- The common group order is odd when p and q are odd. -/
theorem cyclicP4BlockOrder_odd (p q : ℕ)
    (hp : p % 2 = 1) (hq : q % 2 = 1) :
    cyclicP4BlockOrder p q % 2 = 1 := by
  unfold cyclicP4BlockOrder
  simp [Nat.mul_mod, odd_pow_mod_two p 4 hp,
    odd_pow_mod_two q (p + 1) hq]

/-- The first predicted normal-subgroup sum is odd. -/
theorem cyclicP4BlockSumA_odd (p q : ℕ)
    (hp : p % 2 = 1) (hq : q % 2 = 1) :
    cyclicP4BlockSumA p q % 2 = 1 := by
  have hqplus : (1 + q) % 2 = 0 := by omega
  have hterm₁ : ((1 + q) * (1 + q ^ p)) % 2 = 0 := by
    simp [Nat.mul_mod, hqplus]
  have hterm₂ :
      ((p + p ^ 2 + p ^ 3) * (1 + q) * q ^ p) % 2 = 0 := by
    simp [Nat.mul_mod, hqplus]
  have hterm₃ : (p ^ 4 * q ^ (p + 1)) % 2 = 1 := by
    simp [Nat.mul_mod, odd_pow_mod_two p 4 hp,
      odd_pow_mod_two q (p + 1) hq]
  unfold cyclicP4BlockSumA
  simp [Nat.add_mod, hterm₁, hterm₂, hterm₃]

/-- The second predicted normal-subgroup sum is odd. -/
theorem cyclicP4BlockSumB_odd (p q : ℕ)
    (hp : p % 2 = 1) (hq : q % 2 = 1) :
    cyclicP4BlockSumB p q % 2 = 1 := by
  have hqplus : (1 + q) % 2 = 0 := by omega
  have hpow : (1 + q) ^ (p + 1) % 2 = 0 :=
    even_pow_mod_two (1 + q) (p + 1) hqplus (by omega)
  have hterm₁ : ((1 + p) * (1 + q) ^ (p + 1)) % 2 = 0 := by
    simp [Nat.mul_mod, hpow]
  have hterm₂ :
      ((p ^ 2 + p ^ 3) * (1 + q) * q ^ p) % 2 = 0 := by
    simp [Nat.mul_mod, hqplus]
  have hterm₃ : (p ^ 4 * q ^ (p + 1)) % 2 = 1 := by
    simp [Nat.mul_mod, odd_pow_mod_two p 4 hp,
      odd_pow_mod_two q (p + 1) hq]
  unfold cyclicP4BlockSumB
  simp [Nat.add_mod, hterm₁, hterm₂, hterm₃]

/-- Configuration A has a strictly larger subgroup sum than the group order. -/
theorem cyclicP4BlockSumA_gt_order (p q : ℕ) :
    cyclicP4BlockOrder p q < cyclicP4BlockSumA p q := by
  have hpos : 0 < (1 + q) * (1 + q ^ p) := by positivity
  unfold cyclicP4BlockOrder cyclicP4BlockSumA
  omega

/-- Configuration B has a strictly larger subgroup sum than the group order. -/
theorem cyclicP4BlockSumB_gt_order (p q : ℕ) :
    cyclicP4BlockOrder p q < cyclicP4BlockSumB p q := by
  have hpos : 0 < (1 + p) * (1 + q) ^ (p + 1) := by positivity
  unfold cyclicP4BlockOrder cyclicP4BlockSumB
  omega


/--
Predicted normal-subgroup sum when the p additional one-dimensional
characters are distributed between conductors p, p^2, and p^3.
Here c2 and c3 count the characters of conductors p^2 and p^3;
the remaining p-c2-c3 characters have conductor p.
-/
def cyclicP4MixedBlockSum (p q c2 c3 : ℕ) : ℕ :=
  (1 + p) * (1 + q) ^ (p + 1) +
    p ^ 2 * (1 + q) ^ (p + 1 - c3) * q ^ c3 +
    p ^ 3 * (1 + q) ^ (p + 1 - (c2 + c3)) * q ^ (c2 + c3) +
    p ^ 4 * q ^ (p + 1)

/--
The mixed-conductor predicted sum is odd. The constraint c2+c3≤p ensures
that at least one conductor-p character remains, so the p^2 and p^3
contributions are even.
-/
theorem cyclicP4MixedBlockSum_odd (p q c2 c3 : ℕ)
    (hp : p % 2 = 1) (hq : q % 2 = 1)
    (hc : c2 + c3 ≤ p) :
    cyclicP4MixedBlockSum p q c2 c3 % 2 = 1 := by
  have hpplus : (1 + p) % 2 = 0 := by omega
  have hqplus : (1 + q) % 2 = 0 := by omega
  have hc3 : c3 ≤ p := by omega
  have hexp₀ : 0 < p + 1 := by omega
  have hexp₂ : 0 < p + 1 - c3 := by omega
  have hexp₃ : 0 < p + 1 - (c2 + c3) := by omega
  have hpow₀ : (1 + q) ^ (p + 1) % 2 = 0 :=
    even_pow_mod_two (1 + q) (p + 1) hqplus hexp₀
  have hpow₂ : (1 + q) ^ (p + 1 - c3) % 2 = 0 :=
    even_pow_mod_two (1 + q) (p + 1 - c3) hqplus hexp₂
  have hpow₃ : (1 + q) ^ (p + 1 - (c2 + c3)) % 2 = 0 :=
    even_pow_mod_two (1 + q) (p + 1 - (c2 + c3)) hqplus hexp₃
  have hterm₁ : ((1 + p) * (1 + q) ^ (p + 1)) % 2 = 0 := by
    simp [Nat.mul_mod, hpplus, hpow₀]
  have hterm₂ :
      (p ^ 2 * (1 + q) ^ (p + 1 - c3) * q ^ c3) % 2 = 0 := by
    simp [Nat.mul_mod, hpow₂]
  have hterm₃ :
      (p ^ 3 * (1 + q) ^ (p + 1 - (c2 + c3)) * q ^ (c2 + c3)) % 2 = 0 := by
    simp [Nat.mul_mod, hpow₃]
  have hterm₄ : (p ^ 4 * q ^ (p + 1)) % 2 = 1 := by
    simp [Nat.mul_mod, odd_pow_mod_two p 4 hp,
      odd_pow_mod_two q (p + 1) hq]
  unfold cyclicP4MixedBlockSum
  simp [Nat.add_mod, hterm₁, hterm₂, hterm₃, hterm₄]

/-- Every mixed-conductor block has sum strictly above its group order. -/
theorem cyclicP4MixedBlockSum_gt_order (p q c2 c3 : ℕ) :
    cyclicP4BlockOrder p q < cyclicP4MixedBlockSum p q c2 c3 := by
  have hpos : 0 < (1 + p) * (1 + q) ^ (p + 1) := by positivity
  unfold cyclicP4BlockOrder cyclicP4MixedBlockSum
  omega


/--
Every mixed-conductor profile has the same normal-subgroup sum modulo p²:
all profile-dependent terms are divisible by p².
-/
theorem cyclicP4MixedBlockSum_mod_p_sq (p q c2 c3 : ℕ) :
    Nat.ModEq (p ^ 2)
      (cyclicP4MixedBlockSum p q c2 c3)
      ((1 + p) * (1 + q) ^ (p + 1)) := by
  unfold Nat.ModEq
  simp [cyclicP4MixedBlockSum, Nat.add_mod, Nat.mul_mod,
    Nat.pow_succ, Nat.mod_mod_of_dvd]


/--
The number of local mixed-conductor profiles with
2 ≤ c2 + c3 ≤ p is the sum of s+1 over 2 ≤ s ≤ p.
Reindexing by k=s-2 gives the range sum below.
-/
def mixedConductorProfileCount (p : ℕ) : ℕ :=
  ∑ k ∈ Finset.range (p - 1), (k + 3)

/-- Closed doubled form of the mixed-conductor profile count. -/
theorem two_mul_mixedConductorProfileCount (p : ℕ) :
    2 * mixedConductorProfileCount p = (p - 1) * (p + 4) := by
  have hsum (n : ℕ) :
      2 * (∑ k ∈ Finset.range n, (k + 3)) = n * (n + 5) := by
    induction n with
    | zero => simp
    | succ n ih =>
        rw [Finset.sum_range_succ]
        nlinarith [ih]
  cases p with
  | zero => norm_num [mixedConductorProfileCount]
  | succ p =>
      change 2 * (∑ k ∈ Finset.range p, (k + 3)) =
        p * ((p + 1) + 4)
      have hfour : (p + 1) + 4 = p + 5 := by omega
      rw [hfour]
      exact hsum p

end Leinster
