import Mathlib

/-!
# Prime-kernel ZM tower arithmetic

For a prime p and n = 3^t, with an action of exact order 3, Corollary 5.9
of De Medts--Maróti gives
  δ(ZM(p, 3^t, r)) = δ(3^t) + δ(3^(t-1)) / (3p).
Expanding the geometric divisor sums yields
  3/2 + 1/(2p) - (p+1)/(2p*3^t).

This file formalises the rational expression and its strict monotonicity.
It does not formalise the ZM classification or its application to groups.
-/

namespace Leinster

/-- The ZM ratio from Corollary 5.9 for prime kernel p and complement 3^t. -/
def primeKernelTowerRatio (p t : ℕ) : ℚ :=
  (3 : ℚ) / 2 + 1 / (2 * (p : ℚ)) -
    (((p : ℚ) + 1) / (2 * (p : ℚ))) * (1 / (3 : ℚ) ^ t)

/-- For every prime-kernel parameter p ≥ 2, the ratio increases with t. -/
theorem primeKernelTowerRatio_succ (p t : ℕ) (hp : 2 ≤ p) :
    primeKernelTowerRatio p t < primeKernelTowerRatio p (t + 1) := by
  have hpQ : (0 : ℚ) < (p : ℚ) := by
    exact_mod_cast (show 0 < p by omega)
  have hpowpos : (0 : ℚ) < (3 : ℚ) ^ t := by positivity
  have hpowge : (1 : ℚ) ≤ (3 : ℚ) ^ t :=
    one_le_pow₀ (by norm_num : (1 : ℚ) ≤ 3) t
  have hpow : (3 : ℚ) ^ t < (3 : ℚ) ^ (t + 1) := by
    rw [pow_succ]
    nlinarith [hpowge] [hpowpos]
  have hinv : 1 / (3 : ℚ) ^ (t + 1) < 1 / (3 : ℚ) ^ t :=
    one_div_lt_one_div_of_lt hpowpos hpow
  have hcoef : (0 : ℚ) < ((p : ℚ) + 1) / (2 * (p : ℚ)) := by
    positivity
  have hmul := mul_lt_mul_of_pos_left hinv hcoef
  unfold primeKernelTowerRatio
  nlinarith

/-- The prime-kernel ratio is strictly monotone in the complement exponent. -/
theorem primeKernelTowerRatio_strictMono (p : ℕ) (hp : 2 ≤ p) :
    StrictMono (primeKernelTowerRatio p) := by
  exact strictMono_nat_of_lt_succ (primeKernelTowerRatio_succ p · hp)

/-- A fixed correction ratio can match at most one exponent in this tower. -/
theorem primeKernelTowerRatio_eq_iff (p t u : ℕ) (hp : 2 ≤ p) :
    primeKernelTowerRatio p t = primeKernelTowerRatio p u ↔ t = u := by
  constructor
  · intro h
    exact (primeKernelTowerRatio_strictMono p hp).injective h
  · rintro rfl
    rfl

/--
Arithmetic evaluation at p=1729 and t=3 only. Since 1729 is composite,
this is not an instance of the prime-kernel group theorem.
-/
theorem primeKernelTowerRatio_1729_3_arithmetic_only :
    primeKernelTowerRatio 1729 3 = (69173 : ℚ) / 46683 := by
  norm_num [primeKernelTowerRatio]

/-- A genuine prime-kernel example: p=13 and t=1. -/
theorem primeKernelTowerRatio_13_1 :
    primeKernelTowerRatio 13 1 = (53 : ℚ) / 39 := by
  norm_num [primeKernelTowerRatio]


/-- Rewriting the ZM ratio equality clears its denominators exactly. -/
theorem primeKernelTowerRatio_eq_identity
    (p t : ℕ) (q : ℚ) (hp : 2 ≤ p)
    (h : primeKernelTowerRatio p t = q) :
    (2 * q - 3) * (p : ℚ) +
      ((p : ℚ) + 1) / (3 : ℚ) ^ t = 1 := by
  have hpQ : (0 : ℚ) < (p : ℚ) := by
    exact_mod_cast (show 0 < p by omega)
  have hpowQ : (0 : ℚ) < (3 : ℚ) ^ t := by positivity
  rw [← h]
  unfold primeKernelTowerRatio
  field_simp [ne_of_gt hpQ, ne_of_gt hpowQ]
  <;> ring

