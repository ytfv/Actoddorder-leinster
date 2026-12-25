import Mathlib

/-!
# Dimension-five theta obstruction

For a five-dimensional vector space over F_s, the weighted subspace sum is
  Phi_5(s) = sum_{j=0}^5 [5 choose j]_s s^j
           = s^9 + 3s^8 + 4s^7 + 5s^6 + 7s^5
             + 5s^4 + 3s^3 + 2s^2 + s + 1.

This file records an arithmetic obstruction for the two-block equation
Phi_5(q) * (Phi_5(r) + p*r^5) = p^2*q^5*r^5.
It is an arithmetic theorem about that equation, not by itself a
formalisation of the underlying semidirect-product normal-subgroup count.
-/

namespace Leinster

/-- The five-dimensional Gaussian-binomial weighted subspace polynomial. -/
def thetaPhiFive (s : ℤ) : ℤ :=
  s^9 + 3*s^8 + 4*s^7 + 5*s^6 + 7*s^5 +
    5*s^4 + 3*s^3 + 2*s^2 + s + 1

/-- For s at least 2, the dimension-five theta polynomial exceeds s^6. -/
theorem thetaPhiFive_gt_sixth (s : ℤ) (hs : 2 ≤ s) :
    s^6 < thetaPhiFive s := by
  unfold thetaPhiFive
  have hspos : 0 < s := by omega
  have hsminus : 0 < s - 1 := by omega
  have hfactor : 0 < (s - 1) * (s^2 + s + 1) :=
    mul_pos hsminus (by positivity)
  have hcube : 1 < s^3 := by
    have hprod : 0 ≤ (s - 2) * (s^2 + 2*s + 4) :=
      mul_nonneg (by omega) (by positivity)
    nlinarith
  have hsix : 0 < s^6 := by positivity
  have hpow : s^6 < s^9 := by
    have hfactor' : 0 < s^6 * (s^3 - 1) :=
      mul_pos hsix (by linarith)
    nlinarith [hfactor']
  have hrest : 0 < 3*s^8 + 4*s^7 + 4*s^6 + 7*s^5 +
      5*s^4 + 3*s^3 + 2*s^2 + s + 1 := by positivity
  linarith

/--
No dimension-five first block can satisfy the two-block theta equation
when p is positive and q is larger than p.  The second block dimension
is allowed to be arbitrary here, provided its theta factor is positive.
-/
theorem twoBlock_dimensionFive_no_solution
    (p q r : ℤ)
    (hp : 0 < p) (hq : p < q) (hr : 2 ≤ r)
    (heq : thetaPhiFive q * (thetaPhiFive r + p*r^5) =
      p^2*q^5*r^5) : False := by
  have hqPhi := thetaPhiFive_gt_sixth q (by omega)
  have hrPhi := thetaPhiFive_gt_sixth r hr
  have hq0 : 0 < q := by omega
  have hr0 : 0 < r := by omega
  have hq5 : 0 < q^5 := by positivity
  have hr5 : 0 < r^5 := by positivity
  have hfactor0 : 0 < p*r^5 := by positivity
  have hr6pos : 0 < r^6 := by positivity
  have hrPhiPos : 0 < thetaPhiFive r := lt_trans hr6pos hrPhi
  have hfactor1 : 0 < thetaPhiFive r + p*r^5 := by linarith
  have hlarge1 :
      q^6 * (p*r^5) < thetaPhiFive q * (p*r^5) := by
    exact mul_lt_mul_of_pos_right hqPhi hfactor0
  have hlarge2 :
      thetaPhiFive q * (p*r^5) <
        thetaPhiFive q * (thetaPhiFive r + p*r^5) := by
    exact mul_lt_mul_of_pos_left
      (by linarith : p*r^5 < thetaPhiFive r + p*r^5)
      (lt_trans (by positivity : 0 < q^6) hqPhi)
  have hlarge : p^2*q^5*r^5 <
      thetaPhiFive q * (thetaPhiFive r + p*r^5) := by
    have hbase : p^2*q^5*r^5 < q^6*(p*r^5) := by
      calc
        p^2*q^5*r^5 = p * (p*q^5*r^5) := by ring
        _ < q * (p*q^5*r^5) :=
          mul_lt_mul_of_pos_right hq (by positivity)
        _ = q^6*(p*r^5) := by ring
    exact lt_trans hbase (lt_trans hlarge1 hlarge2)
  linarith

end Leinster
