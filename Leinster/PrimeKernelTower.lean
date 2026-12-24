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
  have hpow : (3 : ℚ) ^ t < (3 : ℚ) ^ (t + 1) := by
    rw [pow_succ]
    nlinarith [hpowpos]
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

/-- Exact prime-kernel ratio at the known p=1729, t=3 parameter. -/
theorem primeKernelTowerRatio_1729_3 :
    primeKernelTowerRatio 1729 3 = (69173 : ℚ) / 46683 := by
  norm_num [primeKernelTowerRatio]

end Leinster