/--
If a prime-kernel tower has a fixed ratio q > 3/2, then its kernel
parameter p is bounded by 1/(2q-3). This is the first half of the
fixed-correction finiteness obstruction.
-/
theorem primeKernelTowerRatio_eq_imp_kernel_bound
    (p t : ℕ) (q : ℚ) (hp : 2 ≤ p)
    (h : primeKernelTowerRatio p t = q)
    (hq : (3 : ℚ) / 2 < q) :
    (p : ℚ) < 1 / (2 * q - 3) := by
  have hId := primeKernelTowerRatio_eq_identity p t q hp h
  have hden : (0 : ℚ) < 2 * q - 3 := by linarith
  have hlt : (2 * q - 3) * (p : ℚ) < 1 := by
    have hpos : (0 : ℚ) < ((p : ℚ) + 1) / (3 : ℚ) ^ t := by
      positivity
    linarith
  exact (lt_div_iff₀ hden).2 (by nlinarith [hlt])

/-- A positive power of three has reciprocal strictly below one. -/
theorem one_div_three_pow_lt_one (t : ℕ) (ht : 0 < t) :
    1 / (3 : ℚ) ^ t < 1 := by
  obtain ⟨k, hk⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : t ≠ 0)
  have hpowpos : (0 : ℚ) < (3 : ℚ) ^ k := by positivity
  have hpow : (1 : ℚ) < (3 : ℚ) ^ t := by
    rw [hk, pow_succ]
    have hkge : (1 : ℚ) ≤ (3 : ℚ) ^ k :=
      one_le_pow₀ (by norm_num : (1 : ℚ) ≤ 3) k
    nlinarith [hkge]
  have hden : (0 : ℚ) < (3 : ℚ) ^ t := by positivity
  exact (div_lt_iff₀ hden).2 (by nlinarith [hpow])

/--
If a prime-kernel tower has fixed ratio q < 3/2, its exponent t is
bounded independently of p. This is the other half of the obstruction.
-/
theorem primeKernelTowerRatio_eq_imp_exponent_bound
    (p t : ℕ) (q : ℚ) (hp : 2 ≤ p) (ht : 0 < t)
    (h : primeKernelTowerRatio p t = q)
    (hq : q < (3 : ℚ) / 2) :
    (3 : ℚ) ^ t < 1 / (3 - 2 * q) := by
  have hId := primeKernelTowerRatio_eq_identity p t q hp h
  have hpQ : (0 : ℚ) < (p : ℚ) := by
    exact_mod_cast (show 0 < p by omega)
  have hxpos : (0 : ℚ) < 1 / (3 : ℚ) ^ t := by positivity
  have hxlt := one_div_three_pow_lt_one t ht
  have hsolve :
      (p : ℚ) * (2 * q - 3 + 1 / (3 : ℚ) ^ t) =
        1 - 1 / (3 : ℚ) ^ t := by
    calc
      (p : ℚ) * (2 * q - 3 + 1 / (3 : ℚ) ^ t)
          = (2 * q - 3) * (p : ℚ) +
              ((p : ℚ) + 1) / (3 : ℚ) ^ t -
                1 / (3 : ℚ) ^ t := by ring
      _ = 1 - 1 / (3 : ℚ) ^ t := by rw [hId]
  have hprodpos :
      (0 : ℚ) <
        (p : ℚ) * (2 * q - 3 + 1 / (3 : ℚ) ^ t) := by
    rw [hsolve]
    exact sub_pos.mpr hxlt
  have hfactorpos :
      (0 : ℚ) < 2 * q - 3 + 1 / (3 : ℚ) ^ t := by
    by_contra hnot
    have hnonpos : 2 * q - 3 + 1 / (3 : ℚ) ^ t ≤ 0 :=
      le_of_not_gt hnot
    have hmul_nonpos :
        (p : ℚ) * (2 * q - 3 + 1 / (3 : ℚ) ^ t) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (le_of_lt hpQ) hnonpos
    exact (not_lt_of_ge hmul_nonpos) hprodpos
  have hbound :
      3 - 2 * q < 1 / (3 : ℚ) ^ t := by
    linarith
  have hden : (0 : ℚ) < 3 - 2 * q := by linarith
  have hmul :
      (3 - 2 * q) * (3 : ℚ) ^ t < 1 :=
    (lt_div_iff₀ (by positivity : (0 : ℚ) < (3 : ℚ) ^ t)).1 hbound
  exact (lt_div_iff₀ hden).2 (by simpa [mul_comm] using hmul)


end Leinster
