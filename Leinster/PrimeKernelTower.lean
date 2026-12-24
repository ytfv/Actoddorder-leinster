import Mathlib

/-!
# Parameterised Zassenhaus search: a prime kernel and a 3-power complement

For a prime p with an element of order 3 in (ZMod p)ˣ, Corollary 5.9 of
De Medts--Maróti gives, for the ZM group ZM(p, 3^t, r) with r of order 3,

  δ(G) = δ(3^t) + δ(3^(t-1)) / (3p).

The rational expression below is the closed form of this quantity:

  3/2 + 1/(2p) - (p+1)/(2p*3^t).

This file formalises the monotonicity obstruction: for fixed p, a fixed
coprime cyclic correction factor can match at most one t. Thus varying p,
not merely increasing the complement exponent, is necessary for this
particular ZM family to yield infinitely many examples.

This is an arithmetic reduction only. The ZM normal-subgroup formula is
the group-theoretic input from the cited paper, not reproved here.
-/ 

namespace Leinster

/-- Closed-form abundancy ratio supplied by Corollary 5.9 for
    ZM(p, 3^t, r), when r has order three modulo p. -/
def primeKernelThreeTowerRatio (p t : ℕ) : ℚ :=
  3 / 2 + 1 / (2 * (p : ℚ)) -
    (p + 1 : ℚ) / (2 * (p : ℚ) * 3 ^ t)

/-- The ratio strictly increases with the exponent of the 3-power complement. -/
theorem primeKernelThreeTowerRatio_succ (p : ℕ) (hp : 0 < p) (t : ℕ) :
    primeKernelThreeTowerRatio p t <
      primeKernelThreeTowerRatio p (t + 1) := by
  unfold primeKernelThreeTowerRatio
  have hpq : (0 : ℚ) < (p : ℚ) := by exact_mod_cast hp
  have hpowpos : (0 : ℚ) < (3 : ℚ) ^ t := by positivity
  have hpow : (3 : ℚ) ^ t < (3 : ℚ) ^ (t + 1) := by
    rw [pow_succ]
    nlinarith
  have hinv :
      1 / (3 : ℚ) ^ (t + 1) < 1 / (3 : ℚ) ^ t :=
    one_div_lt_one_div_of_lt hpowpos hpow
  have hcoef : (0 : ℚ) < (p + 1 : ℚ) / (2 * (p : ℚ)) := by
    positivity
  have hmul :
      (p + 1 : ℚ) / (2 * (p : ℚ)) * (1 / (3 : ℚ) ^ (t + 1)) <
        (p + 1 : ℚ) / (2 * (p : ℚ)) * (1 / (3 : ℚ) ^ t) :=
    mul_lt_mul_of_pos_left hinv hcoef
  have hden : (2 : ℚ) * (p : ℚ) * (3 : ℚ) ^ t ≠ 0 := by positivity
  have hden' : (2 : ℚ) * (p : ℚ) * (3 : ℚ) ^ (t + 1) ≠ 0 := by positivity
  rw [pow_succ]
  field_simp
  nlinarith

/-- For each fixed p, the tower ratio is strictly monotone in t. -/
theorem primeKernelThreeTowerRatio_strictMono (p : ℕ) (hp : 0 < p) :
    StrictMono (primeKernelThreeTowerRatio p) := by
  apply strictMono_nat_of_lt_succ
  intro t
  exact primeKernelThreeTowerRatio_succ p hp t

/-- A fixed correction ratio can match at most one level of a fixed-p tower. -/
theorem primeKernelThreeTowerRatio_eq_iff
    (p : ℕ) (hp : 0 < p) (q : ℚ) (s t : ℕ)
    (hs : primeKernelThreeTowerRatio p s = q)
    (ht : primeKernelThreeTowerRatio p t = q) :
    s = t := by
  have hmono := primeKernelThreeTowerRatio_strictMono p hp
  exact hmono.injective (hs.symm.trans ht)

end Leinster
